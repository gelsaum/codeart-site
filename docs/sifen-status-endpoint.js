/**
 * Monitor Independente de Estado do SIFEN — CodeArt / ArteFact
 *
 * Não depende do Semáforo da DNIT (que também pode ficar fora do ar durante quedas).
 * Funciona com duas fontes independentes, no mesmo modelo do Sifende:
 *   1. Sondas ativas diretas a cada 60s nos 6 Web Services oficiais de produção (sifen.set.gov.py).
 *   2. Telemetria passiva opcional dos envios reais do ArteFact via recordSifenTransmission().
 *
 * Zero dependências externas (Node 18+, apenas fs e path nativos).
 *
 * Uso no Express (de.codeart.com.py):
 *   const { registerSifenStatus, recordSifenTransmission } = require('./sifen-status-endpoint');
 *   registerSifenStatus(app);
 *
 *   // Opcional: dentro do fluxo de envio real do ArteFact:
 *   recordSifenTransmission({
 *     service: 'recepcion_sincronica',
 *     ok: true,
 *     latencyMs: 3200,
 *     code: '0260',
 *   });
 */

const fs = require('node:fs');
const path = require('node:path');

const DEFAULT_INTERVAL_MS = 60_000;
const DEFAULT_TIMEOUT_MS = 8_000;
const WARN_LATENCY_MS = 6_000;
const OUTAGE_STREAK_MINUTES = 3;
const MAX_HISTORY_DAYS = 90;
const MAX_INCIDENTS = 40;
const MAX_SAMPLES_24H = 2_000;
const DAY_MS = 24 * 60 * 60 * 1000;

const SERVICE_DEFS = [
  {
    id: 'recepcion_sincronica',
    endpoint: 'https://sifen.set.gov.py/de/ws/sync/recibe.wsdl?wsdl',
  },
  {
    id: 'recepcion_lotes',
    endpoint: 'https://sifen.set.gov.py/de/ws/async/recibe-lote.wsdl?wsdl',
  },
  {
    id: 'consulta_lotes',
    endpoint: 'https://sifen.set.gov.py/de/ws/consultas/consulta-lote.wsdl?wsdl',
  },
  {
    id: 'consulta_documentos',
    endpoint: 'https://sifen.set.gov.py/de/ws/consultas/consulta.wsdl?wsdl',
  },
  {
    id: 'consulta_ruc',
    endpoint: 'https://sifen.set.gov.py/de/ws/consultas/consulta-ruc.wsdl?wsdl',
  },
  {
    id: 'eventos',
    endpoint: 'https://sifen.set.gov.py/de/ws/eventos/evento.wsdl?wsdl',
  },
];

function createEmptyState() {
  return {
    updatedAt: null,
    services: {},
    daily: {},
    telemetryDaily: {},
    samples: [],
    incidents: [],
    openIncident: null,
    probeFailStreak: 0,
    trafficFailSince: null,
  };
}

let state = createEmptyState();
let historyPath = path.join(process.cwd(), 'sifen-status-history.json');
let probeTimer = null;
let probeInFlight = false;

function dayKey(ts = Date.now()) {
  try {
    return new Intl.DateTimeFormat('en-CA', {
      timeZone: 'America/Asuncion',
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
    }).format(new Date(ts));
  } catch {
    return new Date(ts).toISOString().slice(0, 10);
  }
}

function median(values) {
  const nums = values.filter((v) => typeof v === 'number' && Number.isFinite(v) && v >= 0).sort((a, b) => a - b);
  if (!nums.length) return null;
  const mid = Math.floor(nums.length / 2);
  return nums.length % 2 === 0 ? Math.round((nums[mid - 1] + nums[mid]) / 2) : Math.round(nums[mid]);
}

function worstStatus(a, b) {
  const rank = { unknown: 0, normal: 1, warn: 2, down: 3 };
  return (rank[b] || 0) > (rank[a] || 0) ? b : (a || 'unknown');
}

function pruneOldDays(bucketMap) {
  const keys = Object.keys(bucketMap || {}).sort();
  if (keys.length <= MAX_HISTORY_DAYS) return;
  for (const key of keys.slice(0, keys.length - MAX_HISTORY_DAYS)) {
    delete bucketMap[key];
  }
}

function loadHistory(filePath) {
  historyPath = filePath || historyPath;
  try {
    if (!fs.existsSync(historyPath)) return;
    const raw = JSON.parse(fs.readFileSync(historyPath, 'utf8'));
    if (!raw || typeof raw !== 'object') return;
    state = {
      ...createEmptyState(),
      ...raw,
      services: raw.services && typeof raw.services === 'object' ? raw.services : {},
      daily: raw.daily && typeof raw.daily === 'object' ? raw.daily : {},
      telemetryDaily: raw.telemetryDaily && typeof raw.telemetryDaily === 'object' ? raw.telemetryDaily : {},
      samples: Array.isArray(raw.samples) ? raw.samples.slice(-MAX_SAMPLES_24H) : [],
      incidents: Array.isArray(raw.incidents) ? raw.incidents.slice(0, MAX_INCIDENTS) : [],
    };
  } catch {
    state = createEmptyState();
  }
}

function saveHistory() {
  try {
    const tmp = `${historyPath}.tmp`;
    fs.writeFileSync(tmp, JSON.stringify(state, null, 2), 'utf8');
    fs.renameSync(tmp, historyPath);
  } catch {
    // Nunca derruba a API hospedeira por erro de escrita em disco
  }
}

function ensureDailyBucket(map, key) {
  if (!map[key]) {
    map[key] = { total: 0, ok: 0, status: 'unknown' };
  }
  return map[key];
}

function buildDailyHistory(dailyMap, days = 30) {
  const now = Date.now();
  const out = [];
  for (let i = days - 1; i >= 0; i--) {
    const key = dayKey(now - i * DAY_MS);
    const entry = dailyMap && dailyMap[key];
    out.push(entry && entry.total > 0 ? entry.status : 'unknown');
  }
  return out;
}

function computeUptime(dailyMap) {
  let total = 0;
  let ok = 0;
  for (const key of Object.keys(dailyMap || {})) {
    const entry = dailyMap[key];
    if (!entry || typeof entry.total !== 'number') continue;
    total += entry.total;
    ok += entry.ok || 0;
  }
  if (!total) return null;
  return Number(((ok / total) * 100).toFixed(2));
}

function pruneSamples() {
  const cutoff = Date.now() - DAY_MS;
  if (state.samples.length > MAX_SAMPLES_24H || (state.samples[0] && state.samples[0].ts < cutoff)) {
    state.samples = state.samples.filter((s) => s.ts >= cutoff).slice(-MAX_SAMPLES_24H);
  }
}

function updateIncidentTracker(affectedIds, isOutage, sourceTag) {
  const nowIso = new Date().toISOString();
  if (isOutage) {
    if (!state.openIncident) {
      state.openIncident = {
        id: `inc-${Date.now()}`,
        startedAt: nowIso,
        endedAt: null,
        durationMinutes: null,
        source: sourceTag,
        services: [...new Set(affectedIds)],
        title:
          sourceTag === 'traffic'
            ? 'Falhas consecutivas nos envios reais do ArteFact'
            : 'Interrupção detectada pelas sondas diretas em sifen.set.gov.py',
        description: `Serviços afetados: ${[...new Set(affectedIds)].join(', ')}.`,
      };
    } else {
      const merged = [...new Set([...state.openIncident.services, ...affectedIds])];
      state.openIncident.services = merged;
      state.openIncident.description = `Serviços afetados: ${merged.join(', ')}.`;
    }
    return;
  }

  if (state.openIncident) {
    const startedMs = Date.parse(state.openIncident.startedAt) || Date.now();
    const durationMinutes = Math.max(1, Math.round((Date.now() - startedMs) / 60_000));
    const closed = {
      ...state.openIncident,
      endedAt: nowIso,
      durationMinutes,
    };
    state.incidents = [closed, ...state.incidents].slice(0, MAX_INCIDENTS);
    state.openIncident = null;
  }
}

async function probeEndpoint(def, timeoutMs) {
  const started = Date.now();
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);

  try {
    const res = await fetch(def.endpoint, {
      method: 'GET',
      signal: controller.signal,
      redirect: 'follow',
      headers: {
        'User-Agent': 'CodeArt-ArteFact-Monitor/2.0',
        Accept: 'text/xml, application/xml, */*',
      },
    });
    const latencyMs = Date.now() - started;

    // 2xx/3xx/4xx confirmam que o serviço do SIFEN está respondendo; apenas 5xx indica falha do servidor.
    if (res.status >= 500) {
      return { id: def.id, endpoint: def.endpoint, status: 'down', latencyMs, httpStatus: res.status };
    }

    const status = latencyMs >= WARN_LATENCY_MS ? 'warn' : 'normal';
    return { id: def.id, endpoint: def.endpoint, status, latencyMs, httpStatus: res.status };
  } catch (err) {
    const latencyMs = Date.now() - started;
    return {
      id: def.id,
      endpoint: def.endpoint,
      status: 'down',
      latencyMs,
      httpStatus: null,
      error: err && err.name === 'AbortError' ? 'timeout' : (err && err.message) || 'network_error',
    };
  } finally {
    clearTimeout(timer);
  }
}

async function runProbeCycle(timeoutMs = DEFAULT_TIMEOUT_MS) {
  if (probeInFlight) return getSnapshot();
  probeInFlight = true;

  try {
    const results = await Promise.all(SERVICE_DEFS.map((def) => probeEndpoint(def, timeoutMs)));
    const today = dayKey();
    const downIds = [];

    for (const item of results) {
      state.services[item.id] = {
        id: item.id,
        endpoint: item.endpoint,
        status: item.status,
        latencyMs: item.latencyMs,
        httpStatus: item.httpStatus,
        checkedAt: new Date().toISOString(),
      };

      if (!state.daily[item.id]) state.daily[item.id] = {};
      const bucket = ensureDailyBucket(state.daily[item.id], today);
      bucket.total += 1;
      if (item.status !== 'down') bucket.ok += 1;
      bucket.status = worstStatus(bucket.status, item.status);
      pruneOldDays(state.daily[item.id]);

      if (item.status === 'down') downIds.push(item.id);
    }

    state.updatedAt = new Date().toISOString();

    const majorityDown = downIds.length >= 2 || downIds.includes('recepcion_sincronica');
    if (majorityDown) {
      state.probeFailStreak = (state.probeFailStreak || 0) + 1;
    } else {
      state.probeFailStreak = 0;
    }

    const trafficOutage = isTrafficOutageActive();
    if (state.probeFailStreak >= OUTAGE_STREAK_MINUTES) {
      updateIncidentTracker(downIds, true, 'probe');
    } else if (!trafficOutage && downIds.length === 0) {
      updateIncidentTracker([], false, 'probe');
    }

    pruneSamples();
    saveHistory();
  } finally {
    probeInFlight = false;
  }

  return getSnapshot();
}

function isTrafficOutageActive() {
  if (!state.trafficFailSince) return false;
  return Date.now() - state.trafficFailSince >= OUTAGE_STREAK_MINUTES * 60_000;
}

/**
 * Registra o resultado de uma transmissão real do ArteFact ao SIFEN.
 * Permite combinar sondas ativas com o que os clientes realmente veem ao enviar faturas.
 */
function recordSifenTransmission({ service = 'recepcion_sincronica', ok, latencyMs = null, code = null } = {}) {
  const ts = Date.now();
  const isOk = Boolean(ok);
  const safeLatency = typeof latencyMs === 'number' && Number.isFinite(latencyMs) ? Math.round(latencyMs) : null;

  state.samples.push({
    ts,
    service,
    ok: isOk,
    latencyMs: safeLatency,
    code: code == null ? null : String(code),
  });
  pruneSamples();

  const today = dayKey(ts);
  const bucket = ensureDailyBucket(state.telemetryDaily, today);
  bucket.total += 1;
  if (isOk) {
    bucket.ok += 1;
    bucket.status = worstStatus(bucket.status, safeLatency !== null && safeLatency >= WARN_LATENCY_MS ? 'warn' : 'normal');
    state.trafficFailSince = null;
    if ((state.probeFailStreak || 0) < OUTAGE_STREAK_MINUTES) {
      updateIncidentTracker([], false, 'traffic');
    }
  } else {
    bucket.status = worstStatus(bucket.status, 'down');
    if (!state.trafficFailSince) state.trafficFailSince = ts;
    if (isTrafficOutageActive()) {
      updateIncidentTracker([service], true, 'traffic');
    }
  }

  pruneOldDays(state.telemetryDaily);
  saveHistory();
}

function getTelemetrySnapshot() {
  pruneSamples();
  const today = dayKey();
  const todayBucket = state.telemetryDaily[today] || { total: 0, ok: 0 };
  const samplesToday = state.samples.filter((s) => dayKey(s.ts) === today);
  const okSamples = samplesToday.filter((s) => s.ok);
  const availabilityToday = todayBucket.total
    ? Number(((todayBucket.ok / todayBucket.total) * 100).toFixed(2))
    : null;
  const availability90d = computeUptime(state.telemetryDaily);
  const typicalLatencyMs = median(okSamples.map((s) => s.latencyMs));

  return {
    mode: samplesToday.length > 0 ? 'live' : 'probe-only',
    availabilityToday,
    availability90d,
    typicalLatencyMs,
    samplesToday: samplesToday.length,
    history: buildDailyHistory(state.telemetryDaily, 30),
  };
}

function getSnapshot() {
  const today = dayKey();
  const services = SERVICE_DEFS.map((def) => {
    const latest = state.services[def.id] || {};
    const dailyMap = state.daily[def.id] || {};
    return {
      id: def.id,
      endpoint: def.endpoint,
      status: latest.status || 'unknown',
      latencyMs: typeof latest.latencyMs === 'number' ? latest.latencyMs : null,
      httpStatus: typeof latest.httpStatus === 'number' ? latest.httpStatus : null,
      uptime90d: computeUptime(dailyMap),
      history: buildDailyHistory(dailyMap, 30),
    };
  });

  const downCount = services.filter((s) => s.status === 'down').length;
  const warnCount = services.filter((s) => s.status === 'warn').length;
  const unknownCount = services.filter((s) => s.status === 'unknown').length;
  const trafficOutage = isTrafficOutageActive();

  let overall = 'normal';
  if (unknownCount === services.length && !trafficOutage) overall = 'unknown';
  else if (trafficOutage || downCount >= 2 || services.some((s) => s.id === 'recepcion_sincronica' && s.status === 'down')) overall = 'down';
  else if (downCount === 1 || warnCount >= 1) overall = 'degraded';

  let totalChecksToday = 0;
  let okChecksToday = 0;
  for (const def of SERVICE_DEFS) {
    const bucket = state.daily[def.id] && state.daily[def.id][today];
    if (!bucket) continue;
    totalChecksToday += bucket.total || 0;
    okChecksToday += bucket.ok || 0;
  }

  const probeAvailToday = totalChecksToday ? Number(((okChecksToday / totalChecksToday) * 100).toFixed(2)) : null;
  const telemetry = getTelemetrySnapshot();
  const typicalLatencyMs = telemetry.typicalLatencyMs ?? median(services.map((s) => s.latencyMs));

  const incidents = state.openIncident
    ? [state.openIncident, ...state.incidents].slice(0, MAX_INCIDENTS)
    : state.incidents.slice(0, MAX_INCIDENTS);

  return {
    overall,
    updatedAt: state.updatedAt || new Date().toISOString(),
    source: 'codeart-monitor',
    availabilityToday: telemetry.availabilityToday ?? probeAvailToday,
    typicalLatencyMs,
    telemetry,
    services,
    incidents,
  };
}

function registerSifenStatus(app, options = {}) {
  const intervalMs = options.intervalMs || DEFAULT_INTERVAL_MS;
  const timeoutMs = options.timeoutMs || DEFAULT_TIMEOUT_MS;
  const filePath = options.historyFile || path.join(process.cwd(), 'sifen-status-history.json');

  loadHistory(filePath);

  app.get('/api/public/sifen-status', (_req, res) => {
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, OPTIONS');
    res.setHeader('Cache-Control', 'public, max-age=30');
    return res.json(getSnapshot());
  });

  if (options.autoStart !== false && !probeTimer) {
    runProbeCycle(timeoutMs).catch(() => {});
    probeTimer = setInterval(() => {
      runProbeCycle(timeoutMs).catch(() => {});
    }, intervalMs);
    if (typeof probeTimer.unref === 'function') probeTimer.unref();
  }

  return { runProbeCycle: () => runProbeCycle(timeoutMs), getSnapshot, recordSifenTransmission };
}

module.exports = {
  SERVICE_DEFS,
  registerSifenStatus,
  recordSifenTransmission,
  getSnapshot,
  runProbeCycle,
};
