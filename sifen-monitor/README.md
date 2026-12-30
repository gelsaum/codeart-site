# CodeArt SIFEN Monitor (Standalone / Coolify)

Serviço independente em **Node.js 20+** (zero dependências externas, sem `npm install`) que sonda diretamente os **6 Web Services oficiais do SIFEN** (`sifen.set.gov.py`) a cada 60 segundos, sem depender do Semáforo da DNIT e sem alterar o projeto do ArteFact.

## Opção 1 — Deploy no Coolify (Recomendado)

O repositório já vem com `docker-compose.yml`, `Dockerfile`, `nginx.conf` e `sifen-monitor/Dockerfile` prontos para o Coolify:

1. No **Coolify**, clique em **+ New Resource → Public Repository** (ou **Private Repository**).
2. Informe o repositório: `https://github.com/gelsaum/codeart-site.git` (branch `main`).
3. Em **Build Pack**, escolha **Docker Compose** (caminho padrão `/docker-compose.yml`).
4. Na aba do serviço **`site`**, defina o domínio do site (ex.: `https://codeart.com.py` ou `https://www.codeart.com.py`) e a porta interna **`80`**.
   - **Não** precisa definir domínio para o serviço **`sifen-monitor`** — o Nginx do `site` já faz proxy interno de `/api/public/sifen-status` e `/health` para `http://sifen-monitor:3099` (mesmo domínio, zero CORS extra).
5. Clique em **Deploy**. O volume `sifen_history` persiste o histórico de 90 dias em `/data/sifen-status-history.json`.

## Opção 2 — Subir na VPS manualmente com PM2

```bash
cd /opt/sifen-monitor
pm2 start server.js --name sifen-monitor
pm2 save
```

Teste localmente na VPS:

```bash
curl http://127.0.0.1:3099/health
curl http://127.0.0.1:3099/api/public/sifen-status
```

> Se servir o monitor em outro domínio (ex.: `https://status.codeart.com.py/api/public/sifen-status`), basta definir `window.CODEART_SIFEN_STATUS_URL = "https://..."` antes de `sifen-status.js` no site.

## Variáveis de ambiente opcionais

| Variável | Padrão | Descrição |
| --- | --- | --- |
| `PORT` | `3099` | Porta HTTP do monitor |
| `HOST` | `0.0.0.0` | Interface de escuta |
| `PROBE_INTERVAL_MS` | `60000` | Intervalo entre sondas (ms) |
| `PROBE_TIMEOUT_MS` | `8000` | Timeout por endpoint (ms) |
| `HISTORY_FILE` | `./sifen-status-history.json` | Arquivo de histórico de 90 dias |
| `CORS_ORIGIN` | `*` | Origem permitida no header CORS |
