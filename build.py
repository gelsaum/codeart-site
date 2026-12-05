from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'

PRODUCTS = [
    dict(slug='pedido', name='Pedido', category='Restaurantes', accent='coral', icon='▤',
         headline='Do cardápio à cozinha, no mesmo fluxo.',
         intro='Cardápio digital e gestão de pedidos para restaurantes que atendem no salão, por delivery e para retirada.',
         features=[('Cardápio digital', 'Organize categorias, produtos, sabores e promoções para o cliente montar o pedido.'),
                   ('Pedidos na mesa', 'O cliente escaneia o QR da mesa para abrir o cardápio. A equipe também pode lançar pedidos pelo painel de garçom.'),
                   ('Acompanhamento', 'A equipe acompanha os pedidos por etapa de preparo e organiza os entregadores pelo painel.')],
         steps=['O cliente abre o cardápio pelo QR da mesa.', 'O pedido entra no painel da equipe.', 'A equipe acompanha o preparo e a entrega.'],
         screen=('Painel de pedidos', ['Mesa 04', 'Pizza margherita', 'Em preparo'], ['Delivery', 'Pizza calabresa', 'Aguardando'], ['Retirada', 'Combo da casa', 'Pronto']),
         photo='Exemplo de um painel com pedidos de mesa, delivery e retirada.',
         video='Do cardápio digital ao acompanhamento do preparo.'),
    dict(slug='sifen-api', name='SIFEN API', category='Faturamento eletrônico', accent='lilac', icon='◇',
         headline='Faturamento eletrônico integrado ao seu sistema.',
         intro='API para gerar, assinar, enviar e consultar documentos eletrônicos no SIFEN do Paraguai, com painel para acompanhar as emissões.',
         features=[('Geração e assinatura', 'Gere o XML do documento eletrônico e aplique a assinatura digital antes do envio.'),
                   ('Envio e consulta', 'Envie o documento ao SIFEN e consulte o retorno pelo painel ou pela API REST.'),
                   ('PDF e operação multiempresa', 'Gere o KUDE em PDF com QR Code e gerencie emissões de empresas diferentes.')],
         steps=['O sistema de gestão envia os dados da venda.', 'A API gera, assina e transmite o XML.', 'A equipe consulta o retorno e baixa o KUDE.'],
         screen=('Documentos eletrônicos', ['DE 000127', 'Factura electrónica', 'Aprovado'], ['DE 000128', 'Factura electrónica', 'Em consulta'], ['DE 000129', 'Factura electrónica', 'Em preparo']),
         photo='Exemplo de uma lista de documentos e seus estados de processamento.',
         video='Da geração do documento à consulta do retorno e do PDF.'),
    dict(slug='urutau-erp', name='Urutau ERP', category='Gestão empresarial', accent='mint', icon='▥',
         headline='Veja compras, vendas, estoque e finanças no mesmo ERP.',
         intro='Sistema de gestão que reúne áreas da operação e dá à equipe visibilidade sobre as movimentações do negócio.',
         features=[('Compras e vendas', 'Acompanhe os processos comerciais e os registros de entrada e saída de mercadorias.'),
                   ('Estoque', 'Consulte saldos e movimentações e acompanhe transferências de mercadoria.'),
                   ('Financeiro e agenda', 'Trabalhe com os módulos financeiros e organize compromissos e reservas pela agenda do ERP.')],
         steps=['A equipe registra a compra no ERP.', 'O estoque acompanha a entrada da mercadoria.', 'Vendas e financeiro consultam os registros.'],
         screen=('Movimentações de estoque', ['Entrada', 'Caixa de insumos', '+ 24 un.'], ['Transferência', 'Filial Centro', '− 8 un.'], ['Venda', 'Pedido 0028', '− 4 un.']),
         photo='Exemplo de uma visão de entradas, transferências e vendas.',
         video='Como uma compra aparece no estoque e nos demais módulos.'),
    dict(slug='vectorflow', name='VectorFlow', category='IA e atendimento', accent='sun', icon='≋',
         headline='Agende pelo WhatsApp com apoio de IA.',
         intro='Assistente em português e espanhol que entende mensagens e consulta a agenda do Urutau ERP para organizar reservas.',
         features=[('Texto, áudio e imagem', 'O assistente interpreta diferentes formatos de mensagem. Os recursos disponíveis dependem do modelo de IA configurado.'),
                   ('Agenda integrada', 'Consulte horários disponíveis e registre, reagende ou cancele reservas no Urutau.'),
                   ('Lembretes', 'O bot registra sessões e lembretes para dar continuidade ao atendimento.')],
         steps=['O cliente pede um horário pelo WhatsApp.', 'O assistente consulta a agenda do Urutau.', 'O cliente escolhe o horário e recebe a confirmação.'],
         screen=('Conversa de agendamento', ['Cliente', 'Tem horário amanhã?', '09:20'], ['Assistente', 'Tenho 14h ou 16h.', '09:20'], ['Cliente', 'Pode ser às 14h.', '09:21']),
         photo='Exemplo de uma conversa para consultar horários disponíveis.',
         video='Da primeira mensagem à confirmação de uma reserva.')
]


def layout(title, description, depth, content, active=None):
    root = '../' if depth else './'
    links = ''.join(
        f'<a href="{root}{item["slug"]}/index.html"'
        f'{" aria-current=\"page\"" if active == item["slug"] else ""}>{item["name"]}</a>'
        for item in PRODUCTS
    )
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description, quote=True)}">
  <meta name="theme-color" content="#151121">
  <title>{escape(title)}</title>
  <link rel="stylesheet" href="{root}assets/site.css">
</head>
<body>
  <a class="skip" href="#conteudo">Pular para o conteúdo</a>
  <header class="site-header">
    <div class="frame header-inner">
      <a class="wordmark" href="{root}index.html" aria-label="Codeart, início"><span class="brand-symbol" aria-hidden="true"><i></i><i></i></span>codeart<span class="brand-period">.</span></a>
      <nav aria-label="Menu principal"><a href="{root}index.html#sobre">Sobre</a><a class="nav-button" href="{root}index.html#solucoes">Soluções</a></nav>
    </div>
  </header>
  {content}
  <footer class="site-footer">
    <div class="frame footer-inner">
      <a class="wordmark" href="{root}index.html" aria-label="Codeart, início"><span class="brand-symbol" aria-hidden="true"><i></i><i></i></span>codeart<span class="brand-period">.</span></a>
      <nav aria-label="Páginas das soluções">{links}</nav>
    </div>
  </footer>
</body>
</html>'''


def card(product):
    return f'''<a class="solution-card {product['accent']}" href="{product['slug']}/index.html">
      <div class="card-top"><span class="icon" aria-hidden="true">{product['icon']}</span><span class="category">{product['category']}</span></div>
      <div><h3>{product['name']}</h3><p>{product['intro']}</p></div>
      <span class="card-link">Conhecer solução</span>
    </a>'''


def home():
    body = f'''<main id="conteudo">
  <section class="hero">
    <div class="frame hero-inner">
      <div class="hero-copy">
        <p class="eyebrow"><span></span> Software para empresas</p>
        <h1>Tecnologia para a sua <em>operação.</em></h1>
        <p class="lede">Da chegada de um pedido ao faturamento, da gestão do estoque ao agendamento pelo WhatsApp. Conheça as soluções da Codeart.</p>
        <a class="button" href="#solucoes">Explorar soluções</a>
      </div>
      <div class="hero-art" aria-hidden="true"><img src="assets/hero.webp" alt="" width="1440" height="960" fetchpriority="high"></div>
    </div>
  </section>
  <section class="frame solutions" id="solucoes" aria-labelledby="solucoes-titulo">
    <div class="section-heading"><div><p class="eyebrow"><span></span> Nosso portfólio</p><h2 id="solucoes-titulo">Soluções Codeart</h2></div><p>Veja como cada produto se encaixa na rotina da sua empresa.</p></div>
    <div class="solution-grid">{''.join(map(card, PRODUCTS))}</div>
  </section>
  <section class="about" id="sobre" aria-labelledby="sobre-titulo">
    <div class="frame about-inner"><div><p class="eyebrow"><span></span> Sobre a Codeart</p><h2 id="sobre-titulo">Do atendimento à gestão.</h2></div><div><p>Criamos software para as tarefas que movem um negócio todos os dias. O portfólio cobre o atendimento ao cliente, o registro das operações e a integração entre sistemas.</p><p>Na prática, o VectorFlow consulta a agenda do Urutau ERP para oferecer horários e registrar reservas durante uma conversa no WhatsApp.</p><a class="text-link" href="vectorflow/index.html">Ver como funciona o agendamento</a></div></div>
  </section>
</main>'''
    return layout('Codeart | Software para empresas', 'Conheça Pedido, SIFEN API, Urutau ERP e VectorFlow, as soluções da Codeart.', 0, body)


def detail(p):
    slug = p['slug']
    media = f'../assets/{slug}'
    features = ''.join(f'<article><h3>{title}</h3><p>{description}</p></article>' for title, description in p['features'])
    steps = ''.join(f'<li>{step}</li>' for step in p['steps'])
    related = ' <span aria-hidden="true">·</span> '.join(
        f'<a href="../{item["slug"]}/index.html">{item["name"]}</a>' for item in PRODUCTS if item['slug'] != slug
    )
    body = f'''<main id="conteudo" class="product {p['accent']}">
  <section class="product-hero">
    <div class="frame">
      <a class="back-link" href="../index.html#solucoes">Todas as soluções</a>
      <div class="product-hero-inner">
        <div><p class="eyebrow"><span></span> {p['category']}</p><h1>{p['name']}</h1><p class="product-headline">{p['headline']}</p><p class="lede">{p['intro']}</p><a class="button" href="#demonstracao">Ver demonstração</a></div>
        <figure class="product-visual"><img src="{media}.webp" alt="{p['photo']}" width="960" height="540"><figcaption>Exemplo ilustrativo</figcaption></figure>
      </div>
    </div>
  </section>
  <section class="frame features" aria-labelledby="recursos-titulo"><h2 id="recursos-titulo">O que faz</h2><div class="feature-grid">{features}</div></section>
  <section class="demo" id="demonstracao" aria-labelledby="demo-titulo">
    <div class="frame"><div class="section-heading"><div><p class="eyebrow"><span></span> Demonstração ilustrativa</p><h2 id="demo-titulo">Veja o fluxo na prática</h2></div><p>{p['video']}</p></div>
      <div class="demo-grid"><figure><a class="gallery-image" href="{media}.webp"><img src="{media}.webp" alt="{p['photo']}" width="960" height="540" loading="lazy"></a><figcaption><a class="text-link" href="{media}.webp">Ampliar imagem do exemplo</a></figcaption></figure>
      <figure><video controls playsinline preload="none" poster="{media}-video.webp" aria-label="{p['video']}"><source src="{media}.mp4" type="video/mp4">Seu navegador pode <a href="{media}.mp4">baixar o vídeo</a>.</video><figcaption>Vídeo ilustrativo sem áudio</figcaption></figure></div>
      <ol class="steps" aria-label="Etapas mostradas no vídeo">{steps}</ol>
    </div>
  </section>
  <section class="frame related" aria-label="Outras soluções"><h2>Explore outras soluções</h2><nav aria-label="Outras soluções da Codeart">{related}</nav></section>
</main>'''
    return layout(f'{p["name"]} | Codeart', p['intro'], 1, body, slug)


if __name__ == '__main__':
    (DIST / 'index.html').write_text(home(), encoding='utf-8')
    for product in PRODUCTS:
        page = DIST / product['slug'] / 'index.html'
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(detail(product), encoding='utf-8')
