(() => {
  const STATUS_URL = window.CODEART_SIFEN_STATUS_URL || "/api/public/sifen-status";
  const DNIT_URL = "https://semaforo-sifen.dnit.gov.py/semaforo/";

  const SERVICE_ORDER = [
    "recepcion_sincronica",
    "recepcion_lotes",
    "consulta_lotes",
    "consulta_documentos",
    "consulta_ruc",
    "eventos",
  ];

  const LABELS = {
    pt: {
      serviceNames: {
        recepcion_sincronica: "Recepção sincrônica",
        recepcion_lotes: "Recepção de lotes",
        consulta_lotes: "Consulta de lotes",
        consulta_documentos: "Consulta de documentos",
        consulta_ruc: "Consulta de RUC",
        eventos: "Eventos",
      },
      badge: {
        loading: "SIFEN: consultando...",
        normal: "SIFEN: Normal",
        degraded: "SIFEN: Lento",
        down: "SIFEN: Instável",
        fallback: "Estado SIFEN",
      },
      widget: {
        loadingTitle: "Consultando estado do SIFEN...",
        loadingSub: "Verificando resposta direta de sifen.set.gov.py.",
        normalTitle: "SIFEN operando normalmente",
        normalSub: "Sondas diretas da CodeArt em sifen.set.gov.py respondendo sem interrupções.",
        degradedTitle: "SIFEN com lentidão ou intermitência",
        degradedSub: "Um ou mais web services do SIFEN apresentam atraso acima do habitual.",
        downTitle: "SIFEN com instabilidade detectada",
        downSub: "Falha nas sondas diretas em sifen.set.gov.py ou nos envios do ArteFact.",
        fallbackTitle: "Monitoramento independente CodeArt · SIFEN",
        fallbackSub: "Suba o serviço sifen-monitor (Docker Compose / Coolify) para ativar /api/public/sifen-status com sondas diretas em sifen.set.gov.py.",
      },
      telemetry: {
        title: "O que vemos nos envios reais do ArteFact",
        liveSub: "Métrica calculada a partir das transmissões reais do ArteFact hoje.",
        probeOnlySub: "Sem envios reais hoje — exibindo resultado das sondas diretas a cada 60s em sifen.set.gov.py.",
        fallbackSub: "Quando o monitor independente estiver ativo na API, este painel mostrará disponibilidade, latência mediana e histórico de 30 dias.",
        today: "Disp. hoje",
        d90: "Disp. 90d",
        latency: "Latência típica",
        samples: "Envios hoje",
      },
      page: {
        bannerOkTitle: "Funciona normalmente",
        bannerOkSub: "Os 6 web services de produção do SIFEN (sifen.set.gov.py) estão respondendo normalmente às sondas diretas.",
        bannerWarnTitle: "Lentidão detectada",
        bannerWarnSub: "Um ou mais serviços do SIFEN estão com latência acima de 6 s ou intermitência.",
        bannerDownTitle: "Instabilidade ou queda no SIFEN",
        bannerDownSub: "Nossas sondas diretas ou envios reais detectaram falha em sifen.set.gov.py. Recomendamos envio em lote ou reenvio dentro do prazo de 72h.",
        bannerFallbackTitle: "Monitor independente aguardando ativação",
        bannerFallbackSub: "O endpoint /api/public/sifen-status (serviço sifen-monitor) ainda não está respondendo neste domínio. Ele sonda os 6 web services de sifen.set.gov.py sem depender do Semáforo da DNIT e sem alterar o ArteFact.",
        updatedPrefix: "Atualizado às",
        paraguayTime: "hora do Paraguai",
        pendingSync: "Aguardando /api/public/sifen-status",
        sourceMonitor: "Monitor CodeArt",
        sourcePending: "Pendente na API",
        statusOk: "Normal",
        statusWarn: "Lento",
        statusDown: "Indisponível",
        statusPending: "Aguardando sonda",
        latencyLabel: "Latência",
        uptimeLabel: "Disp. 90d",
        noIncidents: "Nenhum incidente registrado pelo monitor nos últimos 90 dias.",
        fallbackIncidents: "Assim que o serviço sifen-monitor estiver ativo em /api/public/sifen-status, as quedas detectadas aparecerão aqui automaticamente.",
        dnitRefLabel: "Referência externa opcional: Semáforo DNIT",
        ongoing: "Em andamento",
        durationPrefix: "Duração",
        servicesPrefix: "Serviços",
        sourceTraffic: "Envios reais ArteFact",
        sourceProbe: "Sondas diretas SIFEN",
      },
    },
    es: {
      serviceNames: {
        recepcion_sincronica: "Recepción sincrónica",
        recepcion_lotes: "Recepción de lotes",
        consulta_lotes: "Consulta de lotes",
        consulta_documentos: "Consulta de documentos",
        consulta_ruc: "Consulta de RUC",
        eventos: "Eventos",
      },
      badge: {
        loading: "SIFEN: consultando...",
        normal: "SIFEN: Normal",
        degraded: "SIFEN: Lento",
        down: "SIFEN: Inestable",
        fallback: "Estado SIFEN",
      },
      widget: {
        loadingTitle: "Consultando estado de SIFEN...",
        loadingSub: "Verificando respuesta directa de sifen.set.gov.py.",
        normalTitle: "SIFEN funcionando con normalidad",
        normalSub: "Sondas directas de CodeArt en sifen.set.gov.py respondiendo sin interrupciones.",
        degradedTitle: "SIFEN con lentitud o intermitencia",
        degradedSub: "Uno o más servicios web de SIFEN presentan demoras.",
        downTitle: "SIFEN con inestabilidad detectada",
        downSub: "Falla en las sondas directas de sifen.set.gov.py o en los envíos de ArteFact.",
        fallbackTitle: "Monitoreo independiente CodeArt · SIFEN",
        fallbackSub: "Levantá el servicio sifen-monitor (Docker Compose / Coolify) para activar /api/public/sifen-status con sondas directas en sifen.set.gov.py.",
      },
      telemetry: {
        title: "Lo que vemos al enviar facturas en ArteFact",
        liveSub: "Métrica calculada a partir de las transmisiones reales de ArteFact hoy.",
        probeOnlySub: "Sin envíos reales hoy — mostrando el resultado de las sondas directas cada 60s en sifen.set.gov.py.",
        fallbackSub: "Cuando el monitor independiente esté activo en la API, este panel mostrará disponibilidad, latencia mediana e historial de 30 días.",
        today: "Disp. hoy",
        d90: "Disp. 90d",
        latency: "Latencia típica",
        samples: "Envíos hoy",
      },
      page: {
        bannerOkTitle: "Funciona con normalidad",
        bannerOkSub: "Los 6 servicios web de producción de SIFEN (sifen.set.gov.py) responden normalmente a las sondas directas.",
        bannerWarnTitle: "Lentitud detectada",
        bannerWarnSub: "Uno o más servicios de SIFEN presentan latencia mayor a 6 s o intermitencia.",
        bannerDownTitle: "Inestabilidad o caída en SIFEN",
        bannerDownSub: "Nuestras sondas directas o envíos reales detectaron fallas en sifen.set.gov.py. Recomendamos envío por lotes o reintentar dentro del plazo de 72 h.",
        bannerFallbackTitle: "Monitor independiente esperando activación",
        bannerFallbackSub: "El endpoint /api/public/sifen-status (servicio sifen-monitor) todavía no responde en este dominio. Sondea los 6 servicios web de sifen.set.gov.py sin depender del Semáforo de la DNIT y sin tocar ArteFact.",
        updatedPrefix: "Actualizado a las",
        paraguayTime: "hora de Paraguay",
        pendingSync: "Esperando /api/public/sifen-status",
        sourceMonitor: "Monitor CodeArt",
        sourcePending: "Pendiente en API",
        statusOk: "Normal",
        statusWarn: "Lento",
        statusDown: "Caído",
        statusPending: "Esperando sonda",
        latencyLabel: "Latencia",
        uptimeLabel: "Disp. 90d",
        noIncidents: "Sin incidentes registrados por el monitor en los últimos 90 días.",
        fallbackIncidents: "Una vez que el servicio sifen-monitor esté activo en /api/public/sifen-status, las caídas detectadas aparecerán aquí automáticamente.",
        dnitRefLabel: "Referencia externa opcional: Semáforo DNIT",
        ongoing: "En curso",
        durationPrefix: "Duración",
        servicesPrefix: "Servicios",
        sourceTraffic: "Envíos reales ArteFact",
        sourceProbe: "Sondas directas SIFEN",
      },
    },
  };

  let lastState = { mode: "loading", data: null };

  const getLang = () => (window.CodeartI18n && window.CodeartI18n.getLang ? window.CodeartI18n.getLang() : "es");
  const dict = () => LABELS[getLang()] || LABELS.pt;

  const formatPyTime = (iso) => {
    try {
      const date = iso ? new Date(iso) : new Date();
      return new Intl.DateTimeFormat(getLang() === "es" ? "es-PY" : "pt-BR", {
        hour: "2-digit",
        minute: "2-digit",
        timeZone: "America/Asuncion",
      }).format(date);
    } catch {
      return "--:--";
    }
  };

  const formatPyDateTime = (iso) => {
    try {
      const date = new Date(iso);
      return new Intl.DateTimeFormat(getLang() === "es" ? "es-PY" : "pt-BR", {
        day: "2-digit",
        month: "2-digit",
        hour: "2-digit",
        minute: "2-digit",
        timeZone: "America/Asuncion",
      }).format(date);
    } catch {
      return String(iso || "");
    }
  };

  const formatPercent = (num) =>
    typeof num === "number" && Number.isFinite(num) ? `${num.toFixed(2).replace(".", ",")}%` : "—";

  const formatLatency = (ms) => {
    if (typeof ms !== "number" || Number.isNaN(ms)) return "—";
    if (ms >= 1000) return `${(ms / 1000).toFixed(1).replace(".", ",")} s`;
    return `${ms} ms`;
  };

  const dotClassFor = (overall, isFallback) => {
    if (isFallback) return "is-fallback";
    if (overall === "normal") return "is-ok";
    if (overall === "degraded" || overall === "warn") return "is-warn";
    if (overall === "down") return "is-down";
    return "is-fallback";
  };

  const renderBadge = () => {
    const badges = document.querySelectorAll("[data-sifen-badge]");
    if (!badges.length) return;
    const d = dict().badge;

    badges.forEach((el) => {
      const dot = el.querySelector(".sifen-dot");
      const label = el.querySelector(".sifen-pill-label");
      if (!dot || !label) return;

      dot.classList.remove("is-ok", "is-warn", "is-down", "is-fallback");
      if (lastState.mode === "loading") {
        label.textContent = d.loading;
      } else if (lastState.mode === "ok" && lastState.data) {
        const ov = lastState.data.overall || "normal";
        dot.classList.add(dotClassFor(ov, ov === "unknown"));
        label.textContent = d[ov] || d.fallback;
      } else {
        dot.classList.add("is-fallback");
        label.textContent = d.fallback;
      }
    });
  };

  const renderWidget = () => {
    const widget = document.querySelector("[data-sifen-widget]");
    if (!widget) return;
    const w = dict().widget;
    const dot = widget.querySelector(".sifen-dot");
    const titleEl = widget.querySelector("[data-sifen-widget-title]");
    const subEl = widget.querySelector("[data-sifen-widget-sub]");

    if (dot) dot.classList.remove("is-ok", "is-warn", "is-down", "is-fallback");

    if (lastState.mode === "loading") {
      if (titleEl) titleEl.textContent = w.loadingTitle;
      if (subEl) subEl.textContent = w.loadingSub;
      return;
    }

    if (lastState.mode === "ok" && lastState.data) {
      const ov = lastState.data.overall || "normal";
      if (dot) dot.classList.add(dotClassFor(ov, ov === "unknown"));
      if (ov === "down") {
        if (titleEl) titleEl.textContent = w.downTitle;
        if (subEl) subEl.textContent = w.downSub;
      } else if (ov === "degraded" || ov === "warn") {
        if (titleEl) titleEl.textContent = w.degradedTitle;
        if (subEl) subEl.textContent = w.degradedSub;
      } else {
        if (titleEl) titleEl.textContent = w.normalTitle;
        if (subEl) subEl.textContent = w.normalSub;
      }
      return;
    }

    if (dot) dot.classList.add("is-fallback");
    if (titleEl) titleEl.textContent = w.fallbackTitle;
    if (subEl) subEl.textContent = w.fallbackSub;
  };

  const renderBars = (history, fallbackValue) => {
    const arr = Array.isArray(history) && history.length ? history.slice(-30) : Array(30).fill(fallbackValue);
    return arr
      .map((h) => {
        const cls = h === "normal" ? "is-ok" : h === "warn" ? "is-warn" : h === "down" ? "is-down" : "";
        return `<span class="uptime-bar ${cls}"></span>`;
      })
      .join("");
  };

  const renderTelemetry = (isLive, data) => {
    const container = document.querySelector("[data-sifen-telemetry]");
    if (!container) return;
    const t = dict().telemetry;
    const tel = data?.telemetry || null;
    const hasTraffic = Boolean(isLive && tel && tel.mode === "live");

    const subText = !isLive ? t.fallbackSub : hasTraffic ? t.liveSub : t.probeOnlySub;
    const availToday = isLive ? formatPercent(tel?.availabilityToday ?? data?.availabilityToday) : "—";
    const avail90 = isLive ? formatPercent(tel?.availability90d) : "—";
    const latency = isLive ? formatLatency(tel?.typicalLatencyMs ?? data?.typicalLatencyMs) : "—";
    const samples = isLive ? String(tel?.samplesToday ?? 0) : "—";
    const bars = renderBars(hasTraffic ? tel.history : data?.services?.[0]?.history, isLive ? "normal" : "unknown");

    container.innerHTML = `<div class="telemetry-card">
      <div class="telemetry-head">
        <div>
          <h3>${t.title}</h3>
          <p>${subText}</p>
        </div>
        <span class="service-badge ${isLive ? "is-ok" : ""}">${hasTraffic ? "ArteFact + Sondas" : isLive ? "Sondas 60s" : "sifen.set.gov.py"}</span>
      </div>
      <div class="telemetry-stats">
        <div><span>${t.today}</span><strong>${availToday}</strong></div>
        <div><span>${t.d90}</span><strong>${avail90}</strong></div>
        <div><span>${t.latency}</span><strong>${latency}</strong></div>
        <div><span>${t.samples}</span><strong>${samples}</strong></div>
      </div>
      <div class="uptime-bars" aria-hidden="true">${bars}</div>
    </div>`;
  };

  const renderStatusPage = () => {
    const page = document.querySelector("[data-sifen-page]");
    if (!page) return;

    const p = dict().page;
    const names = dict().serviceNames;
    const banner = page.querySelector("[data-sifen-banner]");
    const dot = banner?.querySelector(".sifen-dot");
    const titleEl = page.querySelector("[data-sifen-banner-title]");
    const subEl = page.querySelector("[data-sifen-banner-sub]");
    const updatedEl = page.querySelector("[data-sifen-updated]");
    const availEl = page.querySelector("[data-sifen-avail]");
    const latEl = page.querySelector("[data-sifen-latency]");
    const sourceEl = page.querySelector("[data-sifen-source]");
    const grid = page.querySelector("[data-sifen-services]");
    const incidentsEl = page.querySelector("[data-sifen-incidents]");

    const isLive = lastState.mode === "ok" && lastState.data;
    const data = isLive ? lastState.data : null;
    const ov = data?.overall || "fallback";

    if (banner) {
      banner.classList.remove("is-ok", "is-warn", "is-down", "is-fallback");
      banner.classList.add(dotClassFor(ov, !isLive || ov === "unknown"));
    }
    if (dot) {
      dot.classList.remove("is-ok", "is-warn", "is-down", "is-fallback");
      dot.classList.add(dotClassFor(ov, !isLive || ov === "unknown"));
    }

    if (isLive) {
      if (ov === "down") {
        if (titleEl) titleEl.textContent = p.bannerDownTitle;
        if (subEl) subEl.textContent = p.bannerDownSub;
      } else if (ov === "degraded" || ov === "warn") {
        if (titleEl) titleEl.textContent = p.bannerWarnTitle;
        if (subEl) subEl.textContent = p.bannerWarnSub;
      } else {
        if (titleEl) titleEl.textContent = p.bannerOkTitle;
        if (subEl) subEl.textContent = p.bannerOkSub;
      }
      if (updatedEl) {
        updatedEl.textContent = `${p.updatedPrefix} ${formatPyTime(data.updatedAt)} (${p.paraguayTime})`;
      }
      if (availEl) availEl.textContent = formatPercent(data.availabilityToday);
      if (latEl) latEl.textContent = formatLatency(data.typicalLatencyMs);
      if (sourceEl) sourceEl.textContent = p.sourceMonitor;
    } else {
      if (titleEl) titleEl.textContent = p.bannerFallbackTitle;
      if (subEl) subEl.textContent = p.bannerFallbackSub;
      if (updatedEl) updatedEl.textContent = p.pendingSync;
      if (availEl) availEl.textContent = "—";
      if (latEl) latEl.textContent = "—";
      if (sourceEl) sourceEl.textContent = p.sourcePending;
    }

    renderTelemetry(isLive, data);

    if (grid) {
      const byId = new Map((data?.services || []).map((s) => [s.id, s]));
      grid.innerHTML = SERVICE_ORDER.map((id) => {
        const svc = byId.get(id);
        const st = svc?.status || "unknown";
        const badgeCls = st === "normal" ? "is-ok" : st === "warn" ? "is-warn" : st === "down" ? "is-down" : "";
        const badgeTxt =
          st === "normal" ? p.statusOk : st === "warn" ? p.statusWarn : st === "down" ? p.statusDown : p.statusPending;
        const lat = isLive ? formatLatency(svc?.latencyMs) : "—";
        const up = isLive ? formatPercent(svc?.uptime90d) : "—";
        const bars = renderBars(svc?.history, isLive && st === "normal" ? "normal" : "unknown");

        return `<article class="service-card">
          <div class="service-card-top">
            <h3>${names[id] || id}</h3>
            <span class="service-badge ${badgeCls}">${badgeTxt}</span>
          </div>
          <div class="uptime-bars" aria-hidden="true">${bars}</div>
          <div class="service-card-meta">
            <span>${p.latencyLabel}: ${lat}</span>
            <span>${p.uptimeLabel}: ${up}</span>
          </div>
        </article>`;
      }).join("");
    }

    if (incidentsEl) {
      const list = data?.incidents || [];
      if (!isLive) {
        incidentsEl.innerHTML = `<div class="incident-empty">${p.fallbackIncidents} <a class="text-link" href="${DNIT_URL}" target="_blank" rel="noopener noreferrer">${p.dnitRefLabel}</a></div>`;
      } else if (!list.length) {
        incidentsEl.innerHTML = `<div class="incident-empty">${p.noIncidents}</div>`;
      } else {
        incidentsEl.innerHTML = list
          .map((inc) => {
            const started = inc.startedAt ? formatPyDateTime(inc.startedAt) : "";
            const dur = inc.durationMinutes ? `${inc.durationMinutes} min` : p.ongoing;
            const svcs = Array.isArray(inc.services)
              ? inc.services.map((s) => names[s] || s).join(", ")
              : "";
            const srcLabel = inc.source === "traffic" ? p.sourceTraffic : p.sourceProbe;
            return `<article class="incident-item">
              <div class="incident-head">
                <strong>${inc.title || "Incidente SIFEN"}</strong>
                <span class="service-badge ${inc.endedAt ? "is-ok" : "is-down"}">${dur}</span>
              </div>
              <p class="incident-meta">${started} · ${srcLabel}${svcs ? ` · ${p.servicesPrefix}: ${svcs}` : ""}</p>
            </article>`;
          })
          .join("");
      }
    }
  };

  const renderAll = () => {
    renderBadge();
    renderWidget();
    renderStatusPage();
  };

  const fetchStatus = async () => {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 6000);
    try {
      const res = await fetch(STATUS_URL, {
        signal: controller.signal,
        headers: { Accept: "application/json" },
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const json = await res.json();
      if (!json || typeof json !== "object") throw new Error("Invalid JSON");
      lastState = { mode: "ok", data: json };
    } catch {
      lastState = { mode: "fallback", data: null };
    } finally {
      clearTimeout(timer);
      renderAll();
    }
  };

  document.addEventListener("click", (event) => {
    const btn = event.target.closest("[data-sifen-refresh]");
    if (!btn) return;
    lastState = { mode: "loading", data: null };
    renderAll();
    fetchStatus();
  });

  document.addEventListener("codeart:langchange", renderAll);

  renderAll();
  fetchStatus();

  window.setInterval(() => {
    if (document.visibilityState === "visible") fetchStatus();
  }, 60000);
})();
