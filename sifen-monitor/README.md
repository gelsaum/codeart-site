# CodeArt SIFEN Monitor (Standalone)

Serviço independente em **Node.js 18+** (zero dependências externas, sem `npm install`) que sonda diretamente os **6 Web Services oficiais do SIFEN** (`sifen.set.gov.py`) a cada 60 segundos, sem depender do Semáforo da DNIT e sem alterar o projeto do ArteFact.

## 1. Subir na VPS com PM2

Copie a pasta `sifen-monitor/` para a sua VPS (ex.: `/opt/sifen-monitor`) e execute:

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

## 2. Expor no Nginx (subdomínio `status.codeart.com.py`)

```nginx
server {
    listen 80;
    server_name status.codeart.com.py;

    location / {
        proxy_pass http://127.0.0.1:3099;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Depois ative HTTPS com `certbot --nginx -d status.codeart.com.py`.

> Se preferir servir em outro domínio ou rota (ex.: `https://codeart.com.py/api/public/sifen-status`), basta definir `window.CODEART_SIFEN_STATUS_URL = "https://..."` antes do script `sifen-status.js` no site.

## Variáveis de ambiente opcionais

| Variável | Padrão | Descrição |
| --- | --- | --- |
| `PORT` | `3099` | Porta HTTP do monitor |
| `HOST` | `0.0.0.0` | Interface de escuta |
| `PROBE_INTERVAL_MS` | `60000` | Intervalo entre sondas (ms) |
| `PROBE_TIMEOUT_MS` | `8000` | Timeout por endpoint (ms) |
| `HISTORY_FILE` | `./sifen-status-history.json` | Arquivo de histórico de 90 dias |
| `CORS_ORIGIN` | `*` | Origem permitida no header CORS |
