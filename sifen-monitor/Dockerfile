FROM node:20-alpine

WORKDIR /app
COPY server.js ./

RUN mkdir -p /data

ENV PORT=3099
ENV HOST=0.0.0.0
ENV HISTORY_FILE=/data/sifen-status-history.json

EXPOSE 3099

CMD ["node", "server.js"]
