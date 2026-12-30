/**
 * CodeArt SIFEN Monitor — Serviço Standalone (zero dependências, Node 18+)
 *
 * Roda de forma totalmente independente do projeto ArteFact.
 * Sonda diretamente os 6 Web Services oficiais de produção em sifen.set.gov.py
 * a cada 60s, persiste histórico de 90 dias em JSON e expõe:
 *   - GET /api/public/sifen-status  (também /status e /)
 *   - GET /health
 */

const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');

const PORT = Number(process.env.PORT || 3099);
const HOST = process.env.HOST || '0.0.0.0';
const PROBE_INTERVAL_MS = Number(process.env.PROBE_INTERVAL_MS || 60_000);
const PROBE_TIMEOUT_MS = Number(process.env.PROBE_TIMEOUT_MS || 8_000);
const HISTORY_FILE = process.env.HISTORY_FILE || path.join(__dirname, 'sifen-status-history.json');
const CORS_ORIGIN = process.env.CORS_ORIGIN || '*';

const WARN_LATENCY_MS = 6_000;
const OUTAGE_STREAK_MINUTES = 3;
const MAX_HISTORY_DAYS = 90;
const MAX_INCIDENTS = 40;
const DAY_MS = 24 * 60 * 60 * 1000;

const SERVICE_DEFS = [
  { id: 'recepcion_sincronica', endpoint: 'https://sifen.set.gov.py/de/ws/sync/recibe.wsdl?wsdl' },
  { id: 'recepcion_lotes', endpoint: 'https://sifen.set.gov.py/de/ws/async/recibe-lote.wsdl?wsdl' },
  { id: 'consulta_lotes', endpoint: 'https://sifen.set.gov.py/de/ws/consultas/consulta-lote.wsdl?wsdl' },
  { id: 'consulta_documentos', endpoint: 'https://sifen.set.gov.py/de/ws/consultas/consulta.wsdl?wsdl' },
  { id: 'consulta_ruc', endpoint: 'https://sifen.set.gov.py/de/ws/consultas/consulta-ruc.wsdl?wsdl' },
  { id: 'eventos', endpoint: 'https://sifen.set.gov.py/de/ws/eventos/evento.wsdl?wsdl' },
];

function createEmptyState() {
  return {
    updatedAt: null,
    services: {},
    daily: {},
    incidents: [],
    openIncident: null,
    probeFailStreak: 0,
  };
}

let state = createEmptyState();
let probeInFlight = false;
const startedAt = Date.now();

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

function loadHistory() {
  try {
    if (!fs.existsSync(HISTORY_FILE)) return;
    const raw = JSON.parse(fs.readFileSync(HISTORY_FILE, 'utf8'));
    if (!raw || typeof raw !== 'object') return;
    state = {
      ...createEmptyState(),
      ...raw,
      services: raw.services && typeof raw.services === 'object' ? raw.services : {},
      daily: raw.daily && typeof raw.daily === 'object' ? raw.daily : {},
      incidents: Array.isArray(raw.incidents) ? raw.incidents.slice(0, MAX_INCIDENTS) : [],
    };
  } catch {
    state = createEmptyState();
  }
}

function saveHistory() {
  try {
    fs.mkdirSync(path.dirname(HISTORY_FILE), { recursive: true });
    const tmp = `${HISTORY_FILE}.tmp`;
    fs.writeFileSync(tmp, JSON.stringify(state, null, 2), 'utf8');
    fs.renameSync(tmp, HISTORY_FILE);
  } catch {
    // Mantém o serviço operando em memória mesmo se o disco falhar
  }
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

function updateIncidentTracker(affectedIds, isOutage) {
  const nowIso = new Date().toISOString();
  if (isOutage) {
    if (!state.openIncident) {
      state.openIncident = {
        id: `inc-${Date.now()}`,
        startedAt: nowIso,
        endedAt: null,
        durationMinutes: null,
        source: 'probe',
        services: [...new Set(affectedIds)],
        title: 'Interrupción detectada por sondas directas en sifen.set.gov.py',
        description: `Servicios afectados: ${[...new Set(affectedIds)].join(', ')}.`,
      };
    } else {
      const merged = [...new Set([...state.openIncident.services, ...affectedIds])];
      state.openIncident.services = merged;
      state.openIncident.description = `Servicios afectados: ${merged.join(', ')}.`;
    }
    return;
  }

  if (state.openIncident) {
    const startedMs = Date.parse(state.openIncident.startedAt) || Date.now();
    const durationMinutes = Math.max(1, Math.round((Date.now() - startedMs) / 60_000));
    state.incidents = [{ ...state.openIncident, endedAt: nowIso, durationMinutes }, ...state.incidents].slice(0, MAX_INCIDENTS);
    state.openIncident = null;
  }
}

async function probeEndpoint(def) {
  const started = Date.now();
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), PROBE_TIMEOUT_MS);

  try {
    const res = await fetch(def.endpoint, {
      method: 'GET',
      signal: controller.signal,
      redirect: 'follow',
      headers: {
        'User-Agent': 'CodeArt-SIFEN-Monitor/2.0',
        Accept: 'text/xml, application/xml, */*',
      },
    });
    const latencyMs = Date.now() - started;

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

async function runProbeCycle() {
  if (probeInFlight) return getSnapshot();
  probeInFlight = true;

  try {
    const results = await Promise.all(SERVICE_DEFS.map(probeEndpoint));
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
      if (!state.daily[item.id][today]) state.daily[item.id][today] = { total: 0, ok: 0, status: 'unknown' };
      const bucket = state.daily[item.id][today];
      bucket.total += 1;
      if (item.status !== 'down') bucket.ok += 1;
      bucket.status = worstStatus(bucket.status, item.status);
      pruneOldDays(state.daily[item.id]);

      if (item.status === 'down') downIds.push(item.id);
    }

    state.updatedAt = new Date().toISOString();

    const majorityDown = downIds.length >= 2 || downIds.includes('recepcion_sincronica');
    state.probeFailStreak = majorityDown ? (state.probeFailStreak || 0) + 1 : 0;

    if (state.probeFailStreak >= OUTAGE_STREAK_MINUTES) {
      updateIncidentTracker(downIds, true);
    } else if (downIds.length === 0) {
      updateIncidentTracker([], false);
    }

    saveHistory();
  } finally {
    probeInFlight = false;
  }

  return getSnapshot();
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

  let overall = 'normal';
  if (unknownCount === services.length) overall = 'unknown';
  else if (downCount >= 2 || services.some((s) => s.id === 'recepcion_sincronica' && s.status === 'down')) overall = 'down';
  else if (downCount === 1 || warnCount >= 1) overall = 'degraded';

  let totalChecksToday = 0;
  let okChecksToday = 0;
  for (const def of SERVICE_DEFS) {
    const bucket = state.daily[def.id] && state.daily[def.id][today];
    if (!bucket) continue;
    totalChecksToday += bucket.total || 0;
    okChecksToday += bucket.ok || 0;
  }

  const availabilityToday = totalChecksToday ? Number(((okChecksToday / totalChecksToday) * 100).toFixed(2)) : null;
  const typicalLatencyMs = median(services.map((s) => s.latencyMs));
  const incidents = state.openIncident
    ? [state.openIncident, ...state.incidents].slice(0, MAX_INCIDENTS)
    : state.incidents.slice(0, MAX_INCIDENTS);

  return {
    overall,
    updatedAt: state.updatedAt || new Date().toISOString(),
    source: 'codeart-monitor',
    availabilityToday,
    typicalLatencyMs,
    telemetry: {
      mode: 'probe-only',
      availabilityToday,
      availability90d: computeUptime(state.daily.recepcion_sincronica),
      typicalLatencyMs,
      samplesToday: 0,
      history: buildDailyHistory(state.daily.recepcion_sincronica, 30),
    },
    services,
    incidents,
  };
}

function sendJson(res, statusCode, body) {
  res.writeHead(statusCode, {
    'Content-Type': 'application/json; charset=utf-8',
    'Access-Control-Allow-Origin': CORS_ORIGIN,
    'Access-Control-Allow-Methods': 'GET, OPTIONS',
    'Cache-Control': 'public, max-age=30',
  });
  res.end(JSON.stringify(body));
}

loadHistory();

const server = http.createServer((req, res) => {
  const urlPath = (req.url || '/').split('?')[0];

  if (req.method === 'OPTIONS') {
    res.writeHead(204, {
      'Access-Control-Allow-Origin': CORS_ORIGIN,
      'Access-Control-Allow-Methods': 'GET, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
    });
    return res.end();
  }

  if (req.method === 'GET' && urlPath === '/health') {
    return sendJson(res, 200, {
      ok: true,
      uptimeSec: Math.round((Date.now() - startedAt) / 1000),
      updatedAt: state.updatedAt,
    });
  }

  if (req.method === 'GET' && (urlPath === '/' || urlPath === '/status' || urlPath === '/api/public/sifen-status')) {
    return sendJson(res, 200, getSnapshot());
  }

  return sendJson(res, 404, { error: 'Not found' });
});

server.listen(PORT, HOST, () => {
  console.log(`[sifen-monitor] listening on http://${HOST}:${PORT}/api/public/sifen-status`);
  runProbeCycle().catch(() => {});
});

const timer = setInterval(() => {
  runProbeCycle().catch(() => {});
}, PROBE_INTERVAL_MS);
if (typeof timer.unref === 'function') timer.unref();

function shutdown() {
  clearInterval(timer);
  saveHistory();
  server.close(() => process.exit(0));
}

process.on('SIGINT', shutdown);
process.on('SIGTERM', shutdown);
