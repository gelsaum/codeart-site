from argparse import ArgumentParser
from html import escape
import json
from pathlib import Path

from i18n_pt import PT_TEXT, PT_TITLES

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'

CATALOG = [
    dict(
        slug='pedido',
        key='pedido',
        tab='Pedido · Carta',
        badge='Restaurantes y Delivery',
        domain='demo-food.codeart.com.py',
        demo_url='https://demo-food.codeart.com.py/',
        demo_label='Probar carta en vivo',
        headline='Tu carta online lista para vender en salón y delivery',
        summary='El cliente elige los platos con foto y precio directo desde el celular, personaliza adicionales y envía el pedido listo sin depender de un mozo.',
        benefits=[
            'Destacá promociones (2x1, combos y envío gratis)',
            'Organizá el menú por categorías con fotos, precios y descripciones',
            'Permití elegir adicionales pagos (como borde relleno)',
            'Calculá subtotal, delivery y total automático directo en el carrito',
        ],
        screens=[
            ('pedido.webp', 'Vitrina y promociones', 'Carta visual organizada por categorías',
             'El cliente navega entre Promociones, Pizzas, Hamburguesas, Picadas y Bebidas, viendo descuentos y combos apenas ingresa.'),
            ('pedido-2.webp', 'Adicionales y extras', 'Personalización del plato con cálculo automático',
             'Al tocar un ítem, el cliente elige opcionales como borde de queso o guarniciones, y el valor final se actualiza al instante.'),
            ('pedido-3.webp', 'Carrito y pedido', 'Resumen transparente antes de confirmar',
             'Muestra los ítems elegidos, ajuste de cantidad, costo de delivery y botón directo para finalizar el pedido.'),
        ],
    ),
    dict(
        slug='urutau-erp',
        key='urutau',
        tab='Urutau ERP · Gestión',
        badge='Gestión Empresarial',
        domain='demo.codeart.com.py',
        demo_url='https://demo.codeart.com.py/',
        demo_label='Abrir ERP en vivo',
        headline='Ventas, stock, finanzas y agenda en un solo panel',
        summary='Tu equipo sigue el movimiento del día, controla productos por depósito, registra ventas con impuestos y organiza turnos sin planillas sueltas.',
        benefits=[
            'Tablero inicial con ventas del día, pendientes, stock crítico y cobranzas',
            'Pantalla de ventas con cálculo automático de descuentos e IVA (5% y 10%)',
            'Control de stock por depósito, compras, cuentas a pagar/cobrar y RR.HH.',
            'Agenda integrada para agendar horarios por cliente, profesional y servicio',
        ],
        screens=[
            ('urutau-erp.webp', 'Panel de control', 'Resumen diario de la empresa en una pantalla',
             'Muestra ventas de hoy, documentos pendientes, alertas de stock bajo, cobranzas y accesos rápidos para el equipo.'),
            ('urutau-erp-2.webp', 'Pantalla de ventas', 'Registro rápido de ventas con impuestos y stock',
             'Permite cargar ventas al contado o a crédito, elegir depósito, aplicar descuentos y revisar el stock al instante.'),
            ('urutau-erp-3.webp', 'Agenda de turnos', 'Horarios agendados por cliente y profesional',
             'Organiza los turnos por día, semana o período, mostrando servicio reservado, responsable y estado.'),
        ],
    ),
    dict(
        slug='sifen-api',
        key='sifen',
        tab='ArteFact · SIFEN',
        badge='Facturación Electrónica · PY',
        domain='de.codeart.com.py/api-docs',
        demo_url='https://de.codeart.com.py/api-docs/',
        demo_label='Ver documentación de la API',
        headline='Emití facturas electrónicas válidas en Paraguay sin dolores de cabeza',
        summary='Gestioná empresas, registrá clientes, emití documentos electrónicos por API REST o panel y seguí en tiempo real el retorno de SIFEN.',
        benefits=[
            'Seguí en tiempo real todas las facturas aprobadas, pendientes o rechazadas',
            'Emití facturas vía API REST (X-API-Token / JWT) con XML firmado y KuDE PDF',
            'Configurá RUC, timbrado y múltiples establecimientos en el mismo panel',
            'Consultá RUC en SIFEN, enviá lotes y gestioná cancelaciones o inutilizaciones',
        ],
        screens=[
            ('sifen-api.webp', 'Panel de facturas', 'Seguimiento de documentos aprobados en SIFEN',
             'Mirá las últimas facturas emitidas con número oficial, cliente, fecha y sello verde de aprobación.'),
            ('sifen-api-2.webp', 'Nueva factura', 'Emisión guiada de documento electrónico',
             'Elegí empresa, cliente, tipo de documento, numeración automática y agregá ítems con cálculo de subtotal e IVA.'),
            ('sifen-api-3.webp', 'Empresas y timbrado', 'Registro fiscal y sucursales en un solo lugar',
             'Configurá RUC, razón social, número y fecha de timbrado, actividad económica y establecimientos autorizados.'),
        ],
    ),
]

CATALOG_BY_SLUG = {item['slug']: item for item in CATALOG}

PRODUCTS = [
    dict(slug='pedido', key='pedido', name='Pedido', category='Restaurantes',
         demo_url='https://demo-food.codeart.com.py/',
         demo_label='Probar carta en vivo',
         headline='Carta digital y pedidos para restaurantes',
         summary='Recibí pedidos en la mesa, por delivery y para retirar.',
         columns=('Origen', 'Ítem', 'Preparación'),
         intro='Carta digital y gestión de pedidos para restaurantes que atienden en salón, por delivery y para retirar.',
         features=[('Carta digital y promociones', 'Organizá categorías, fotos, combos 2x1 y descuentos para que el cliente arme el pedido desde el celular.'),
                   ('Adicionales y pedidos en la mesa', 'El cliente elige bordes o extras con cálculo automático desde el QR de la mesa o delivery.'),
                   ('Carrito y seguimiento', 'Resumen claro con subtotal, envío gratis o tarifa y seguimiento del pedido hasta la entrega.')],
         steps=['El cliente abre la carta desde el QR de la mesa o enlace.', 'Elige el plato, adicionales extras y confirma en el carrito.', 'El equipo sigue la preparación y entrega desde el panel.'],
         screen=('Panel de pedidos', ['Mesa 04', 'Pizza Pepperoni', 'En preparación'], ['Delivery', 'Combo Familiar', 'Esperando'], ['Retiro', 'Mega Picada', 'Listo']),
         photo='Pantalla inicial de la carta digital Pedido mostrando promociones y categorías.',
         video='De la carta digital al seguimiento de la preparación.'),
    dict(slug='sifen-api', key='sifen', name='ArteFact · SIFEN API', category='Facturación electrónica',
         demo_url='https://de.codeart.com.py/api-docs/',
         demo_label='Ver documentación de la API',
         headline='Emisión de documentos electrónicos en Paraguay',
         summary='Emití documentos electrónicos con ArteFact API y consultá el retorno de SIFEN.',
         columns=('Documento', 'Tipo', 'Respuesta'),
         intro='API REST (OpenAPI 3.0) y panel ArteFact para generar, firmar, enviar y consultar documentos electrónicos en SIFEN de Paraguay.',
         features=[('Generación y firma digital', 'Cargá el certificado digital (.p12/.pfx), generá el XML del documento y firmalo antes de transmitir.'),
                   ('Emisión y respuesta en tiempo real', 'Emití facturas desde el panel ArteFact o API REST (X-API-Token / JWT) y seguí la aprobación al instante.'),
                   ('Multiempresa y timbrado', 'Gestioná distintas empresas, RUCs, timbrados, establecimientos y descargá el KuDE en PDF con QR.')],
         steps=['La empresa configura RUC, timbrado y certificado en el panel.', 'El sistema envía los datos de la venta vía API REST o crea la factura en ArteFact.', 'La API firma, transmite a SIFEN y confirma la aprobación con KuDE.'],
         screen=('Documentos electrónicos', ['001-011-0001122', 'Factura electrónica', 'Aprobado'], ['001-011-0001121', 'Factura electrónica', 'Aprobado'], ['001-012-0001925', 'Factura electrónica', 'Aprobado']),
         photo='Panel ArteFact mostrando facturas electrónicas aprobadas en tiempo real en SIFEN.',
         video='De la generación del documento a la consulta de respuesta y PDF.'),
    dict(slug='urutau-erp', key='urutau', name='Urutau ERP', category='Gestión empresarial',
         demo_url='https://demo.codeart.com.py/',
         demo_label='Abrir ERP en vivo',
         headline='Compras, ventas, stock, finanzas y agenda en el mismo ERP',
         summary='Seguí ventas del día, stock por depósito, cobranzas y agenda.',
         columns=('Movimiento', 'Registro', 'Cantidad'),
         intro='Sistema de gestión completo que reúne ventas, stock, finanzas, RR.HH. y agenda de turnos en un solo lugar.',
         features=[('Tablero y ventas completas', 'Seguí ventas del día, cobranzas y registrá ventas con cálculo automático de descuentos e IVA.'),
                   ('Stock por depósito', 'Consultá saldos, ajustes, mermas, ingresos y listados exportables en PDF o CSV.'),
                   ('Finanzas y agenda de turnos', 'Controlá cuentas a pagar y cobrar, tesorería y organizá horarios en la agenda del ERP.')],
         steps=['El equipo revisa alertas y accesos rápidos en el Panel de Control.', 'Registra ventas o movimientos de stock por depósito.', 'Finanzas y agenda mantienen toda la operación sincronizada.'],
         screen=('Movimientos de stock', ['Ingreso', 'Caja de insumos', '+ 24 un.'], ['Transferencia', 'Sucursal 1', '− 8 un.'], ['Venta', 'Pedido 0028', '− 4 un.']),
         photo='Panel de Control de Urutau ERP con resumen diario, accesos rápidos y documentos recientes.',
         video='Cómo una compra impacta en el stock y los demás módulos.'),
    dict(slug='vectorflow', key='vectorflow', name='VectorFlow', category='Atención y agenda',
         headline='Agendamiento por WhatsApp con IA',
         summary='Ofrecé horarios por WhatsApp y registrá reservas en el ERP.',
         intro='Asistente en español y portugués que entiende mensajes y consulta la agenda de Urutau ERP para organizar reservas.',
         features=[('Texto, audio e imagen', 'El asistente interpreta distintos formatos de mensaje. Los recursos disponibles dependen del modelo de IA configurado.'),
                   ('Agenda integrada', 'Consultá horarios disponibles y registrá, reprogramá o cancelá reservas en Urutau.'),
                   ('Recordatorios', 'El bot registra sesiones y recordatorios para dar continuidad a la atención.')],
         steps=['El cliente solicita un horario por WhatsApp.', 'El asistente consulta la agenda de Urutau.', 'El cliente elige el horario y recibe la confirmación.'],
         screen=('Conversación de agendamiento', ['Cliente', '¿Tenés horario mañana?', '09:20'], ['Asistente', 'Tengo 14h o 16h.', '09:20'], ['Cliente', 'Puede ser a las 14h.', '09:21']),
         photo='Ejemplo de conversación para consultar horarios disponibles.',
         video='Del primer mensaje a la confirmación de una reserva.'),
]

WORKFLOWS = [
    ('agenda', 'Agenda', 'vectorflow', 'Reserva confirmada a las 14h', (
        ('WhatsApp', 'Cliente pide un horario', 'Mensaje'),
        ('VectorFlow', 'Consulta los turnos disponibles', 'Consulta'),
        ('Urutau ERP', 'Registra la reserva en la agenda', 'Registro'),
    )),
    ('pedidos', 'Pedidos', 'pedido', 'Nuevo pedido en el panel del equipo', (
        ('QR de mesa', 'Cliente abre la carta', 'Entrada'),
        ('Pedido', 'Recibe los ítems y adicionales', 'Pedido 042'),
        ('Panel del equipo', 'Sigue la preparación', 'Estado'),
    )),
    ('fiscal', 'Fiscal', 'sifen-api', 'Respuesta fiscal disponible para consulta', (
        ('Sistema de gestión', 'Envía los datos de la venta', 'Entrada'),
        ('SIFEN API', 'Genera y firma el XML', 'Firma'),
        ('SIFEN', 'Recibe el documento en Paraguay', 'Envío'),
    )),
]

PIPELINE_STAGES = [
    ('01', 'WhatsApp · Cliente', 'Mensaje del cliente en tiempo real',
     'El cliente envía texto, audio o imagen por WhatsApp consultando por horarios disponibles o atención.',
     'Texto, audio e imagen'),
    ('02', 'VectorFlow IA', 'Atención automática sin fila',
     'El asistente interpreta el mensaje en español o portugués y consulta la agenda en segundos.',
     'Español y portugués'),
    ('03', 'Urutau ERP', 'Agenda, ventas y stock en el mismo panel',
     'La reserva entra directo en la agenda del ERP, mientras ventas, stock y finanzas siguen sincronizados.',
     'Agenda + Ventas + Stock'),
    ('04', 'SIFEN API · ArteFact', 'XML firmado y factura aprobada',
     'Los datos de la venta se convierten en documento electrónico firmado, transmitido a SIFEN con KuDE y QR.',
     'XML firmado + KuDE PDF'),
]


def icon(name):
    paths = {
        'message': '<path d="M20 11.5a7.5 7.5 0 0 1-7.5 7.5H5l1.4-3.1A7.5 7.5 0 1 1 20 11.5Z"/><path d="M9 10h6m-6 4h4"/>',
        'flow': '<rect x="3" y="3" width="6" height="6" rx="1"/><rect x="15" y="15" width="6" height="6" rx="1"/><path d="M6 9v6a3 3 0 0 0 3 3h6M9 6h9a2 2 0 0 1 2 2v3"/>',
        'record': '<rect x="4" y="5" width="16" height="16" rx="2"/><path d="M8 3v4m8-4v4M4 10h16m-11 5 2 2 4-4"/>',
        'check': '<path d="m5 12 4 4L19 6"/>',
        'arrow': '<path d="M4 12h15m-6-6 6 6-6 6"/>',
        'external': '<path d="M14 5h5v5M10 14 19 5M19 14v5H5V5h5"/>',
        'expand': '<path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7"/>',
        'close': '<path d="M18 6 6 18M6 6l12 12"/>',
    }
    return f'<svg class="icon-svg" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</svg>'


def brand_logo_svg():
    return '''<svg class="brand-logo" viewBox="0 0 120 96" aria-hidden="true">
      <path d="M40 16 L8 48 L40 80 L52 68 L32 48 L52 28 Z" fill="#ffffff"/>
      <path d="M68 8 L36 88 L50 88 L82 8 Z" fill="#82d41a"/>
      <path d="M84 16 L114 48 L84 80 L72 68 L92 48 L72 28 Z" fill="#ffffff"/>
      <polygon points="82,40 90,48 82,56 74,48" fill="#82d41a"/>
    </svg>'''


def hero_bg():
    return '''<div class="hero-bg" aria-hidden="true">
      <svg viewBox="0 0 1440 820" preserveAspectRatio="xMidYMid slice">
        <defs>
          <pattern id="hero-grid" width="48" height="48" patternUnits="userSpaceOnUse">
            <path d="M48 0H0V48" fill="none" stroke="#182234" stroke-width="1"/>
          </pattern>
          <radialGradient id="hero-glow" cx="72%" cy="38%" r="54%">
            <stop offset="0%" stop-color="#82d41a" stop-opacity="0.14"/>
            <stop offset="55%" stop-color="#4d7c0f" stop-opacity="0.08"/>
            <stop offset="100%" stop-color="#0a0d14" stop-opacity="0"/>
          </radialGradient>
        </defs>
        <rect width="1440" height="820" fill="url(#hero-grid)" opacity="0.65"/>
        <rect width="1440" height="820" fill="url(#hero-glow)"/>
      </svg>
    </div>'''


def solution_svg(slug):
    svgs = {
        'pedido': '''<svg class="bento-svg" viewBox="0 0 320 190" aria-hidden="true">
          <rect x="8" y="8" width="304" height="174" rx="10" fill="#101725" stroke="#223149"/>
          <rect x="20" y="22" width="54" height="54" rx="8" fill="#152033" stroke="#2d4363"/>
          <rect x="29" y="31" width="14" height="14" rx="2" fill="none" stroke="#82d41a" stroke-width="1.5"/>
          <rect x="51" y="31" width="14" height="14" rx="2" fill="none" stroke="#82d41a" stroke-width="1.5"/>
          <rect x="29" y="53" width="14" height="14" rx="2" fill="none" stroke="#82d41a" stroke-width="1.5"/>
          <rect x="52" y="54" width="12" height="12" rx="2" fill="#82d41a" opacity=".65"/>
          <rect class="scan-beam" x="23" y="30" width="48" height="3" rx="1.5" fill="#a7f34d"/>
          <text x="47" y="92" text-anchor="middle" fill="#8ea3bf" font-size="9.5" class="mono" data-i18n="svg.pedido.qr">QR MESA 04</text>
          <path d="M78 49 C100 49, 102 49, 118 49" fill="none" stroke="#2a3d58" stroke-width="2"/>
          <path class="sifen-wire" d="M78 49 C100 49, 102 49, 118 49" fill="none" stroke="#82d41a" stroke-width="2" stroke-dasharray="6 8"/>
          <g transform="translate(122, 22)">
            <rect width="176" height="40" rx="7" fill="#151f30" stroke="#3d5a34"/>
            <circle cx="16" cy="20" r="4" fill="#82d41a"/>
            <text x="28" y="18" fill="#e9edf3" font-size="11" font-weight="600">Pizza Pepperoni</text>
            <text x="28" y="32" fill="#8fa4c1" font-size="9.5" class="mono" data-i18n="svg.pedido.st0">En preparación</text>
            <rect x="118" y="25" width="46" height="5" rx="2.5" fill="#23334c"/>
            <rect class="bento-bar" x="118" y="25" width="34" height="5" rx="2.5" fill="#82d41a"/>
          </g>
          <g transform="translate(122, 72)">
            <rect width="176" height="40" rx="7" fill="#151f30" stroke="#283952"/>
            <circle cx="16" cy="20" r="4" fill="#fbbf24"/>
            <text x="28" y="18" fill="#e9edf3" font-size="11" font-weight="600">Combo Familiar</text>
            <text x="28" y="32" fill="#8fa4c1" font-size="9.5" class="mono" data-i18n="svg.pedido.st1">Esperando</text>
          </g>
          <g transform="translate(122, 122)">
            <rect width="176" height="40" rx="7" fill="#132229" stroke="#28584d"/>
            <circle cx="16" cy="20" r="4" fill="#34d399"/>
            <text x="28" y="18" fill="#e9edf3" font-size="11" font-weight="600">Mega Picada</text>
            <text x="28" y="32" fill="#34d399" font-size="9.5" class="mono" data-i18n="svg.pedido.st2">Listo p/ envío</text>
          </g>
        </svg>''',
        'sifen-api': '''<svg class="bento-svg" viewBox="0 0 320 190" aria-hidden="true">
          <rect x="8" y="8" width="304" height="174" rx="10" fill="#101725" stroke="#223149"/>
          <g transform="translate(22, 34)">
            <rect width="84" height="62" rx="8" fill="#152033" stroke="#2d4363"/>
            <text x="12" y="22" fill="#82d41a" font-size="10" class="mono">&lt;DE /&gt;</text>
            <rect x="12" y="32" width="58" height="5" rx="2.5" fill="#2c3e58"/>
            <rect x="12" y="43" width="42" height="5" rx="2.5" fill="#25344b"/>
          </g>
          <path d="M106 65 H206" fill="none" stroke="#273852" stroke-width="2"/>
          <path class="sifen-wire" d="M106 65 H206" fill="none" stroke="#82d41a" stroke-width="2.2" stroke-dasharray="6 8"/>
          <g transform="translate(136, 45)">
            <rect width="40" height="40" rx="10" fill="#16261d" stroke="#457a3c"/>
            <path d="M20 11 L28 14.5 V20.5 C28 25 24.5 28.5 20 30 C15.5 28.5 12 25 12 20.5 V14.5 Z" fill="none" stroke="#82d41a" stroke-width="1.6"/>
            <path d="M16.5 20.5 L19 23 L24 17.5" fill="none" stroke="#34d399" stroke-width="1.6" stroke-linecap="round"/>
          </g>
          <g transform="translate(210, 34)">
            <rect width="88" height="62" rx="8" fill="#132229" stroke="#2d6a5b"/>
            <text x="12" y="22" fill="#34d399" font-size="10" class="mono" data-i18n="svg.sifen.approved">APROBADO</text>
            <text x="12" y="38" fill="#e9edf3" font-size="11" font-weight="600">ArteFact</text>
            <text x="12" y="52" fill="#8fa4c1" font-size="9" class="mono">KuDE + QR</text>
          </g>
          <rect x="22" y="118" width="276" height="44" rx="8" fill="#0c121d" stroke="#1f2d43"/>
          <text x="34" y="137" fill="#8ea3bf" font-size="9.5" class="mono" data-i18n="svg.sifen.doc">Factura 001-011-0001122</text>
          <text x="34" y="152" fill="#34d399" font-size="9.5" class="mono" data-i18n="svg.sifen.state">Estado: Aprobado por SIFEN</text>
        </svg>''',
        'urutau-erp': '''<svg class="bento-svg" viewBox="0 0 320 190" aria-hidden="true">
          <rect x="8" y="8" width="304" height="174" rx="10" fill="#101725" stroke="#223149"/>
          <text x="24" y="32" fill="#8ea3bf" font-size="10" class="mono" data-i18n="svg.urutau.head">SUCURSAL 1 · RESUMEN</text>
          <rect x="218" y="18" width="78" height="22" rx="6" fill="#132629" stroke="#285c51"/>
          <text x="257" y="33" text-anchor="middle" fill="#34d399" font-size="10" class="mono">Agenda ✓</text>
          <rect class="bento-bar" x="28" y="92" width="26" height="54" rx="4" fill="#263829"/>
          <rect class="bento-bar bento-bar-2" x="66" y="72" width="26" height="74" rx="4" fill="#36572e"/>
          <rect class="bento-bar bento-bar-3" x="104" y="82" width="26" height="64" rx="4" fill="#4d7c0f"/>
          <rect class="bento-bar bento-bar-4" x="142" y="54" width="26" height="92" rx="4" fill="#82d41a"/>
          <path d="M24 114 C64 98, 96 106, 134 76 C158 58, 178 62, 198 50" fill="none" stroke="#24354e" stroke-width="2"/>
          <path class="bento-spline" pathLength="1" d="M24 114 C64 98, 96 106, 134 76 C158 58, 178 62, 198 50" fill="none" stroke="#a7f34d" stroke-width="2.4" stroke-linecap="round"/>
          <g transform="translate(198, 56)">
            <rect width="98" height="26" rx="6" fill="#152033" stroke="#2a3d58"/>
            <text x="10" y="17" fill="#e9edf3" font-size="10" class="mono" data-i18n="svg.urutau.sales">Ventas · POS</text>
          </g>
          <g transform="translate(198, 88)">
            <rect width="98" height="26" rx="6" fill="#152033" stroke="#2a3d58"/>
            <text x="10" y="17" fill="#b5c0d2" font-size="10" class="mono" data-i18n="svg.urutau.stock">Stock</text>
          </g>
          <g transform="translate(198, 120)">
            <rect width="98" height="26" rx="6" fill="#152033" stroke="#2a3d58"/>
            <text x="10" y="17" fill="#82d41a" font-size="10" class="mono" data-i18n="svg.urutau.billing">Cobranzas</text>
          </g>
          <line x1="22" y1="160" x2="296" y2="160" stroke="#1e2a3d" stroke-width="1"/>
        </svg>''',
        'vectorflow': '''<svg class="bento-svg" viewBox="0 0 320 190" aria-hidden="true">
          <rect x="8" y="8" width="304" height="174" rx="10" fill="#101725" stroke="#223149"/>
          <g transform="translate(22, 26)">
            <rect width="122" height="58" rx="9" fill="#152033" stroke="#2d4363"/>
            <text x="12" y="21" fill="#e9edf3" font-size="10.5" font-weight="600" data-i18n="svg.wf.audio">WhatsApp · Audio</text>
            <g transform="translate(12, 30)">
              <rect class="wf-wave-bar" x="0" y="4" width="4" height="12" rx="2" fill="#82d41a"/>
              <rect class="wf-wave-bar" x="8" y="0" width="4" height="20" rx="2" fill="#82d41a"/>
              <rect class="wf-wave-bar" x="16" y="3" width="4" height="14" rx="2" fill="#a7f34d"/>
              <rect class="wf-wave-bar" x="24" y="1" width="4" height="18" rx="2" fill="#82d41a"/>
              <rect class="wf-wave-bar" x="32" y="5" width="4" height="10" rx="2" fill="#82d41a"/>
              <text x="48" y="14" fill="#8ea3bf" font-size="9.5" class="mono" data-i18n="svg.wf.quote">"¿mañana 14h?"</text>
            </g>
          </g>
          <path d="M144 55 C172 55, 168 118, 194 118" fill="none" stroke="#2a3d58" stroke-width="2"/>
          <path class="sifen-wire" d="M144 55 C172 55, 168 118, 194 118" fill="none" stroke="#82d41a" stroke-width="2.2" stroke-dasharray="6 8"/>
          <g transform="translate(196, 26)">
            <rect width="102" height="134" rx="9" fill="#151f30" stroke="#2c3e58"/>
            <text x="12" y="22" fill="#8ea3bf" font-size="9.5" class="mono">AGENDA URUTAU</text>
            <rect x="10" y="34" width="82" height="26" rx="5" fill="#101725" stroke="#243248"/>
            <text x="18" y="51" fill="#8ea3bf" font-size="10" class="mono">10:00 <tspan data-i18n="svg.wf.free">Libre</tspan></text>
            <rect x="10" y="68" width="82" height="28" rx="5" fill="#132924" stroke="#34d399"/>
            <text x="18" y="86" fill="#34d399" font-size="10" class="mono">14:00 Marina ✓</text>
            <rect x="10" y="104" width="82" height="20" rx="5" fill="#101725" stroke="#243248"/>
            <text x="18" y="118" fill="#8ea3bf" font-size="9.5" class="mono">16:00 <tspan data-i18n="svg.wf.free">Libre</tspan></text>
          </g>
          <rect x="22" y="102" width="122" height="58" rx="9" fill="#131c2c" stroke="#24344d"/>
          <text x="34" y="124" fill="#82d41a" font-size="9.5" class="mono">VECTORFLOW IA</text>
          <text x="34" y="142" fill="#e9edf3" font-size="10.5" data-i18n="svg.wf.confirmed">Reserva confirmada</text>
        </svg>''',
    }
    return svgs[slug]


def layout(title, description, depth, content, active=None, page_key='home'):
    root = '../' if depth else './'
    links = ''.join(
        f'<a href="{root}{item["slug"]}/index.html"'
        f'{" aria-current=\"page\"" if active == item["slug"] else ""}>{item["name"]}</a>'
        for item in PRODUCTS
    )
    sifen_current = ' aria-current="page"' if active == 'estado-sifen' else ''
    return f'''<!doctype html>
<html lang="es-PY" data-type="software" data-radius="soft" data-buttons="solid">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description, quote=True)}">
  <meta name="theme-color" content="#0a0d14">
  <meta name="page-type" content="software">
  <meta name="site-kind" content="software">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title, quote=True)}">
  <meta property="og:description" content="{escape(description, quote=True)}">
  <title>{escape(title)}</title>
  <link rel="icon" href="{root}assets/favicon.png" type="image/png">
  <link rel="stylesheet" href="{root}assets/site.css?v=7">
  <script>if(!matchMedia('(prefers-reduced-motion:reduce)').matches){{document.documentElement.classList.add('m-enter','has-motion');}}</script>
</head>
<body class="{'detail-page' if depth else 'home-page'}" data-page-key="{page_key}">
  <header class="site-header nav">
    <div class="frame wrap header-inner">
      <a class="skip" href="#conteudo" data-i18n="skip">Ir al contenido</a>
      <a class="wordmark" href="{root}index.html" aria-label="CodeArt">{brand_logo_svg()}<span class="brand-text">CodeArt</span></a>
      <nav aria-label="Menú principal">
        <a href="{root}index.html#arquitetura" data-i18n="nav.arch">Arquitectura</a>
        <a href="{root}index.html#solucoes" data-i18n="nav.solutions">Soluciones</a>
        <a href="{root}index.html#catalogo" data-i18n="nav.catalog">Catálogo</a>
        <a href="{root}index.html#sobre" data-i18n="nav.services">Servicios</a>
      </nav>
      <div class="header-controls">
        <a class="sifen-pill" href="{root}estado-sifen/index.html" data-sifen-badge{sifen_current} title="Estado de SIFEN">
          <span class="sifen-dot is-fallback" aria-hidden="true"></span>
          <span class="sifen-pill-label">Estado SIFEN</span>
        </a>
        <div class="lang-switch" role="group" aria-label="Idioma">
          <button type="button" class="lang-btn" data-lang-btn="es" aria-pressed="true">ES</button>
          <button type="button" class="lang-btn" data-lang-btn="pt" aria-pressed="false">PT</button>
        </div>
      </div>
    </div>
    <div class="scroll-progress" aria-hidden="true"></div>
  </header>
  {content}
  <footer class="site-footer closing">
    <div class="frame wrap footer-inner">
      <a class="wordmark" href="{root}index.html" aria-label="CodeArt">{brand_logo_svg()}<span class="brand-text">CodeArt</span></a>
      <nav aria-label="Soluciones CodeArt">{links} <a href="{root}estado-sifen/index.html"{sifen_current} data-i18n="nav.sifen">Estado de SIFEN</a></nav>
    </div>
  </footer>
  <dialog class="lightbox" id="lightbox" aria-label="Vista ampliada de pantalla">
    <div class="lightbox-head">
      <div>
        <strong data-lightbox-title></strong>
        <p data-lightbox-caption></p>
      </div>
      <button type="button" class="lightbox-close" data-lightbox-close aria-label="Cerrar vista">{icon('close')}</button>
    </div>
    <div class="lightbox-body" data-lightbox-body></div>
  </dialog>
  <script src="{root}assets/i18n.js?v=3" defer></script>
  <script src="{root}assets/sifen-status.js?v=3" defer></script>
  <script src="{root}assets/motion.js?v=5" defer></script>
</body>
</html>'''


def solution_card(product, idx):
    slug = product['slug']
    key = product['key']
    delay = idx * 70
    return f'''<li data-reveal style="--reveal-delay: {delay}ms"><a class="solution-row bento-card spotlight" href="{slug}/index.html" aria-labelledby="title-{slug}" aria-describedby="summary-{slug}">
      <div class="solution-copy">
        <div class="solution-copy-top">
          <span class="solution-category" data-i18n="sol.{key}.cat">{product['category']}</span>
          <h3 id="title-{slug}">{product['name']}</h3>
          <p id="summary-{slug}" data-i18n="sol.{key}.sum">{product['summary']}</p>
        </div>
        <span class="solution-cta"><span data-i18n="sol.cta">Ver solución</span> <span class="solution-arrow">{icon('arrow')}</span></span>
      </div>
      <div class="solution-media"><div class="bento-visual">{solution_svg(slug)}</div></div>
    </a></li>'''


def workflow_preview():
    controls = []
    panels = []
    for key, label, slug, result, steps in WORKFLOWS:
        checked = ' checked' if key == 'agenda' else ''
        controls.append(f'<label for="fluxo-{key}"><input type="radio" name="fluxo" id="fluxo-{key}"{checked}><span data-i18n="wf.tab.{key}">{label}</span></label>')
        nodes = ''.join(
            f'''<li data-wf-step="{idx}"><span class="diagram-icon">{icon(glyph)}</span><div><strong data-i18n="wf.{key}.{idx}.sys">{system}</strong><p data-i18n="wf.{key}.{idx}.act">{action}</p></div><span class="diagram-kind" data-i18n="wf.{key}.{idx}.kind">{kind}</span></li>'''
            for idx, (glyph, (system, action, kind)) in enumerate(zip(('message', 'flow', 'record'), steps))
        )
        panels.append(f'''<div class="workflow-panel" data-workflow="{key}">
          <div class="diagram-wrap">
            <svg class="diagram-rail" viewBox="0 0 24 220" preserveAspectRatio="none" aria-hidden="true">
              <path class="rail-track" d="M12 6 V214"/>
              <path class="rail-flow" d="M12 6 V214"/>
              <circle class="rail-pulse" cx="12" cy="14" r="3.5"><animate attributeName="cy" values="14;206;14" dur="3.6s" repeatCount="indefinite"/></circle>
            </svg>
            <ol class="diagram">{nodes}</ol>
          </div>
          <div class="workflow-result"><span>{icon('check')}<span data-i18n="wf.result.{key}">{result}</span></span><a href="{slug}/index.html"><span data-i18n="wf.link">Ver solución</span> {icon('arrow')}</a></div>
        </div>''')
    return f'''<div class="workflow app-frame spotlight" data-visual>
      <div class="workflow-bar"><span><i></i><span data-i18n="wf.bar">De la entrada al resultado</span></span><span class="wf-live" data-i18n="wf.live">En vivo · 3 etapas</span></div>
      <fieldset class="workflow-switch"><legend class="sr-only">Elegí un flujo de trabajo</legend>
        {''.join(controls)}
        <div class="workflow-panels">{''.join(panels)}</div>
      </fieldset>
    </div>'''


def pipeline_section():
    cards = []
    for idx, (num, module, title, desc, chip) in enumerate(PIPELINE_STAGES):
        active_cls = ' is-active' if idx == 0 else ''
        cards.append(f'''<button type="button" class="pipeline-step spotlight{active_cls}" data-stage="{idx}">
          <div class="pipeline-step-top">
            <span class="step-num">{num}</span>
            <span class="step-module" data-i18n="pipe.s{idx}.module">{module}</span>
          </div>
          <h3 data-i18n="pipe.s{idx}.title">{title}</h3>
          <p data-i18n="pipe.s{idx}.desc">{desc}</p>
          <span class="step-chip" data-i18n="pipe.s{idx}.chip">{chip}</span>
        </button>''')

    arch_svg = '''<svg class="arch-svg" viewBox="0 0 560 376" role="img" aria-label="Diagrama animado de la arquitectura integrada CodeArt">
      <defs>
        <pattern id="arch-dots" width="20" height="20" patternUnits="userSpaceOnUse">
          <circle cx="2" cy="2" r="1" fill="#1e2a3d"/>
        </pattern>
        <filter id="pipe-glow" x="-40%" y="-40%" width="180%" height="180%">
          <feGaussianBlur stdDeviation="2.5" result="blur"/>
          <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
        </filter>
      </defs>
      <rect width="560" height="376" fill="url(#arch-dots)"/>

      <path class="pipe-track" d="M242 71 C272 71, 288 71, 318 71"/>
      <path class="pipe-track" d="M421 108 C421 184, 380 184, 355 184 L205 184 C175 184, 139 206, 139 268"/>
      <path class="pipe-track" d="M242 305 C272 305, 288 305, 318 305"/>

      <path id="pipe-0" class="pipe-draw" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M242 71 C272 71, 288 71, 318 71"/>
      <path id="pipe-1" class="pipe-draw" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M421 108 C421 184, 380 184, 355 184 L205 184 C175 184, 139 206, 139 268"/>
      <path id="pipe-2" class="pipe-draw" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M242 305 C272 305, 288 305, 318 305"/>

      <g class="arch-hub" transform="translate(205, 168)">
        <rect width="150" height="32" rx="16"/>
        <text x="75" y="20" text-anchor="middle">codeart.events</text>
      </g>

      <circle class="pipe-packet" data-packet="0" r="4.5" cx="242" cy="71" filter="url(#pipe-glow)" opacity="0"/>
      <circle class="pipe-packet" data-packet="1" r="4.5" cx="421" cy="108" filter="url(#pipe-glow)" opacity="0"/>
      <circle class="pipe-packet" data-packet="2" r="4.5" cx="242" cy="305" filter="url(#pipe-glow)" opacity="0"/>

      <g class="arch-node is-active" data-node="0" transform="translate(36, 34)">
        <rect class="node-box" width="206" height="74" rx="12"/>
        <circle class="node-dot" cx="18" cy="22" r="4.5"/>
        <text class="node-title" x="30" y="26">WhatsApp · Cliente</text>
        <text class="node-sub" x="18" y="46" data-i18n="pipe.node0.sub">Texto, audio o imagen</text>
        <text class="node-tag" x="18" y="62" data-i18n="pipe.node0.tag">CANAL DE ENTRADA</text>
      </g>

      <g class="arch-node" data-node="1" transform="translate(318, 34)">
        <rect class="node-box" width="206" height="74" rx="12"/>
        <circle class="node-dot" cx="18" cy="22" r="4.5"/>
        <text class="node-title" x="30" y="26">VectorFlow IA</text>
        <text class="node-sub" x="18" y="46" data-i18n="pipe.node1.sub">Triaje, audio y agenda</text>
        <text class="node-tag" x="18" y="62" data-i18n="pipe.node1.tag">AUTOMATIZACIÓN · IA</text>
      </g>

      <g class="arch-node" data-node="2" transform="translate(36, 268)">
        <rect class="node-box" width="206" height="74" rx="12"/>
        <circle class="node-dot" cx="18" cy="22" r="4.5"/>
        <text class="node-title" x="30" y="26">Urutau ERP</text>
        <text class="node-sub" x="18" y="46" data-i18n="pipe.node2.sub">Agenda, ventas y stock</text>
        <text class="node-tag" x="18" y="62" data-i18n="pipe.node2.tag">NÚCLEO OPERATIVO</text>
      </g>

      <g class="arch-node" data-node="3" transform="translate(318, 268)">
        <rect class="node-box" width="206" height="74" rx="12"/>
        <circle class="node-dot" cx="18" cy="22" r="4.5"/>
        <text class="node-title" x="30" y="26">SIFEN API · ArteFact</text>
        <text class="node-sub" x="18" y="46" data-i18n="pipe.node3.sub">XML firmado y KuDE PDF</text>
        <text class="node-tag" x="18" y="62" data-i18n="pipe.node3.tag">EMISIÓN FISCAL · PY</text>
      </g>
    </svg>'''

    return f'''<section class="pipeline" id="arquitetura" data-pipeline aria-labelledby="arquitetura-titulo">
    <div class="frame wrap">
      <div class="pipeline-head">
        <div>
          <span class="section-eyebrow" data-i18n="pipe.eyebrow">Ecosistema integrado</span>
          <h2 id="arquitetura-titulo" data-i18n="pipe.title">De la atención en WhatsApp a la factura electrónica, sin retrabajo</h2>
        </div>
        <p class="pipeline-sub" data-i18n="pipe.sub">Recorré la secuencia o hacé clic en una etapa para ver cómo WhatsApp, VectorFlow, Urutau ERP y SIFEN trabajan conectados.</p>
      </div>
      <div class="pipeline-grid">
        <div class="pipeline-steps" role="list">{''.join(cards)}</div>
        <div class="pipeline-visual">
          <div class="pipeline-canvas app-frame spotlight">
            <div class="pipeline-chrome">
              <span class="chrome-left"><span class="chrome-dots" aria-hidden="true"><i></i><i></i><i></i></span>codeart.pipeline</span>
              <span class="pipeline-counter" data-pipe-counter>Etapa 01 / 04</span>
            </div>
            <div class="arch-svg-wrap">{arch_svg}</div>
            <div class="pipeline-telemetry">
              <span class="tele-event" data-pipe-event>event: whatsapp.message_in</span>
              <span class="tele-route" data-pipe-route>POST /vectorflow/webhook</span>
              <span class="tele-status" data-pipe-status>200 OK · 42ms</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>'''


def catalog_section():
    tabs = []
    panels = []
    for idx, item in enumerate(CATALOG):
        slug = item['slug']
        c_key = item['key']
        selected = 'true' if idx == 0 else 'false'
        hidden = '' if idx == 0 else ' hidden'
        tabs.append(
            f'<button type="button" class="catalog-tab" role="tab" aria-selected="{selected}" data-catalog-tab="{slug}" data-i18n="cat.{c_key}.tab">{item["tab"]}</button>'
        )

        benefits = ''.join(f'<li>{icon("check")}<span data-i18n="cat.{c_key}.b{b_idx}">{b}</span></li>' for b_idx, b in enumerate(item['benefits']))
        first_img, first_label, first_title, first_cap = item['screens'][0]
        first_title_pt = PT_TEXT[f'cat.{c_key}.s0.title']
        first_cap_pt = PT_TEXT[f'cat.{c_key}.s0.cap']
        thumbs = ''.join(
            f'''<button type="button" class="catalog-thumb{' is-active' if s_idx == 0 else ''}" data-shot-btn data-shot-src="assets/{img}" data-shot-title="{escape(s_title, quote=True)}" data-shot-caption="{escape(s_cap, quote=True)}" data-shot-title-pt="{escape(PT_TEXT[f'cat.{c_key}.s{s_idx}.title'], quote=True)}" data-shot-caption-pt="{escape(PT_TEXT[f'cat.{c_key}.s{s_idx}.cap'], quote=True)}">
              <img src="assets/{img}" alt="" width="240" height="150" loading="lazy">
              <span data-i18n="cat.{c_key}.s{s_idx}.label">{s_label}</span>
            </button>'''
            for s_idx, (img, s_label, s_title, s_cap) in enumerate(item['screens'])
        )

        demo_url = item['demo_url']
        is_external = demo_url.startswith('https://')
        domain_markup = (
            f'<a class="catalog-domain-link" href="{demo_url}" target="_blank" rel="noopener noreferrer">{item["domain"]} {icon("external")}</a>'
            if is_external else
            f'<span class="catalog-domain">{item["domain"]}</span>'
        )
        primary_demo_btn = (
            f'<a class="button" href="{demo_url}" target="_blank" rel="noopener noreferrer"><span data-i18n="cat.{c_key}.cta">{item["demo_label"]}</span> {icon("external")}</a>'
            if is_external else
            f'<a class="button" href="{demo_url}"><span data-i18n="cat.{c_key}.cta">{item["demo_label"]}</span> {icon("arrow")}</a>'
        )

        panels.append(f'''<div class="catalog-panel" role="tabpanel" data-catalog-panel="{slug}"{hidden}>
          <div class="catalog-layout">
            <div class="catalog-copy">
              <span class="catalog-badge" data-i18n="cat.{c_key}.badge">{item['badge']}</span>
              <h3 data-i18n="cat.{c_key}.head">{item['headline']}</h3>
              <p class="catalog-summary" data-i18n="cat.{c_key}.sum">{item['summary']}</p>
              <p class="catalog-list-title" data-i18n="cat.list.title">Lo que podés hacer en la práctica:</p>
              <ul class="catalog-benefits">{benefits}</ul>
              <div class="catalog-actions">
                {primary_demo_btn}
                <a class="text-link catalog-detail-link" href="{slug}/index.html"><span data-i18n="cat.detail">Ver detalles de la solución</span> {icon('arrow')}</a>
              </div>
            </div>
            <div class="catalog-showcase">
              <div class="catalog-stage app-frame spotlight">
                <div class="catalog-chrome">
                  <span class="chrome-left"><span class="chrome-dots" aria-hidden="true"><i></i><i></i><i></i></span>{domain_markup}</span>
                  <button type="button" class="catalog-zoom-btn" data-lightbox-trigger aria-label="Ampliar imagen seleccionada">{icon('expand')} <span data-i18n="cat.zoom">Ampliar</span></button>
                </div>
                <button type="button" class="catalog-screen-btn" data-lightbox-src="assets/{first_img}" data-lightbox-title="{escape(first_title, quote=True)}" data-lightbox-caption="{escape(first_cap, quote=True)}" data-lightbox-title-pt="{escape(first_title_pt, quote=True)}" data-lightbox-caption-pt="{escape(first_cap_pt, quote=True)}" aria-label="Abrir captura en pantalla completa">
                  <img data-stage-img src="assets/{first_img}" alt="{escape(first_title, quote=True)}" width="1440" height="900" loading="lazy">
                </button>
                <div class="catalog-caption-bar">
                  <strong data-stage-title>{first_title}</strong>
                  <p data-stage-caption>{first_cap}</p>
                </div>
              </div>
              <div class="catalog-thumbs" aria-label="Elegí una pantalla para visualizar">{thumbs}</div>
            </div>
          </div>
        </div>''')

    return f'''<section class="catalog" id="catalogo" data-catalog aria-labelledby="catalogo-titulo">
    <div class="frame wrap">
      <div class="section-heading" data-reveal>
        <div>
          <span class="section-eyebrow catalog-eyebrow" data-i18n="cat.eyebrow">Catálogo visual · Pantallas reales</span>
          <h2 id="catalogo-titulo" data-i18n="cat.title">Mirá los sistemas funcionando en la práctica</h2>
        </div>
        <p data-i18n="cat.sub">Sin lenguaje complicado: navegá por las pantallas reales y entendé qué resuelve cada sistema en tu negocio.</p>
      </div>
      <div class="catalog-tabs" role="tablist" aria-label="Elegí un sistema del catálogo">{''.join(tabs)}</div>
      <div class="catalog-panels">{''.join(panels)}</div>
      <div class="catalog-bot-note" data-reveal>
        <div>
          <span class="solution-category" data-i18n="cat.bot.cat">Atención en WhatsApp con IA</span>
          <strong data-i18n="cat.bot.title">VectorFlow · Próximamente catálogo en vivo del bot</strong>
          <p data-i18n="cat.bot.desc">Mientras preparamos la demostración en vivo por WhatsApp, podés probar la simulación interactiva de agendamiento integrado con Urutau ERP.</p>
        </div>
        <a class="text-link" href="vectorflow/index.html"><span data-i18n="cat.bot.cta">Probar simulación de VectorFlow</span> {icon('arrow')}</a>
      </div>
    </div>
  </section>'''


def booking_preview():
    return '''<div class="booking booking-interactive app-frame spotlight" data-visual role="group" aria-label="Ejemplo de integración entre VectorFlow y Urutau ERP">
      <div class="booking-caption"><span>VectorFlow + Urutau ERP</span><span data-i18n="detail.preview.demo">Demostración ilustrativa</span></div>
      <div class="booking-sync-bar" aria-hidden="true">
        <span>WhatsApp</span>
        <svg class="booking-sync-svg" viewBox="0 0 220 14" preserveAspectRatio="none">
          <path class="booking-sync-track" d="M4 7 H216"/>
          <path class="booking-sync-pulse" d="M4 7 H216"/>
        </svg>
        <span class="booking-sync-label">Agenda Urutau</span>
      </div>
      <div class="booking-body">
        <div class="conversation" role="group" aria-labelledby="conversation-title">
          <p class="preview-title" id="conversation-title" data-i18n="book.convTitle">Conversación en WhatsApp</p>
          <div class="message"><div><b>Marina</b><time datetime="09:20">09:20</time></div><p data-i18n="book.msg0">¿Tenés horario mañana a la tarde?</p></div>
          <div class="message reply"><div><b>VectorFlow</b><time datetime="09:20">09:20</time></div><p data-i18n="book.msg1">Tengo 14h o 16h. ¿Cuál te sirve mejor?</p></div>
          <div class="message reply"><div><b>VectorFlow</b><time datetime="09:21">09:21</time></div><p data-reply role="status" data-i18n="book.msg2">Confirmado para mañana a las 14h.</p></div>
        </div>
        <div class="schedule" role="group" aria-labelledby="schedule-title">
          <p class="preview-title" id="schedule-title" data-i18n="book.schedTitle">Agenda Urutau</p>
          <p class="schedule-day" data-i18n="book.day">Mañana</p>
          <div class="appointment is-booked" data-slot="14:00"><time datetime="14:00">14:00</time><span>Marina · Confirmada</span></div>
          <div class="appointment" data-slot="16:00"><time datetime="16:00">16:00</time><span data-i18n="book.available">Disponible</span></div>
          <fieldset class="booking-times" hidden><legend data-i18n="book.legend">Elegí un horario para simular</legend>
            <button type="button" data-time="14:00" aria-pressed="true">14h</button>
            <button type="button" data-time="16:00" aria-pressed="false">16h</button>
          </fieldset>
        </div>
      </div>
    </div><script src="../assets/booking.js?v=3" defer></script>'''


def product_preview(product):
    if product['slug'] == 'vectorflow':
        return booking_preview()
    p_key = product['key']
    title, *rows = product['screen']
    headers = ''.join(f'<th scope="col" data-i18n="p.{p_key}.col{i}">{label}</th>' for i, label in enumerate(product['columns']))
    entries = ''.join(
        f'<tr><th scope="row" data-i18n="p.{p_key}.r{ri}.c0">{kind}</th><td data-i18n="p.{p_key}.r{ri}.c1">{label}</td><td data-i18n="p.{p_key}.r{ri}.c2">{value}</td></tr>'
        for ri, (kind, label, value) in enumerate(rows)
    )
    return f'''<div class="product-preview app-frame spotlight" data-visual>
      <div class="booking-caption"><span>{product['name']}</span><span data-i18n="detail.preview.demo">Demostración ilustrativa</span></div>
      <table>
        <caption data-i18n="p.{p_key}.cap">{title}</caption>
        <thead><tr>{headers}</tr></thead>
        <tbody>{entries}</tbody>
      </table>
    </div>'''


def home():
    solution_items = ''.join(solution_card(product, idx) for idx, product in enumerate(PRODUCTS))
    body = f'''<main id="conteudo">
  <section class="hero hero--split" data-enter aria-labelledby="home-title">
    {hero_bg()}
    <div class="frame wrap hero-inner">
      <div class="hero-copy hero-text">
        <p class="hero-eyebrow"><span class="live-dot" aria-hidden="true"></span><span data-i18n="hero.eyebrow">Suite operativa SaaS · Pedidos, IA, ERP y Fiscal</span></p>
        <h1 id="home-title" data-i18n="hero.title">Software que asume tareas repetitivas</h1>
        <p class="lede" data-i18n="hero.lede">Automatizamos pedidos, agendamientos y facturación electrónica para que tu equipo tenga más tiempo para atender clientes y gestionar el negocio.</p>
        <div class="hero-actions"><a class="button" href="#catalogo"><span data-i18n="hero.cta.primary">Ver pantallas reales</span> {icon('arrow')}</a><a class="text-link" href="#arquitetura" data-i18n="hero.cta.secondary">Ver arquitectura en vivo</a></div>
      </div>
      {workflow_preview()}
    </div>
  </section>
  {pipeline_section()}
  <section class="solutions" id="solucoes" aria-labelledby="solucoes-titulo">
    <div class="frame wrap">
      <div class="section-heading" data-reveal><h2 id="solucoes-titulo" data-i18n="sol.title">Soluciones para tu operación</h2><p data-i18n="sol.sub">De la carta digital a la facturación electrónica, mirá lo que cada sistema automatiza en el día a día.</p></div>
      <ul class="solution-list">{solution_items}</ul>
    </div>
  </section>
  {catalog_section()}
  <section class="about" id="sobre" aria-labelledby="sobre-titulo">
    <div class="frame wrap about-inner">
      <div class="about-copy" data-reveal>
        <span class="section-eyebrow" data-i18n="about.eyebrow">APIs e integraciones</span>
        <h2 id="sobre-titulo" data-i18n="about.title">Qué desarrolla CodeArt</h2>
        <p class="lede" data-i18n="about.lede">De la conversación en WhatsApp al registro en el ERP, conectamos las etapas que hoy requieren trabajo manual.</p>
        <div class="api-sim app-frame spotlight" data-api-sim aria-label="Simulador de llamada a la API CodeArt">
          <div class="api-sim-head">
            <div class="api-tabs" role="tablist" aria-label="Elegí el endpoint">
              <button type="button" class="api-tab" role="tab" aria-selected="true" data-api-tab="agenda">Agenda</button>
              <button type="button" class="api-tab" role="tab" aria-selected="false" data-api-tab="sifen">SIFEN</button>
              <button type="button" class="api-tab" role="tab" aria-selected="false" data-api-tab="pedido">Pedido</button>
            </div>
            <button type="button" class="api-trigger" data-api-trigger data-i18n="about.sim.trigger">Simular</button>
          </div>
          <div class="api-sim-body">
            <code class="api-endpoint" data-api-endpoint><b>POST</b> /api/v1/agenda/reserva</code>
            <pre class="api-payload" data-api-payload>{{ "cliente": "Marina", "horario": "14:00", "origen": "whatsapp" }}</pre>
            <svg class="api-trace" viewBox="0 0 360 22" preserveAspectRatio="none" aria-hidden="true">
              <circle cx="8" cy="11" r="4" fill="#82d41a"/>
              <path class="api-trace-track" d="M16 11 H344"/>
              <path class="api-trace-beam" d="M16 11 H344"/>
              <circle cx="352" cy="11" r="4" fill="#34d399"/>
            </svg>
            <div class="api-result">
              <span class="api-badge">{icon('check')}<code data-api-code>201</code> <span data-api-msg>Reserva creada</span></span>
              <span class="api-latency tabular" data-api-latency>64ms</span>
            </div>
          </div>
        </div>
        <a class="button" href="mailto:api@codeart.com.py?subject=Integraci%C3%B3n%20con%20CodeArt"><span data-i18n="about.cta">Hablar sobre integraciones</span> {icon('arrow')}</a>
      </div>
      <div class="service-list-wrap" data-reveal>
        <svg class="service-rail" viewBox="0 0 4 300" preserveAspectRatio="none" aria-hidden="true">
          <path class="service-rail-track" d="M2 0 V300"/>
          <path class="service-rail-fill" pathLength="1" d="M2 0 V300"/>
        </svg>
        <div class="service-list">
          <article data-reveal style="--reveal-delay: 0ms">{icon('record')}<div><h3 data-i18n="about.s0.title">Sistemas de operación y gestión</h3><p data-i18n="about.s0.desc">Carta digital, pedidos por QR de mesa y paneles para seguir ventas, stock y finanzas.</p></div></article>
          <article data-reveal style="--reveal-delay: 80ms">{icon('flow')}<div><h3 data-i18n="about.s1.title">Integraciones entre sistemas</h3><p data-i18n="about.s1.desc">APIs que llevan los datos de la venta a la facturación y permiten consultar el retorno del documento fiscal.</p></div></article>
          <article data-reveal style="--reveal-delay: 160ms">{icon('message')}<div><h3 data-i18n="about.s2.title">Automatización de atención</h3><p data-i18n="about.s2.desc">Asistentes que interpretan mensajes, consultan la agenda y registran reservas por WhatsApp.</p></div></article>
        </div>
      </div>
    </div>
  </section>
</main>'''
    return layout('CodeArt | Software para automatizar rutinas empresariales', 'CodeArt desarrolla software para automatizar pedidos, agendamientos y facturación electrónica en Paraguay. Conocé Pedido, ArteFact SIFEN API, Urutau ERP y VectorFlow.', 0, body, page_key='home')


def detail_screens_strip(slug):
    cat = CATALOG_BY_SLUG.get(slug)
    if not cat:
        return ''
    c_key = cat['key']
    cards = ''.join(
        f'''<button type="button" class="detail-screen-card" data-lightbox-src="../assets/{img}" data-lightbox-title="{escape(s_title, quote=True)}" data-lightbox-caption="{escape(s_cap, quote=True)}" data-lightbox-title-pt="{escape(PT_TEXT[f'cat.{c_key}.s{s_idx}.title'], quote=True)}" data-lightbox-caption-pt="{escape(PT_TEXT[f'cat.{c_key}.s{s_idx}.cap'], quote=True)}">
          <img src="../assets/{img}" alt="{escape(s_title, quote=True)}" width="1440" height="900" loading="lazy">
          <div><strong data-i18n="cat.{c_key}.s{s_idx}.title">{s_title}</strong><span data-i18n="cat.{c_key}.s{s_idx}.cap">{s_cap}</span></div>
        </button>'''
        for s_idx, (img, _, s_title, s_cap) in enumerate(cat['screens'])
    )
    return f'''<div class="detail-screens" data-reveal>
      <h3 data-i18n="detail.realScreens">Pantallas reales del sistema</h3>
      <div class="detail-screens-grid">{cards}</div>
    </div>'''


def sifen_api_sections():
    endpoints = [
        ('crear', 'POST', '/api/facturas', 'Facturas'),
        ('enviar', 'POST', '/api/facturas/{id}/enviar', 'SIFEN'),
        ('kude', 'GET', '/api/facturas/{id}/kude', 'KuDE PDF'),
        ('lote', 'POST', '/api/facturas/lote/enviar', 'Lotes'),
        ('ruc', 'GET', '/api/consultas/ruc/{ruc}', 'Consultas'),
        ('evento', 'POST', '/api/eventos/cancelacion', 'Eventos'),
    ]
    btn_html = ''.join(
        f'''<button type="button" class="api-endpoint-btn" data-exp-btn="{key}" aria-selected="{'true' if idx == 0 else 'false'}">
          <span class="api-method{' is-get' if method == 'GET' else ''}">{method}</span>
          <span class="api-endpoint-path">{path}</span>
          <span class="api-endpoint-tag">{tag}</span>
        </button>'''
        for idx, (key, method, path, tag) in enumerate(endpoints)
    )

    doc_types = [
        ('FE', 'Factura Electrónica', 'Documento fiscal estándar para operaciones comerciales B2B y B2C con IVA 5%, 10% o exenta.'),
        ('NC', 'Nota de Crédito', 'Anulación parcial o total, devoluciones y descuentos posteriores sobre facturas ya emitidas.'),
        ('ND', 'Nota de Débito', 'Recargos o cargos financieros adicionales vinculados a un documento electrónico.'),
        ('AF', 'Autofactura', 'Comprobante emitido por el comprador al adquirir bienes o servicios de no contribuyentes.'),
        ('NR', 'Nota de Remisión', 'Respaldo oficial para transporte y movimiento de mercaderías entre depósitos o clientes.'),
        ('LOTES', 'Envío por Lote', 'Transmisión asíncrona por lotes con protocolo de seguimiento y sincronización automática.'),
        ('EVENTOS', 'Cancelación e Inutilización', 'Gestión completa de eventos SIFEN para cancelar CDC aprobado o inutilizar rangos numéricos.'),
        ('KUDE', 'KuDE PDF + QR Público', 'Generación instantánea de representación gráfica en PDF y consulta pública por /public/kude/{cdc}.'),
    ]
    docs_html = ''.join(
        f'''<article class="doc-type-card">
          <span class="doc-type-code">{code}</span>
          <h3 data-i18n="sifen.doc.{idx}.t">{title}</h3>
          <p data-i18n="sifen.doc.{idx}.d">{desc}</p>
        </article>'''
        for idx, (code, title, desc) in enumerate(doc_types)
    )

    return f'''<section class="api-explorer-section" aria-labelledby="api-explorer-titulo">
      <div class="frame">
        <div class="api-explorer-head">
          <div>
            <span class="section-eyebrow" data-i18n="sifen.api.eyebrow">SIFEN Client API v2.0.0 · OpenAPI 3.0</span>
            <h2 id="api-explorer-titulo" data-i18n="sifen.api.title">Explorá los endpoints reales de ArteFact</h2>
            <p data-i18n="sifen.api.sub">Documentación interactiva disponible en de.codeart.com.py/api-docs/ con autenticación por X-API-Token o JWT Bearer.</p>
          </div>
          <div class="api-auth-badges">
            <span class="auth-chip">Header: X-API-Token</span>
            <span class="auth-chip">Bearer JWT</span>
            <a class="button" href="https://de.codeart.com.py/api-docs/" target="_blank" rel="noopener noreferrer"><span data-i18n="sifen.api.openDocs">Abrir Swagger UI completo</span> {icon('external')}</a>
          </div>
        </div>
        <div class="api-explorer-grid" data-api-explorer>
          <div class="api-endpoints-list" role="tablist" aria-label="Endpoints de la API ArteFact">{btn_html}</div>
          <div class="api-explorer-detail">
            <div class="api-explorer-detail-head">
              <strong data-exp-route>POST /api/facturas</strong>
              <span class="auth-chip" data-exp-auth>X-API-Token | Bearer JWT</span>
            </div>
            <div class="api-explorer-detail-body">
              <p class="api-explorer-desc" data-exp-desc></p>
              <pre class="api-explorer-code" data-exp-code></pre>
            </div>
          </div>
        </div>
      </div>
    </section>
    <section class="doc-types-section" aria-labelledby="doc-types-titulo">
      <div class="frame">
        <span class="section-eyebrow catalog-eyebrow" data-i18n="sifen.docs.eyebrow">Documentos y recursos DNIT / SIFEN</span>
        <h2 id="doc-types-titulo" data-i18n="sifen.docs.title">Todo lo que la API ArteFact soporta en Paraguay</h2>
        <div class="doc-types-grid">{docs_html}</div>
      </div>
    </section>'''


def detail(p):
    slug = p['slug']
    p_key = p['key']
    media = f'../assets/{slug}'
    features = ''.join(
        f'<article data-reveal style="--reveal-delay: {idx * 70}ms"><h3 data-i18n="p.{p_key}.f{idx}.t">{title}</h3><p data-i18n="p.{p_key}.f{idx}.d">{description}</p></article>'
        for idx, (title, description) in enumerate(p['features'])
    )
    steps = ''.join(f'<li data-i18n="p.{p_key}.st{idx}">{step}</li>' for idx, step in enumerate(p['steps']))
    related = ' <span aria-hidden="true">·</span> '.join(
        f'<a href="../{item["slug"]}/index.html">{item["name"]}</a>' for item in PRODUCTS if item['slug'] != slug
    )
    screens_strip = detail_screens_strip(slug)
    demo_url = p.get('demo_url', '')
    if demo_url.startswith('https://'):
        detail_actions = f'<a class="button" href="{demo_url}" target="_blank" rel="noopener noreferrer"><span data-i18n="p.{p_key}.demoLabel">{p["demo_label"]}</span> {icon("external")}</a><a class="text-link" href="#demonstracao" data-i18n="detail.demo.screens">Ver pantallas y demostración</a>'
    elif demo_url:
        detail_actions = f'<a class="button" href="#demonstracao" data-i18n="detail.demo.btn">Ver demostración</a><a class="text-link" href="{demo_url}"><span data-i18n="p.{p_key}.demoLabel">{p["demo_label"]}</span></a>'
    else:
        detail_actions = '<a class="button" href="#demonstracao" data-i18n="detail.demo.btn">Ver demostración</a>'

    sifen_widget = ''
    extra_sections = ''
    if slug == 'sifen-api':
        sifen_widget = f'''<div class="sifen-inline-card" data-sifen-widget>
          <div class="sifen-inline-meta">
            <span class="sifen-inline-head"><span class="sifen-dot is-fallback" aria-hidden="true"></span><span data-sifen-widget-title>Monitoreo independiente CodeArt · SIFEN</span></span>
            <p class="sifen-inline-sub" data-sifen-widget-sub>Consultando respuesta directa de sifen.set.gov.py...</p>
          </div>
          <div class="sifen-inline-actions">
            <a class="button" href="../estado-sifen/index.html"><span data-i18n="detail.sifen.statusBtn">Ver Estado de SIFEN</span> {icon('arrow')}</a>
          </div>
        </div>'''
        extra_sections = sifen_api_sections()

    body = f'''<main id="conteudo" class="product">
  <section class="product-hero" data-enter>
    <div class="frame">
      <a class="back-link" href="../index.html#catalogo" data-i18n="detail.back">Volver al catálogo</a>
      <div class="product-hero-inner">
        <div class="hero-copy"><p class="product-name">{p['name']}</p><h1 data-i18n="p.{p_key}.headline">{p['headline']}</h1><p class="lede" data-i18n="p.{p_key}.intro">{p['intro']}</p><div class="hero-actions">{detail_actions}</div>{sifen_widget}</div>
        {product_preview(p)}
      </div>
    </div>
  </section>
  <section class="frame features" aria-labelledby="recursos-titulo"><h2 id="recursos-titulo" data-reveal data-i18n="detail.features">Qué hace</h2><div class="feature-grid">{features}</div></section>
  {extra_sections}
  <section class="demo" id="demonstracao" aria-labelledby="demo-titulo">
    <div class="frame"><div class="section-heading" data-reveal><h2 id="demo-titulo" data-i18n="detail.how">Cómo funciona</h2><p data-i18n="p.{p_key}.video">{p['video']}</p></div>
      <div class="demo-grid"><div data-reveal><h3><a class="text-link" href="{media}.webp" data-i18n="detail.mainScreen">Pantalla principal del sistema</a></h3><a class="gallery-image" href="{media}.webp" data-lightbox-src="{media}.webp" data-lightbox-title="{escape(p['name'], quote=True)}" data-lightbox-caption="{escape(p['photo'], quote=True)}"><img src="{media}.webp" alt="{escape(p['photo'], quote=True)}" width="1440" height="900" loading="lazy"></a></div>
      <div data-reveal style="--reveal-delay: 90ms"><h3 data-i18n="detail.videoTitle">Video ilustrativo sin audio</h3><video controls playsinline preload="none" poster="{media}-video.webp" aria-label="{escape(p['video'], quote=True)}"><source src="{media}.mp4" type="video/mp4">Tu navegador puede <a href="{media}.mp4">descargar el video</a>.</video></div></div>
      {screens_strip}
      <div class="steps-wrap" data-reveal>
        <svg class="steps-rail" viewBox="0 0 900 24" preserveAspectRatio="none" aria-hidden="true">
          <path class="steps-rail-track" d="M16 12 H884"/>
          <path class="steps-rail-fill" pathLength="1" d="M16 12 H884"/>
          <circle cx="16" cy="12" r="5" fill="#4d7c0f"/>
          <circle cx="450" cy="12" r="5" fill="#4d7c0f"/>
          <circle cx="884" cy="12" r="5" fill="#4d7c0f"/>
        </svg>
        <ol class="steps" aria-label="Etapas mostradas en el video">{steps}</ol>
      </div>
    </div>
  </section>
  <section class="frame related" aria-label="Otras soluciones" data-reveal><h2 data-i18n="detail.related">Explorá otras soluciones</h2><nav aria-label="Otras soluciones de CodeArt">{related}</nav></section>
</main>'''
    return layout(f'{p["name"]} | CodeArt', p['intro'], 1, body, slug, page_key=slug)


def estado_sifen():
    body = f'''<main id="conteudo" class="status-page" data-sifen-page>
  <section class="status-hero" data-enter>
    <div class="frame">
      <a class="back-link" href="../sifen-api/index.html" style="color: var(--signal);" data-i18n="detail.back">Volver al catálogo</a>
      <div class="status-hero-top">
        <div>
          <span class="section-eyebrow" data-i18n="status.eyebrow">Monitoreo independiente CodeArt · SIFEN Paraguay</span>
          <h1 data-i18n="status.title">Estado de SIFEN en tiempo real</h1>
          <p class="lede" data-i18n="status.lede">Sondas directas cada 60 s en los 6 servicios web oficiales de producción (sifen.set.gov.py) + telemetría de envíos reales de ArteFact — sin depender del Semáforo de la DNIT.</p>
        </div>
        <div class="hero-actions" style="margin-top:0;">
          <button type="button" class="status-refresh-btn" data-sifen-refresh data-i18n="status.refresh">Actualizar ahora</button>
          <a class="text-link" href="https://semaforo-sifen.dnit.gov.py/semaforo/" target="_blank" rel="noopener noreferrer" style="color: var(--dark-muted);" data-i18n="status.dnitRef">Ref. externa: Semáforo DNIT</a>
        </div>
      </div>
      <div class="status-banner is-fallback" data-sifen-banner role="status">
        <div class="status-banner-main">
          <span class="sifen-dot is-fallback" aria-hidden="true"></span>
          <div>
            <strong data-sifen-banner-title>Consultando estado de SIFEN...</strong>
            <p data-sifen-banner-sub>Verificando respuesta directa de sifen.set.gov.py.</p>
          </div>
        </div>
        <div class="status-banner-meta">
          <span data-sifen-updated>—</span>
        </div>
      </div>
      <div class="status-metrics">
        <div class="status-metric-card">
          <div class="status-metric-label" data-i18n="status.m0.label">Disponibilidad hoy</div>
          <div class="status-metric-value" data-sifen-avail>—</div>
        </div>
        <div class="status-metric-card">
          <div class="status-metric-label" data-i18n="status.m1.label">Latencia típica</div>
          <div class="status-metric-value" data-sifen-latency>—</div>
        </div>
        <div class="status-metric-card">
          <div class="status-metric-label" data-i18n="status.m2.label">Fuente de monitoreo</div>
          <div class="status-metric-value" data-sifen-source>Monitor CodeArt</div>
        </div>
      </div>
    </div>
  </section>
  <section class="status-body">
    <div class="frame">
      <div data-sifen-telemetry></div>
      <div class="section-heading" style="margin-top: 40px;">
        <div>
          <h2 data-i18n="status.services.title">Sondas directas en los servicios web de SIFEN</h2>
        </div>
        <p data-i18n="status.services.sub">Latencia e historial de los 6 endpoints oficiales en sifen.set.gov.py monitoreados por CodeArt.</p>
      </div>
      <div class="status-services-grid" data-sifen-services></div>
      <div class="status-incidents">
        <h2 data-i18n="status.incidents.title">Historial de caídas (90 días)</h2>
        <div class="incident-list" data-sifen-incidents></div>
      </div>
      <div class="status-faq">
        <article class="status-faq-item">
          <h3 data-i18n="status.faq0.q">¿Cómo monitoreamos SIFEN sin depender del Semáforo de la DNIT?</h3>
          <p data-i18n="status.faq0.a">Nuestra API realiza sondas HTTP directas cada 60 s a los 6 servicios web oficiales de producción (sifen.set.gov.py) y combina el resultado con la telemetría real de los envíos de ArteFact. Así, incluso si el Semáforo oficial se cae, seguimos detectando interrupciones reales.</p>
        </article>
        <article class="status-faq-item">
          <h3 data-i18n="status.faq1.q">¿Qué hacer si SIFEN está lento o caído?</h3>
          <p data-i18n="status.faq1.a">El Manual Técnico de la DNIT otorga hasta 72 horas desde la firma digital para transmitir el documento. En ArteFact, el XML y el KuDE quedan guardados localmente para reenviar o transmitir por lotes cuando SIFEN se normalice.</p>
        </article>
        <article class="status-faq-item">
          <h3 data-i18n="status.faq2.q">¿Esta página es oficial de la DNIT?</h3>
          <p data-i18n="status.faq2.a">No. Es una herramienta independiente mantenida por CodeArt para dar visibilidad a los usuarios de ArteFact. Monitorea exclusivamente SIFEN (facturación electrónica) y no mide otros sistemas de la DNIT como Marangatu.</p>
        </article>
        <article class="status-faq-item">
          <h3 data-i18n="status.faq3.q">¿Con qué frecuencia se verifica el estado?</h3>
          <p data-i18n="status.faq3.a">Las sondas directas corren cada 60 segundos con historial persistente de 90 días. Si un servicio falla durante 3 minutos seguidos (o los envíos reales de ArteFact fallan continuamente), registramos un incidente automáticamente.</p>
        </article>
      </div>
    </div>
  </section>
</main>'''
    return layout('Estado de SIFEN | CodeArt', 'Monitoreo independiente en tiempo real de los servicios web SIFEN (sifen.set.gov.py) en Paraguay.', 1, body, 'estado-sifen', page_key='estado-sifen')


def build_i18n_js():
    pt_json = json.dumps(PT_TEXT, ensure_ascii=False, indent=2)
    titles_json = json.dumps(PT_TITLES, ensure_ascii=False, indent=2)
    script = f'''/* Auto-generated by build.py from i18n_pt.py — do not edit manually */
(() => {{
  const STORAGE_KEY = "codeart-lang";
  const esCache = new WeakMap();
  const esTitle = document.title;
  const pageKey = document.body ? document.body.getAttribute("data-page-key") : "";

  const PT = {pt_json};
  const PT_TITLES = {titles_json};

  let currentLang = "es";

  const captureEs = () => {{
    document.querySelectorAll("[data-i18n]").forEach((el) => {{
      if (!esCache.has(el)) {{
        esCache.set(el, el.textContent);
      }}
    }});
  }};

  const applyLang = (lang) => {{
    currentLang = lang === "pt" ? "pt" : "es";
    captureEs();

    document.documentElement.lang = currentLang === "pt" ? "pt-BR" : "es-PY";

    if (currentLang === "pt" && pageKey && PT_TITLES[pageKey]) {{
      document.title = PT_TITLES[pageKey];
    }} else if (currentLang === "es") {{
      document.title = esTitle;
    }}

    document.querySelectorAll("[data-i18n]").forEach((el) => {{
      const key = el.getAttribute("data-i18n");
      if (currentLang === "pt" && Object.prototype.hasOwnProperty.call(PT, key)) {{
        el.textContent = PT[key];
      }} else if (currentLang === "es" && esCache.has(el)) {{
        el.textContent = esCache.get(el);
      }}
    }});

    document.querySelectorAll("[data-lang-btn]").forEach((btn) => {{
      btn.setAttribute("aria-pressed", String(btn.dataset.langBtn === currentLang));
    }});

    try {{
      localStorage.setItem(STORAGE_KEY, currentLang);
    }} catch {{
      // ignore storage errors in restricted environments
    }}

    document.dispatchEvent(new CustomEvent("codeart:langchange", {{ detail: {{ lang: currentLang }} }}));
  }};

  document.addEventListener("click", (event) => {{
    const btn = event.target.closest("[data-lang-btn]");
    if (!btn) return;
    applyLang(btn.dataset.langBtn);
  }});

  window.CodeartI18n = {{
    getLang: () => currentLang,
    setLang: applyLang,
    t: (key, fallback = "") => (currentLang === "pt" && Object.prototype.hasOwnProperty.call(PT, key) ? PT[key] : fallback),
  }};

  let saved = "es";
  try {{
    saved = localStorage.getItem(STORAGE_KEY) || "es";
  }} catch {{
    saved = "es";
  }}
  captureEs();
  applyLang(saved);
}})();
'''
    (DIST / 'assets' / 'i18n.js').write_text(script, encoding='utf-8')


def build_thumbnails():
    from PIL import Image, ImageOps

    assets = DIST / 'assets'
    for product in PRODUCTS:
        slug = product['slug']
        with Image.open(assets / f'{slug}.webp') as original:
            thumbnail = ImageOps.fit(original, (544, 306), method=Image.Resampling.LANCZOS)
            thumbnail.save(assets / f'{slug}-card.webp', quality=86)


if __name__ == '__main__':
    parser = ArgumentParser(description='Build the CodeArt static site.')
    parser.add_argument('--thumbnails', action='store_true', help='Regenerate catalog thumbnails with Pillow.')
    if parser.parse_args().thumbnails:
        build_thumbnails()
    build_i18n_js()
    (DIST / 'index.html').write_text(home(), encoding='utf-8')
    for product in PRODUCTS:
        page = DIST / product['slug'] / 'index.html'
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(detail(product), encoding='utf-8')
    sifen_page = DIST / 'estado-sifen' / 'index.html'
    sifen_page.parent.mkdir(parents=True, exist_ok=True)
    sifen_page.write_text(estado_sifen(), encoding='utf-8')
