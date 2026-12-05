# Site Codeart

O site está em `dist/`, pronto para abrir localmente ou servir como site estático. Abra `dist/index.html` para navegar.

A revisão visual do site usou a skill [Unslop](https://github.com/heydamir/unslop), criada por Damir Sokolovsky e licenciada sob CC BY 4.0.

A revisão seguinte usou [Taste Skill](https://github.com/Leonxlnx/taste-skill) para a paleta, a tipografia, as demonstrações em HTML e a revisão em navegador. A simulação da página inicial usa dados fictícios e funciona no navegador, sem chamar as APIs dos produtos.

## Projetos analisados

| Repositório | Página | Base usada para descrever o produto |
| --- | --- | --- |
| `pedido` | Pedido | Telas de cardápio, checkout, gestão de pedidos, garçom e QR de mesa |
| `sifen-api` | SIFEN API | README e documentação da API de documentos eletrônicos |
| `prj_codeart` | Urutau ERP | Templates com o nome do ERP e módulos de compras, vendas, estoque, finanças e agenda |
| `vector-flow-IA` | VectorFlow | README e documentação de integração com a agenda do Urutau |

## Trocar as mídias

Cada solução tem uma imagem, uma capa do vídeo e um vídeo em `dist/assets/`, com os nomes base `pedido`, `sifen-api`, `urutau-erp` e `vectorflow`.

- Troque `<nome>.webp` pela imagem, `<nome>-video.webp` pela capa e `<nome>.mp4` pelo vídeo.
- Se as mídias reais tiverem outro formato, ajuste as referências e o tipo do vídeo em `build.py`.
- Atualize o texto alternativo, as legendas e as etapas da demonstração em `build.py` para descrever as novas mídias. Rode `python build.py` após alterações no texto ou nas páginas.

`make_demo_media.py` gera apenas as simulações de amostra, usando Pillow, FFmpeg e as fontes Segoe UI do Windows. Ele sobrescreve as mídias de exemplo, então execute-o somente para regenerar as amostras.
