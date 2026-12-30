(() => {
  const docEl = document.documentElement;
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  const clamp01 = (v) => Math.max(0, Math.min(1, v));
  const mapRange = (v, start, end) => clamp01((v - start) / (end - start));

  // 1. Scroll reveals (progressive enhancement)
  const initReveals = () => {
    const targets = document.querySelectorAll("[data-reveal]");
    if (!targets.length) return;

    if (reduced || !("IntersectionObserver" in window)) {
      targets.forEach((el) => el.classList.add("is-visible"));
      return;
    }

    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      },
      { threshold: 0.14, rootMargin: "0px 0px -32px 0px" }
    );

    targets.forEach((el) => observer.observe(el));
  };

  // 2. Scroll-driven Sticky SVG Pipeline (#arquitetura)
  const createPipelineController = () => {
    const section = document.querySelector("[data-pipeline]");
    if (!section) return { update: () => {} };

    const steps = Array.from(section.querySelectorAll(".pipeline-step"));
    const nodes = Array.from(section.querySelectorAll(".arch-node"));
    const pipes = [0, 1, 2].map((i) => section.querySelector(`#pipe-${i}`));
    const packets = [0, 1, 2].map((i) => section.querySelector(`[data-packet="${i}"]`));
    const pipeLengths = pipes.map((p) => (p && typeof p.getTotalLength === "function" ? p.getTotalLength() : 0));

    const counterEl = section.querySelector("[data-pipe-counter]");
    const eventEl = section.querySelector("[data-pipe-event]");
    const routeEl = section.querySelector("[data-pipe-route]");
    const statusEl = section.querySelector("[data-pipe-status]");

    const getLang = () => (window.CodeartI18n && window.CodeartI18n.getLang ? window.CodeartI18n.getLang() : "es");
    const telemetry = [
      { event: "event: whatsapp.message_in", route: "POST /vectorflow/webhook", statusPt: "200 OK · 42ms", statusEs: "200 OK · 42ms" },
      { event: "event: ai.slot_matched", route: "POST /vectorflow/route", statusPt: "200 OK · 68ms", statusEs: "200 OK · 68ms" },
      { event: "event: erp.stock_agenda_sync", route: "POST /urutau/commit", statusPt: "201 Created · 54ms", statusEs: "201 Created · 54ms" },
      { event: "event: sifen.xml_signed", route: "POST /api/facturas/{id}/enviar", statusPt: "200 Aprovado · 112ms", statusEs: "200 Aprobado · 112ms" },
    ];

    const cableWindows = [
      [0.05, 0.36],
      [0.32, 0.68],
      [0.64, 0.94],
    ];

    let activeStage = 0;
    let manualStage = null;
    let manualScrollY = 0;
    let inView = false;
    let ambientT = 0;
    let ambientRaf = null;
    let lastTs = 0;

    const placePacket = (idx, t, visible) => {
      const pipe = pipes[idx];
      const pkt = packets[idx];
      const len = pipeLengths[idx];
      if (!pipe || !pkt || !len) return;
      if (!visible || t <= 0.01 || t >= 0.99) {
        pkt.setAttribute("opacity", "0");
        return;
      }
      const pt = pipe.getPointAtLength(clamp01(t) * len);
      pkt.setAttribute("cx", pt.x.toFixed(1));
      pkt.setAttribute("cy", pt.y.toFixed(1));
      pkt.setAttribute("opacity", "1");
    };

    const setStageUI = (stage) => {
      activeStage = stage;
      steps.forEach((el, i) => {
        el.classList.toggle("is-active", i === stage);
        el.classList.toggle("is-done", i < stage);
      });
      nodes.forEach((el, i) => {
        el.classList.toggle("is-active", i === stage);
        el.classList.toggle("is-done", i < stage);
      });

      const meta = telemetry[stage] || telemetry[0];
      if (counterEl) counterEl.textContent = `Etapa 0${stage + 1} / 04`;
      if (eventEl) eventEl.textContent = meta.event;
      if (routeEl) routeEl.textContent = meta.route;
      if (statusEl) statusEl.textContent = getLang() === "es" ? meta.statusEs : meta.statusPt;
    };

    const applyProgress = (p) => {
      document.addEventListener("codeart:langchange", () => setStageUI(activeStage));

    if (reduced) {
        pipes.forEach((pipe) => {
          if (pipe) pipe.style.strokeDashoffset = "0";
        });
        packets.forEach((pkt) => pkt && pkt.setAttribute("opacity", "0"));
        return;
      }

      pipes.forEach((pipe, idx) => {
        if (!pipe) return;
        const [start, end] = cableWindows[idx];
        const t = mapRange(p, start, end);
        pipe.style.strokeDashoffset = (1 - t).toFixed(4);
        if (t > 0.02 && t < 0.98) {
          placePacket(idx, t, true);
        }
      });
    };

    // Ambient traveling pulse along the active cable
    const tickAmbient = (ts) => {
      if (!inView || reduced || document.visibilityState === "hidden") {
        ambientRaf = null;
        lastTs = 0;
        return;
      }
      if (!lastTs) lastTs = ts;
      const dt = Math.min(0.05, (ts - lastTs) / 1000);
      lastTs = ts;
      ambientT = (ambientT + dt * 0.55) % 1;

      const activePipeIdx = Math.min(2, Math.max(0, activeStage === 0 ? 0 : activeStage - 1));
      pipes.forEach((pipe, idx) => {
        if (!pipe) return;
        const drawn = parseFloat(pipe.style.strokeDashoffset || "1") < 0.08;
        if (idx === activePipeIdx && drawn) {
          placePacket(idx, ambientT, true);
        } else if (parseFloat(pipe.style.strokeDashoffset || "1") <= 0.02 || parseFloat(pipe.style.strokeDashoffset || "1") >= 0.98) {
          placePacket(idx, 0, false);
        }
      });

      ambientRaf = requestAnimationFrame(tickAmbient);
    };

    const startAmbient = () => {
      if (!ambientRaf && inView && !reduced && document.visibilityState !== "hidden") {
        ambientRaf = requestAnimationFrame(tickAmbient);
      }
    };

    if ("IntersectionObserver" in window) {
      const visObserver = new IntersectionObserver(
        (entries) => {
          inView = entries[0]?.isIntersecting ?? false;
          if (inView) startAmbient();
        },
        { threshold: 0.05 }
      );
      visObserver.observe(section);
    }

    document.addEventListener("visibilitychange", () => {
      if (document.visibilityState === "visible") startAmbient();
    });

    // Click any stage card to jump/preview immediately
    steps.forEach((btn, idx) => {
      btn.addEventListener("click", () => {
        manualStage = idx;
        manualScrollY = window.scrollY;
        setStageUI(idx);
        const stageProgress = [0.22, 0.48, 0.78, 1.0][idx];
        applyProgress(stageProgress);
      });
    });

    const update = () => {
      if (manualStage !== null && Math.abs(window.scrollY - manualScrollY) < 40) {
        return;
      }
      manualStage = null;

      const rect = section.getBoundingClientRect();
      const vh = window.innerHeight || 900;
      const total = Math.max(1, rect.height - vh * 0.42);
      const p = clamp01((vh * 0.48 - rect.top) / total);

      applyProgress(p);

      let stage = 0;
      if (p >= 0.72) stage = 3;
      else if (p >= 0.46) stage = 2;
      else if (p >= 0.2) stage = 1;

      if (stage !== activeStage) setStageUI(stage);
    };

    document.addEventListener("codeart:langchange", () => setStageUI(activeStage));

    if (reduced) {
      applyProgress(1);
    } else {
      update();
    }

    return { update };
  };

  // 3. Hero Workflow Step Pulse
  const initHeroWorkflow = () => {
    const wf = document.querySelector(".workflow");
    if (!wf || reduced) return;

    let step = 0;
    let paused = false;
    let timer = null;

    const renderStep = () => {
      const checked = wf.querySelector(".workflow-switch input:checked");
      const key = checked ? checked.id.replace("fluxo-", "") : "agenda";
      const panel = wf.querySelector(`.workflow-panel[data-workflow="${key}"]`);
      if (!panel) return;
      const items = panel.querySelectorAll("li[data-wf-step]");
      items.forEach((li, idx) => li.classList.toggle("is-pulse", idx === step));
    };

    const start = () => {
      if (timer) return;
      renderStep();
      timer = window.setInterval(() => {
        if (paused || document.visibilityState === "hidden") return;
        step = (step + 1) % 3;
        renderStep();
      }, 1800);
    };

    wf.addEventListener("mouseenter", () => { paused = true; });
    wf.addEventListener("mouseleave", () => { paused = false; });
    wf.addEventListener("focusin", () => { paused = true; });
    wf.addEventListener("focusout", () => { paused = false; });
    wf.addEventListener("change", () => {
      step = 0;
      renderStep();
    });

    start();
  };

  // 4. Interactive API Simulator (#sobre)
  const initApiSim = () => {
    const sim = document.querySelector("[data-api-sim]");
    if (!sim) return;

    const getLang = () => (window.CodeartI18n && window.CodeartI18n.getLang ? window.CodeartI18n.getLang() : "es");
    const endpoints = {
      agenda: {
        method: "POST",
        path: "/api/v1/agenda/reserva",
        payload: '{ "cliente": "Marina", "horario": "14:00", "origem": "whatsapp" }',
        code: "201",
        msgPt: "Reserva criada",
        msgEs: "Reserva creada",
        latency: "64ms",
      },
      sifen: {
        method: "POST",
        path: "/api/facturas",
        payload: '{ "empresa_id": 1, "cliente_id": 42, "tipo_documento": "FE", "total": 240000 }',
        code: "201",
        msgPt: "Fatura gerada · X-API-Token",
        msgEs: "Factura generada · X-API-Token",
        latency: "118ms",
      },
      pedido: {
        method: "POST",
        path: "/api/v1/pedidos/mesa",
        payload: '{ "mesa": "04", "item": "Pizza margherita", "canal": "qr" }',
        code: "201",
        msgPt: "Pedido #042 enviado",
        msgEs: "Pedido #042 enviado",
        latency: "39ms",
      },
    };

    const tabs = Array.from(sim.querySelectorAll("[data-api-tab]"));
    const trigger = sim.querySelector("[data-api-trigger]");
    const endpointEl = sim.querySelector("[data-api-endpoint]");
    const payloadEl = sim.querySelector("[data-api-payload]");
    const codeEl = sim.querySelector("[data-api-code]");
    const msgEl = sim.querySelector("[data-api-msg]");
    const latencyEl = sim.querySelector("[data-api-latency]");

    let current = "agenda";
    let fireTimeout = null;

    const fireTrace = () => {
      if (reduced) return;
      sim.classList.remove("is-firing");
      void sim.offsetWidth;
      sim.classList.add("is-firing");
      clearTimeout(fireTimeout);
      fireTimeout = setTimeout(() => sim.classList.remove("is-firing"), 520);
    };

    const selectTab = (key, jitter = false) => {
      const data = endpoints[key];
      if (!data) return;
      current = key;
      tabs.forEach((tab) => {
        tab.setAttribute("aria-selected", String(tab.dataset.apiTab === key));
      });
      if (endpointEl) endpointEl.innerHTML = `<b>${data.method}</b> ${data.path}`;
      if (payloadEl) payloadEl.textContent = data.payload;
      if (codeEl) codeEl.textContent = data.code;
      if (msgEl) msgEl.textContent = getLang() === "es" ? data.msgEs : data.msgPt;
      if (latencyEl) {
        const base = parseInt(data.latency, 10);
        const ms = jitter ? base + Math.floor(Math.random() * 11 - 4) : base;
        latencyEl.textContent = `${ms}ms`;
      }
      fireTrace();
    };

    tabs.forEach((tab) => {
      tab.addEventListener("click", () => selectTab(tab.dataset.apiTab, false));
    });

    if (trigger) {
      trigger.addEventListener("click", () => selectTab(current, true));
    }
    document.addEventListener("codeart:langchange", () => selectTab(current, false));

    if (!reduced && "IntersectionObserver" in window) {
      const obs = new IntersectionObserver(
        (entries) => {
          if (!entries[0]?.isIntersecting) return;
          fireTrace();
          obs.disconnect();
        },
        { threshold: 0.35 }
      );
      obs.observe(sim);
    }
  };

  // 5. Pointer Spotlight
  const initSpotlight = () => {
    if (!finePointer || reduced) return;
    const cards = document.querySelectorAll(".spotlight");
    cards.forEach((card) => {
      card.addEventListener("pointermove", (event) => {
        const rect = card.getBoundingClientRect();
        card.style.setProperty("--mx", `${event.clientX - rect.left}px`);
        card.style.setProperty("--my", `${event.clientY - rect.top}px`);
      });
    });
  };

  // 5b. Interactive Visual Catalog (#catalogo)
  const initCatalog = () => {
    const root = document.querySelector("[data-catalog]");
    if (!root) return;

    const tabs = Array.from(root.querySelectorAll("[data-catalog-tab]"));
    const panels = Array.from(root.querySelectorAll("[data-catalog-panel]"));

    tabs.forEach((tab) => {
      tab.addEventListener("click", () => {
        const target = tab.dataset.catalogTab;
        tabs.forEach((t) => t.setAttribute("aria-selected", String(t.dataset.catalogTab === target)));
        panels.forEach((panel) => {
          panel.hidden = panel.dataset.catalogPanel !== target;
        });
      });
    });

    const getLang = () => (window.CodeartI18n && window.CodeartI18n.getLang ? window.CodeartI18n.getLang() : "es");

    panels.forEach((panel) => {
      const stageImg = panel.querySelector("[data-stage-img]");
      const stageTitle = panel.querySelector("[data-stage-title]");
      const stageCaption = panel.querySelector("[data-stage-caption]");
      const screenBtn = panel.querySelector(".catalog-screen-btn");
      const zoomBtn = panel.querySelector("[data-lightbox-trigger]");
      const shotBtns = Array.from(panel.querySelectorAll("[data-shot-btn]"));

      const applyShot = (btn) => {
        if (!btn) return;
        const isPt = getLang() === "pt";
        const { shotSrc, shotTitle, shotCaption, shotTitlePt, shotCaptionPt } = btn.dataset;
        const activeTitle = (isPt && shotTitlePt) || shotTitle || "";
        const activeCaption = (isPt && shotCaptionPt) || shotCaption || "";

        shotBtns.forEach((b) => b.classList.toggle("is-active", b === btn));
        if (stageImg && shotSrc) {
          stageImg.src = shotSrc;
          stageImg.alt = activeTitle;
        }
        if (stageTitle) stageTitle.textContent = activeTitle;
        if (stageCaption) stageCaption.textContent = activeCaption;
        if (screenBtn) {
          screenBtn.dataset.lightboxSrc = shotSrc || "";
          screenBtn.dataset.lightboxTitle = shotTitle || "";
          screenBtn.dataset.lightboxCaption = shotCaption || "";
          screenBtn.dataset.lightboxTitlePt = shotTitlePt || "";
          screenBtn.dataset.lightboxCaptionPt = shotCaptionPt || "";
        }
      };

      shotBtns.forEach((btn) => {
        btn.addEventListener("click", () => applyShot(btn));
      });

      document.addEventListener("codeart:langchange", () => {
        const active = panel.querySelector("[data-shot-btn].is-active") || shotBtns[0];
        applyShot(active);
      });

      if (zoomBtn && screenBtn) {
        zoomBtn.addEventListener("click", () => screenBtn.click());
      }

      applyShot(panel.querySelector("[data-shot-btn].is-active") || shotBtns[0]);
    });
  };

  // 5c. Lightbox dialog for full-screen screenshot inspection
  const initLightbox = () => {
    const dialog = document.getElementById("lightbox");
    if (!dialog || typeof dialog.showModal !== "function") return;

    const getLang = () => (window.CodeartI18n && window.CodeartI18n.getLang ? window.CodeartI18n.getLang() : "es");
    const bodyEl = dialog.querySelector("[data-lightbox-body]");
    const titleEl = dialog.querySelector("[data-lightbox-title]");
    const captionEl = dialog.querySelector("[data-lightbox-caption]");
    const closeBtn = dialog.querySelector("[data-lightbox-close]");
    let imgEl = dialog.querySelector("[data-lightbox-img]");

    document.addEventListener("click", (event) => {
      const trigger = event.target.closest("[data-lightbox-src]");
      if (!trigger) return;
      event.preventDefault();
      const isPt = getLang() === "pt";
      const { lightboxSrc, lightboxTitle, lightboxCaption, lightboxTitlePt, lightboxCaptionPt } = trigger.dataset;
      const activeTitle = (isPt && lightboxTitlePt) || lightboxTitle || "";
      const activeCaption = (isPt && lightboxCaptionPt) || lightboxCaption || "";
      if (!imgEl && bodyEl) {
        imgEl = document.createElement("img");
        imgEl.setAttribute("data-lightbox-img", "");
        imgEl.width = 1440;
        imgEl.height = 900;
        bodyEl.appendChild(imgEl);
      }
      if (imgEl) {
        imgEl.src = lightboxSrc || "";
        imgEl.alt = activeTitle;
      }
      if (titleEl) titleEl.textContent = activeTitle;
      if (captionEl) captionEl.textContent = activeCaption;
      dialog.showModal();
    });

    if (closeBtn) {
      closeBtn.addEventListener("click", () => dialog.close());
    }
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) dialog.close();
    });
  };

  // 6. Master Scroll Loop (Header + Progress Bar + Sticky Pipeline)
  const header = document.querySelector(".site-header");
  const pipeline = createPipelineController();
  let scrollRaf = false;

  const onScrollFrame = () => {
    scrollRaf = false;
    const maxScroll = Math.max(1, docEl.scrollHeight - window.innerHeight);
    const progress = clamp01(window.scrollY / maxScroll);
    docEl.style.setProperty("--page-progress", progress.toFixed(4));
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 24);
    pipeline.update();
  };

  const requestScrollUpdate = () => {
    if (scrollRaf) return;
    scrollRaf = true;
    requestAnimationFrame(onScrollFrame);
  };

  window.addEventListener("scroll", requestScrollUpdate, { passive: true });
  window.addEventListener("resize", requestScrollUpdate, { passive: true });

  // 4b. ArteFact API Explorer (sifen-api/index.html)
  const initApiExplorer = () => {
    const root = document.querySelector("[data-api-explorer]");
    if (!root) return;

    const getLang = () => (window.CodeartI18n && window.CodeartI18n.getLang ? window.CodeartI18n.getLang() : "es");
    const items = {
      crear: {
        method: "POST",
        path: "/api/facturas",
        tag: "Facturas",
        auth: "X-API-Token | Bearer JWT",
        descPt: "Cria uma nova fatura eletrônica em rascunho vinculada à empresa, cliente e itens com IVA.",
        descEs: "Crea una nueva factura electrónica en borrador vinculada a empresa, cliente e ítems con IVA.",
        sample: `POST https://de.codeart.com.py/api/facturas
X-API-Token: <seu-token-api>

{
  "empresa_id": 1,
  "cliente_id": 42,
  "tipo_documento": "FE",
  "establecimiento": "001",
  "punto_expedicion": "001",
  "moneda": "PYG",
  "items": [
    { "descripcion": "Servicio SaaS", "cantidad": 1, "precio_unitario": 240000, "iva": 10 }
  ]
}`,
      },
      enviar: {
        method: "POST",
        path: "/api/facturas/{id}/enviar",
        tag: "Facturas",
        auth: "X-API-Token | Bearer JWT",
        descPt: "Gera o XML, assina com o certificado .p12/.pfx da empresa e transmite ao SIFEN.",
        descEs: "Genera el XML, firma con el certificado .p12/.pfx de la empresa y transmite a SIFEN.",
        sample: `POST https://de.codeart.com.py/api/facturas/128/enviar
X-API-Token: <seu-token-api>

// Resposta 200 OK
{
  "id": 128,
  "cdc": "01800123456001001000012822026123011234567890",
  "estado_sifen": "APROBADO",
  "codigo_respuesta": "0260"
}`,
      },
      kude: {
        method: "GET",
        path: "/api/facturas/{id}/kude",
        tag: "Facturas · KuDE",
        auth: "X-API-Token | Público /public/kude/{cdc}",
        descPt: "Gera e retorna o KuDE em PDF pronto para impressão ou envio ao cliente, com QR Code oficial.",
        descEs: "Genera y devuelve el KuDE en PDF listo para imprimir o enviar al cliente, con QR oficial.",
        sample: `GET https://de.codeart.com.py/api/facturas/128/kude
X-API-Token: <seu-token-api>

// Acesso público por CDC (sem token):
GET https://de.codeart.com.py/public/kude/{cdc}`,
      },
      lote: {
        method: "POST",
        path: "/api/facturas/lote/enviar",
        tag: "Lotes",
        auth: "X-API-Token | Bearer JWT",
        descPt: "Agrupa faturas pendentes e envia em lote para o SIFEN, retornando o número de protocolo para consulta.",
        descEs: "Agrupa facturas pendientes y envía por lote a SIFEN, devolviendo el número de protocolo.",
        sample: `POST https://de.codeart.com.py/api/facturas/lote/enviar
X-API-Token: <seu-token-api>

{
  "empresa_id": 1,
  "factura_ids": [129, 130, 131]
}
// Consulta posterior: GET /api/facturas/lote/{numeroProtocolo}/consultar`,
      },
      ruc: {
        method: "GET",
        path: "/api/consultas/ruc/{ruc}",
        tag: "Consultas",
        auth: "X-API-Token | Bearer JWT",
        descPt: "Consulta diretamente no SIFEN os dados cadastrais e situação de um RUC paraguaio.",
        descEs: "Consulta directamente en SIFEN los datos registrales y estado de un RUC paraguayo.",
        sample: `GET https://de.codeart.com.py/api/consultas/ruc/80012345
X-API-Token: <seu-token-api>

// Resposta 200 OK
{
  "ruc": "80012345",
  "dv": "6",
  "razon_social": "EMPRESA EJEMPLO S.A.",
  "estado": "ACTIVO"
}`,
      },
      evento: {
        method: "POST",
        path: "/api/eventos/cancelacion",
        tag: "Eventos",
        auth: "X-API-Token | Bearer JWT",
        descPt: "Registra e envia evento de cancelamento de documento eletrônico ou inutilização de numeração.",
        descEs: "Registra y envía evento de cancelación de documento electrónico o inutilización de rango.",
        sample: `POST https://de.codeart.com.py/api/eventos/cancelacion
X-API-Token: <seu-token-api>

{
  "empresa_id": 1,
  "cdc": "01800123456001001000012822026123011234567890",
  "motivo": "Error en datos del receptor"
}`,
      },
    };

    const buttons = Array.from(root.querySelectorAll("[data-exp-btn]"));
    const routeEl = root.querySelector("[data-exp-route]");
    const authEl = root.querySelector("[data-exp-auth]");
    const descEl = root.querySelector("[data-exp-desc]");
    const codeEl = root.querySelector("[data-exp-code]");

    let activeKey = "crear";

    const select = (key) => {
      const item = items[key];
      if (!item) return;
      activeKey = key;
      buttons.forEach((btn) => btn.setAttribute("aria-selected", String(btn.dataset.expBtn === key)));
      if (routeEl) routeEl.textContent = `${item.method} ${item.path}`;
      if (authEl) authEl.textContent = item.auth;
      if (descEl) descEl.textContent = getLang() === "es" ? item.descEs : item.descPt;
      if (codeEl) codeEl.textContent = item.sample;
    };

    buttons.forEach((btn) => btn.addEventListener("click", () => select(btn.dataset.expBtn)));
    document.addEventListener("codeart:langchange", () => select(activeKey));
    select(activeKey);
  };

  initReveals();
  initHeroWorkflow();
  initApiSim();
  initApiExplorer();
  initSpotlight();
  initCatalog();
  initLightbox();
  onScrollFrame();
})();
