from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'

PRODUCTS = [
    dict(slug='pedido', name='Pedido', category='Restaurantes',
         headline='Cardápio digital e pedidos para restaurantes',
         summary='Receba pedidos na mesa, por delivery e para retirada.',
         columns=('Origem', 'Item', 'Preparo'),
         intro='Cardápio digital e gestão de pedidos para restaurantes que atendem no salão, por delivery e para retirada.',
         features=[('Cardápio digital', 'Organize categorias, produtos, sabores e promoções para o cliente montar o pedido.'),
                   ('Pedidos na mesa', 'O cliente escaneia o QR da mesa para abrir o cardápio. A equipe também pode lançar pedidos pelo painel de garçom.'),
                   ('Acompanhamento', 'A equipe acompanha os pedidos por etapa de preparo e organiza os entregadores pelo painel.')],
         steps=['O cliente abre o cardápio pelo QR da mesa.', 'O pedido entra no painel da equipe.', 'A equipe acompanha o preparo e a entrega.'],
         screen=('Painel de pedidos', ['Mesa 04', 'Pizza margherita', 'Em preparo'], ['Delivery', 'Pizza calabresa', 'Aguardando'], ['Retirada', 'Combo da casa', 'Pronto']),
         photo='Exemplo de um painel com pedidos de mesa, delivery e retirada.',
         video='Do cardápio digital ao acompanhamento do preparo.'),
    dict(slug='sifen-api', name='SIFEN API', category='Faturamento eletrônico',
         headline='Emissão de documentos eletrônicos no Paraguai',
         summary='Emita documentos eletrônicos e consulte o retorno do SIFEN.',
         columns=('Documento', 'Tipo', 'Retorno'),
         intro='API para gerar, assinar, enviar e consultar documentos eletrônicos no SIFEN do Paraguai, com painel para acompanhar as emissões.',
         features=[('Geração e assinatura', 'Gere o XML do documento eletrônico e aplique a assinatura digital antes do envio.'),
                   ('Envio e consulta', 'Envie o documento ao SIFEN e consulte o retorno pelo painel ou pela API REST.'),
                   ('PDF e operação multiempresa', 'Gere o KUDE em PDF com QR Code e gerencie emissões de empresas diferentes.')],
         steps=['O sistema de gestão envia os dados da venda.', 'A API gera, assina e transmite o XML.', 'A equipe consulta o retorno e baixa o KUDE.'],
         screen=('Documentos eletrônicos', ['DE 000127', 'Factura electrónica', 'Aprovado'], ['DE 000128', 'Factura electrónica', 'Em consulta'], ['DE 000129', 'Factura electrónica', 'Em preparo']),
         photo='Exemplo de uma lista de documentos e seus estados de processamento.',
         video='Da geração do documento à consulta do retorno e do PDF.'),
    dict(slug='urutau-erp', name='Urutau ERP', category='Gestão empresarial',
         headline='Compras, vendas, estoque e finanças no mesmo ERP',
         summary='Acompanhe compras, vendas e movimentações de estoque.',
         columns=('Movimento', 'Registro', 'Quantidade'),
         intro='Sistema de gestão que reúne áreas da operação e dá à equipe visibilidade sobre as movimentações do negócio.',
         features=[('Compras e vendas', 'Acompanhe os processos comerciais e os registros de entrada e saída de mercadorias.'),
                   ('Estoque', 'Consulte saldos e movimentações e acompanhe transferências de mercadoria.'),
                   ('Financeiro e agenda', 'Trabalhe com os módulos financeiros e organize compromissos e reservas pela agenda do ERP.')],
         steps=['A equipe registra a compra no ERP.', 'O estoque acompanha a entrada da mercadoria.', 'Vendas e financeiro consultam os registros.'],
         screen=('Movimentações de estoque', ['Entrada', 'Caixa de insumos', '+ 24 un.'], ['Transferência', 'Filial Centro', '− 8 un.'], ['Venda', 'Pedido 0028', '− 4 un.']),
         photo='Exemplo de uma visão de entradas, transferências e vendas.',
         video='Como uma compra aparece no estoque e nos demais módulos.'),
    dict(slug='vectorflow', name='VectorFlow', category='Atendimento e agenda',
         headline='Agendamento pelo WhatsApp com IA',
         summary='Ofereça horários pelo WhatsApp e registre reservas no ERP.',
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
<html lang="pt-BR" data-type="software" data-radius="soft" data-buttons="solid" data-motion="quiet">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description, quote=True)}">
  <meta name="theme-color" content="#eef0f3">
  <meta name="page-type" content="software">
  <meta name="site-kind" content="software">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title, quote=True)}">
  <meta property="og:description" content="{escape(description, quote=True)}">
  <title>{escape(title)}</title>
  <link rel="icon" href="{root}assets/favicon.png" type="image/png">
  <link rel="stylesheet" href="{root}assets/site.css?v=3">
</head>
<body>
  <a class="skip" href="#conteudo">Pular para o conteúdo</a>
  <header class="site-header">
    <div class="frame header-inner">
      <a class="wordmark" href="{root}index.html" aria-label="Codeart, início"><span class="brand-symbol" aria-hidden="true"><i></i><i></i></span>codeart<span class="brand-period">.</span></a>
      <nav aria-label="Menu principal"><a href="{root}index.html#solucoes">Soluções</a><a href="{root}index.html#sobre">Sobre a Codeart</a></nav>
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


def solution_card(product):
    title, row, *_ = product['screen']
    return f'''<li><a class="solution-row" href="{product['slug']}/index.html">
      <span class="solution-category">{product['category']}</span>
      <h3>{product['name']}</h3>
      <p>{product['summary']}</p>
      <div class="catalog-example"><span>{title}</span><div><span>{row[1]}</span><strong>{row[2]}</strong></div></div>
    </a></li>'''


def booking_preview(interactive=False):
    controls = '''<fieldset class="booking-times" hidden><legend>Escolha um horário para simular</legend>
      <button type="button" data-time="14:00" aria-pressed="true">14h</button>
      <button type="button" data-time="16:00" aria-pressed="false">16h</button>
    </fieldset>''' if interactive else ''
    script = '<script src="assets/booking.js" defer></script>' if interactive else ''
    return f'''<div class="booking app-frame{" booking-interactive" if interactive else ""}" data-visual role="group" aria-label="Exemplo de integração entre VectorFlow e Urutau ERP">
      <div class="booking-caption"><span>VectorFlow + Urutau ERP</span><span>Demonstração ilustrativa</span></div>
      <div class="booking-body">
        <div class="conversation" role="group" aria-labelledby="conversation-title">
          <p class="preview-title" id="conversation-title">Conversa no WhatsApp</p>
          <div class="message"><div><b>Marina</b><time datetime="09:20">09:20</time></div><p>Tem horário amanhã à tarde?</p></div>
          <div class="message reply"><div><b>VectorFlow</b><time datetime="09:20">09:20</time></div><p>Tenho 14h ou 16h. Qual funciona para você?</p></div>
          <div class="message reply"><div><b>VectorFlow</b><time datetime="09:21">09:21</time></div><p data-reply role="status">Confirmado para amanhã às 14h.</p></div>
        </div>
        <div class="schedule" role="group" aria-labelledby="schedule-title">
          <p class="preview-title" id="schedule-title">Agenda Urutau</p>
          <p class="schedule-day">Amanhã</p>
          <div class="appointment is-booked" data-slot="14:00"><time datetime="14:00">14:00</time><span>Marina · Confirmada</span></div>
          <div class="appointment" data-slot="16:00"><time datetime="16:00">16:00</time><span>Disponível</span></div>
          {controls}</div>
      </div>
    </div>{script}'''


def product_preview(product):
    if product['slug'] == 'vectorflow':
        return booking_preview()
    title, *rows = product['screen']
    headers = ''.join(f'<th scope="col">{label}</th>' for label in product['columns'])
    entries = ''.join(
        f'<tr><th scope="row">{kind}</th><td>{label}</td><td>{value}</td></tr>'
        for kind, label, value in rows
    )
    return f'''<div class="product-preview app-frame" data-visual>
      <div class="booking-caption"><span>{product['name']}</span><span>Demonstração ilustrativa</span></div>
      <table>
        <caption>{title}</caption>
        <thead><tr>{headers}</tr></thead>
        <tbody>{entries}</tbody>
      </table>
    </div>'''


def home():
    body = f'''<main id="conteudo">
  <section class="hero hero--centred" data-enter aria-labelledby="home-title">
    <div class="frame hero-inner">
      <div class="hero-copy">
        <h1 id="home-title">Software para vendas, gestão e atendimento</h1>
        <p class="lede">Receba pedidos, acompanhe o estoque, fature no Paraguai e agende pelo WhatsApp.</p>
        <div class="hero-actions"><a class="button" href="#solucoes">Conhecer as soluções</a><a class="text-link" href="vectorflow/index.html#demonstracao">Ver o agendamento</a></div>
      </div>
      {booking_preview(interactive=True)}
    </div>
  </section>
  <section class="solutions" id="solucoes" aria-labelledby="solucoes-titulo">
    <div class="frame"><div class="section-heading"><h2 id="solucoes-titulo">Soluções Codeart</h2></div>
    <ul class="solution-list">{''.join(map(solution_card, PRODUCTS))}</ul></div>
  </section>
  <section class="about" id="sobre" aria-labelledby="sobre-titulo">
    <div class="frame about-inner"><h2 id="sobre-titulo">Sobre a Codeart</h2><div><p>Desenvolvemos software para o atendimento e a gestão de empresas. Trabalhamos com sistemas para restaurantes, gestão empresarial e faturamento eletrônico no Paraguai.</p><p>Também integramos produtos entre si. O VectorFlow, por exemplo, consulta a agenda do Urutau ERP e registra reservas durante a conversa no WhatsApp.</p><a class="text-link" href="urutau-erp/index.html">Conhecer o Urutau ERP</a></div></div>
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
    body = f'''<main id="conteudo" class="product">
  <section class="product-hero" data-enter>
    <div class="frame">
      <a class="back-link" href="../index.html#solucoes">Todas as soluções</a>
      <div class="product-hero-inner">
        <div><p class="product-name">{p['name']}</p><h1>{p['headline']}</h1><p class="lede">{p['intro']}</p><div class="hero-actions"><a class="button" href="#demonstracao">Ver demonstração</a></div></div>
        {product_preview(p)}
      </div>
    </div>
  </section>
  <section class="frame features" aria-labelledby="recursos-titulo"><h2 id="recursos-titulo">O que faz</h2><div class="feature-grid">{features}</div></section>
  <section class="demo" id="demonstracao" aria-labelledby="demo-titulo">
    <div class="frame"><div class="section-heading"><h2 id="demo-titulo">Como funciona</h2><p>{p['video']}</p></div>
      <!-- Substituir imagem, capa e vídeo ilustrativos pelas mídias do produto. -->
      <div class="demo-grid"><div><h3><a class="text-link" href="{media}.webp">Imagem do exemplo</a></h3><a class="gallery-image" href="{media}.webp"><img src="{media}.webp" alt="{p['photo']}" width="960" height="540" loading="lazy"></a></div>
      <div><h3>Vídeo ilustrativo sem áudio</h3><video controls playsinline preload="none" poster="{media}-video.webp" aria-label="{p['video']}"><source src="{media}.mp4" type="video/mp4">Seu navegador pode <a href="{media}.mp4">baixar o vídeo</a>.</video></div></div>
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
