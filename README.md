# Site Codeart

O site está em `dist/`, pronto para abrir localmente ou servir como site estático. Abra `dist/index.html` para navegar.

A revisão visual do site usou a skill [Unslop](https://github.com/heydamir/unslop), criada por Damir Sokolovsky e licenciada sob CC BY 4.0.

A revisão usou [Taste Skill](https://github.com/Leonxlnx/taste-skill) para orientar a composição, a paleta e a verificação em navegador. A página inicial mostra três fluxos interativos de exemplo. O seletor usa controles nativos do navegador e funciona com teclado e sem JavaScript. As simulações usam dados fictícios e rodam localmente.

## Projetos analisados

| Repositório | Página | Base usada para descrever o produto |
| --- | --- | --- |
| `pedido` | Pedido | Telas de cardápio, checkout, gestão de pedidos, garçom e QR de mesa |
| `sifen-api` | SIFEN API | README e documentação da API de documentos eletrônicos |
| `prj_codeart` | Urutau ERP | Templates com o nome do ERP e módulos de compras, vendas, estoque, finanças e agenda |
| `vector-flow-IA` | VectorFlow | README e documentação de integração com a agenda do Urutau |

## Trocar as mídias

Cada solução tem uma imagem, uma capa do vídeo e um vídeo em `dist/assets/`. O catálogo usa uma miniatura gerada a partir da imagem da solução. Envie uma captura horizontal em 16:9, com 1600 × 900 px ou mais, para preservar a nitidez nos dois lugares.

| Arquivo | Captura recomendada |
| --- | --- |
| `pedido.webp` | Painel de pedidos com exemplos de mesa, delivery e retirada, ou um pedido em preparo |
| `sifen-api.webp` | Lista de documentos eletrônicos com o retorno do ambiente de testes |
| `urutau-erp.webp` | Tela de movimentações de estoque ou painel de compras, vendas e finanças |
| `vectorflow.webp` | Conversa de agendamento pelo WhatsApp junto da reserva confirmada na agenda do Urutau |

Use uma conta de demonstração com dados fictícios para as capturas. Para substituir também os vídeos, grave um fluxo completo por produto e exporte em MP4.

- Troque `<nome>.webp` pela imagem, `<nome>-video.webp` pela capa e `<nome>.mp4` pelo vídeo.
- Após trocar uma imagem, rode `python build.py --thumbnails` com o Pillow instalado para atualizar as miniaturas do catálogo.
- Se as mídias reais tiverem outro formato, ajuste as referências e o tipo do vídeo em `build.py`.
- Atualize o texto alternativo, as legendas e as etapas da demonstração em `build.py` para descrever as novas mídias. Rode `python build.py` após alterações no texto ou nas páginas.

`make_demo_media.py` gera apenas as simulações de amostra, usando Pillow, FFmpeg e as fontes Segoe UI do Windows. Ele sobrescreve as mídias de exemplo, então execute-o somente para regenerar as amostras.


## Identidade Visual, Idioma (PT/ES) e Estado do SIFEN

- **Logo e Paleta:** O site usa a nova logo da CodeArt (`dist/assets/codeart-logo.png` e marca vetorial no header/footer) com verde-lima (`#82d41a` em fundo escuro e `#4d7c0f` em fundo claro).
- **Seletor PT / ES:** O cabeçalho possui o seletor `PT | ES` (`dist/assets/i18n.js`), traduzindo todo o site entre Português (`pt-BR`) e Espanhol do Paraguai (`es-PY`) com persistência em `localStorage`.
- **ArteFact SIFEN API:** A página `dist/sifen-api/index.html` aponta para `https://de.codeart.com.py/api-docs/` e inclui um explorador interativo dos endpoints reais (`Facturas`, `Lotes`, `KuDE`, `Consultas RUC`, `Eventos`).
- **Estado do SIFEN (`dist/estado-sifen/index.html`):**
  - O frontend (`dist/assets/sifen-status.js`) consulta `https://status.codeart.com.py/api/public/sifen-status` (ou `window.CODEART_SIFEN_STATUS_URL`).
  - **Opção recomendada (standalone, sem mexer no ArteFact):** Use [sifen-monitor/server.js](sifen-monitor/server.js) com o guia em [sifen-monitor/README.md](sifen-monitor/README.md). Zero dependências, sonda os 6 web services de `sifen.set.gov.py` a cada 60s e salva histórico de 90 dias.
  - **Opção integrada ao ArteFact:** Use [docs/sifen-status-endpoint.js](docs/sifen-status-endpoint.js) caso queira também registrar telemetria dos envios reais via `recordSifenTransmission()`.
