# -*- coding: utf-8 -*-
"""
Genera la presentación de la sustentación de T6 de FitLoyalty.

Uso (desde la raíz del repositorio):
    python docs/entrega-t6/presentacion.py

Escribe «Documentación/Presentación T6 FitLoyalty.pptx». Las cifras son las
mismas del informe de cierre (docs/entrega-t6/informe.py), que dice de qué
archivo sale cada una. Cada diapositiva trae notas para quien presenta.
"""
import os

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
SALIDA = os.path.join(RAIZ, 'Documentación', 'Presentación T6 FitLoyalty.pptx')

# Paleta de FitLoyalty (la del panel): violeta y magenta sobre un fondo casi negro.
OSCURO = RGBColor(0x1B, 0x14, 0x30)
VIOLETA = RGBColor(0x7C, 0x5C, 0xE6)
MAGENTA = RGBColor(0xC0, 0x26, 0xD3)
TINTE = RGBColor(0xF3, 0xF0, 0xFB)
BLANCO = RGBColor(0xFF, 0xFF, 0xFF)
TEXTO = RGBColor(0x1F, 0x1F, 0x29)
GRIS = RGBColor(0x5B, 0x5F, 0x6B)
VERDE = RGBColor(0x2E, 0x8B, 0x2E)
VERDE_T = RGBColor(0xE3, 0xF4, 0xE1)
AMBAR = RGBColor(0x8A, 0x5A, 0x00)
AMBAR_T = RGBColor(0xFF, 0xF0, 0xCC)
GRIS_T = RGBColor(0xEC, 0xED, 0xF0)
LAVANDA = RGBColor(0xCF, 0xC4, 0xF5)

FUENTE = 'Calibri'
REPO = 'github.com/Luis140721/Proyecto_Fitloyalty'
RELEASES = os.environ.get('RELEASES', '4')

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
L_TITULO, L_SOLO_TITULO = prs.slide_layouts[0], prs.slide_layouts[5]
W = prs.slide_width


def fondo(slide, color):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = color


def texto(slide, x, y, w, h, parrafos, tam=16, color=TEXTO, negrita=False, alinear=PP_ALIGN.LEFT,
          ancla=MSO_ANCHOR.TOP, nombre=None, espacio=6):
    """parrafos: str o lista de str / (str, dict de opciones) / lista de runs [(txt, opts), ...]."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if nombre:
        tb.name = nombre
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = ancla
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    if isinstance(parrafos, str):
        parrafos = [parrafos]
    for i, par in enumerate(parrafos):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = alinear
        p.space_after = Pt(espacio)
        runs = par if isinstance(par, list) else [par]
        for r in runs:
            t, o = (r, {}) if isinstance(r, str) else r
            run = p.add_run()
            run.text = t
            fnt = run.font
            fnt.name = FUENTE
            fnt.size = Pt(o.get('tam', tam))
            fnt.bold = o.get('negrita', negrita)
            fnt.italic = o.get('cursiva', False)
            fnt.color.rgb = o.get('color', color)
    return tb


def vinetas(slide, x, y, w, h, items, tam=16, color=TEXTO, nombre=None):
    """Lista con viñetas reales (no un «•» escrito). items: str o [(txt, opts), ...]."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if nombre:
        tb.name = nombre
    tf = tb.text_frame
    tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(8)
        pPr = p._p.get_or_add_pPr()
        pPr.set('marL', str(Inches(0.25)))
        pPr.set('indent', str(-Inches(0.22)))
        bu = pPr.makeelement('{http://schemas.openxmlformats.org/drawingml/2006/main}buChar', {'char': '•'})
        pPr.append(bu)
        runs = it if isinstance(it, list) else [it]
        for r in runs:
            t, o = (r, {}) if isinstance(r, str) else r
            run = p.add_run()
            run.text = t
            run.font.name = FUENTE
            run.font.size = Pt(o.get('tam', tam))
            run.font.bold = o.get('negrita', False)
            run.font.color.rgb = o.get('color', color)
    return tb


def caja(slide, x, y, w, h, relleno, borde=None, redonda=True, nombre=None):
    forma = MSO_SHAPE.ROUNDED_RECTANGLE if redonda else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(forma, Inches(x), Inches(y), Inches(w), Inches(h))
    if redonda:
        s.adjustments[0] = 0.08
    s.fill.solid()
    s.fill.fore_color.rgb = relleno
    if borde:
        s.line.color.rgb = borde
        s.line.width = Pt(1.25)
    else:
        s.line.fill.background()
    s.shadow.inherit = False
    if nombre:
        s.name = nombre
    return s


def circulo(slide, x, y, d, relleno, txt, tam=16, color=BLANCO, nombre=None):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    s.fill.solid()
    s.fill.fore_color.rgb = relleno
    s.line.fill.background()
    s.shadow.inherit = False
    tf = s.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = txt
    r.font.name = FUENTE
    r.font.size = Pt(tam)
    r.font.bold = True
    r.font.color.rgb = color
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    if nombre:
        s.name = nombre
    return s


def chip(slide, x, y, txt, tipo):
    rel, col = {'ok': (VERDE_T, VERDE), 'acl': (AMBAR_T, AMBAR), 'na': (GRIS_T, GRIS)}[tipo]
    ancho = {'ok': 1.15, 'acl': 1.5, 'na': 1.05}[tipo]
    s = caja(slide, x, y, ancho, 0.3, rel)
    s.adjustments[0] = 0.5
    tf = s.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = txt
    r.font.name = FUENTE
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = col
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return s


def diapositiva(titulo, notas, oscura=False):
    s = prs.slides.add_slide(L_SOLO_TITULO)
    fondo(s, OSCURO if oscura else BLANCO)
    t = s.shapes.title
    t.left, t.top, t.width, t.height = Inches(0.6), Inches(0.35), Inches(12.1), Inches(0.9)
    tf = t.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.05)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = titulo
    r.font.name = FUENTE
    r.font.size = Pt(34)
    r.font.bold = True
    r.font.color.rgb = BLANCO if oscura else OSCURO
    s.notes_slide.notes_text_frame.text = notas
    # Pie: número y proyecto, siempre en el mismo lugar.
    texto(s, 0.6, 7.0, 6, 0.3, f'FitLoyalty · Cierre T6 · {REPO}', tam=10,
          color=LAVANDA if oscura else GRIS, nombre='Pie')
    texto(s, 11.9, 7.0, 0.8, 0.3, str(len(prs.slides)), tam=10, color=LAVANDA if oscura else GRIS,
          alinear=PP_ALIGN.RIGHT, nombre='Número')
    return s


# ---------------------------------------------------------------- 1. Portada
s = prs.slides.add_slide(L_TITULO)
fondo(s, OSCURO)
for ph in list(s.placeholders):
    ph._element.getparent().remove(ph._element)
circulo(s, 0.8, 0.8, 0.9, VIOLETA, 'F', tam=30, nombre='Logo')
texto(s, 1.9, 0.95, 6, 0.6, 'FitLoyalty', tam=26, color=BLANCO, negrita=True)
texto(s, 0.8, 2.3, 11.5, 1.4, 'Cierre del trimestre 6', tam=50, color=BLANCO, negrita=True, nombre='Título')
texto(s, 0.8, 3.55, 11.5, 0.8, 'Cómo cumplimos la Lista de Chequeo T6 — Cierre de Construcción del Software',
      tam=22, color=LAVANDA)
texto(s, 0.8, 5.0, 11.5, 1.4, ['Luis Fernando Sánchez Loaiza · Santiago Salamanca Narváez · Daniel Felipe Torres',
                              'Servicio Nacional de Aprendizaje SENA · Análisis y Desarrollo de Software · Ficha 3228973 A'],
      tam=15, color=BLANCO)
texto(s, 0.8, 6.45, 7, 0.4, 'Bogotá D.C., 1 de diciembre de 2026', tam=14, color=LAVANDA)
s.notes_slide.notes_text_frame.text = (
    'Equipo y ficha. FitLoyalty en una frase: un sistema para que los gimnasios '
    'pequeños lleven a sus miembros, sus pagos y sus ingresos, y no los pierdan. La presentación sigue la lista de '
    'chequeo T6, ítem por ítem. El detalle y las evidencias están en el informe de cierre en PDF, en la carpeta '
    'Documentación del repositorio.')

# ---------------------------------------------------------------- 2. Qué es
s = diapositiva('Qué es FitLoyalty', (
    'El problema: los gimnasios de barrio operan sin herramientas digitales especializadas y no saben a tiempo quién dejó de venir o '
    'quién está por vencer. FitLoyalty lo resuelve con tres partes: el panel web para el dueño y recepción, la app '
    'para el miembro y la API que guarda todo y aplica las reglas. Es SaaS: cada gimnasio crea su cuenta y ve solo '
    'sus datos.'))
texto(s, 0.6, 1.35, 12, 0.9, 'Un sistema para que los gimnasios pequeños lleven a sus miembros, sus pagos y sus ingresos, '
      'y sepan a tiempo quién está por vencer o dejó de venir.', tam=18, color=GRIS)
partes = [
    ('P', 'Panel web', 'El dueño y recepción registran miembros, planes, pagos e ingresos, y ven el tablero del gimnasio.'),
    ('A', 'App del miembro', 'Cada miembro ve su plan, su QR de acceso (cambia cada 30 s), su asistencia, sus retos y los mensajes.'),
    ('API', 'API (backend)', 'Recibe lo que piden el panel y la app, revisa los datos, aplica las reglas y guarda en la base.'),
]
for i, (letra, tit, desc) in enumerate(partes):
    x = 0.6 + i * 4.1
    caja(s, x, 2.6, 3.8, 3.2, TINTE, nombre=f'Tarjeta {tit}')
    circulo(s, x + 0.3, 2.9, 0.8, VIOLETA if i != 2 else MAGENTA, letra, tam=16 if len(letra) > 1 else 22)
    texto(s, x + 0.3, 3.9, 3.3, 0.5, tit, tam=20, negrita=True, color=OSCURO)
    texto(s, x + 0.3, 4.45, 3.3, 1.7, desc, tam=15, color=TEXTO)

# ---------------------------------------------------------------- 3. Arquitectura
s = diapositiva('Cómo está construido', (
    'Recorrer el dibujo de izquierda a derecha: el panel en Vercel y la app en el celular le piden todo a la API en '
    'Render, que guarda en PostgreSQL en Neon. GitHub Actions corre 6 revisiones en cada cambio antes de dejarlo '
    'entrar, y UptimeRobot revisa cada 5 minutos que la API responda. Es un solo backend dividido en módulos. El '
    'diagrama completo está en docs/arquitectura/ARQUITECTURA.md.'))
nodos = [
    (0.6, 1.7, 'Panel web', 'React + Vite', 'Vercel', VIOLETA),
    (0.6, 4.3, 'App del miembro', 'Flutter (Android)', 'En el celular', VIOLETA),
    (4.95, 3.0, 'API', 'Node.js + Express', 'Render · un solo servicio en módulos', MAGENTA),
    (9.3, 3.0, 'Base de datos', 'PostgreSQL', 'Neon · 22 migraciones', VIOLETA),
]
for x, y, tit, tec, donde, col in nodos:
    caja(s, x, y, 3.4, 1.7, BLANCO, borde=col, nombre=f'Nodo {tit}')
    texto(s, x + 0.2, y + 0.15, 3.0, 0.5, tit, tam=20, negrita=True, color=OSCURO)
    texto(s, x + 0.2, y + 0.65, 3.0, 0.4, tec, tam=15, color=TEXTO)
    texto(s, x + 0.2, y + 1.08, 3.0, 0.4, donde, tam=13, color=GRIS)
for x1, y1, x2, y2 in ((4.0, 2.55, 4.95, 3.55), (4.0, 5.15, 4.95, 4.25), (8.35, 3.85, 9.3, 3.85)):
    c = s.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = GRIS
    c.line.width = Pt(2)
    c.line._get_or_add_ln().append(c.line._get_or_add_ln().makeelement(
        '{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd', {'type': 'triangle'}))
caja(s, 4.95, 5.5, 3.4, 1.15, TINTE, nombre='GitHub Actions')
texto(s, 5.15, 5.6, 3.0, 1.0, [[('GitHub Actions', {'negrita': True, 'color': OSCURO})], '6 revisiones en cada cambio'], tam=14)
caja(s, 9.3, 5.5, 3.4, 1.15, TINTE, nombre='UptimeRobot')
texto(s, 9.5, 5.6, 3.0, 1.0, [[('UptimeRobot', {'negrita': True, 'color': OSCURO})], 'revisa la API cada 5 minutos'], tam=14)

# ---------------------------------------------------------------- 4. Cifras
s = diapositiva('El cierre en seis cifras', (
    'Estas son las cifras para recordar. 40 de 40 requisitos implementados. 2.512 pruebas automáticas en verde en la '
    're-ejecución del 23 de noviembre. El check-in, que es el módulo crítico, tiene 97,45 % de cobertura (la lista '
    'pide 50 %). 100 % de disponibilidad de 5:00 a 22:00 la semana del 23 al 29 de noviembre. 10 defectos registrados '
    f'y 9 verificados. {RELEASES} releases a producción.'), oscura=True)
cifras = [
    ('40 / 40', 'requisitos implementados'),
    ('2.512', 'pruebas automáticas en verde'),
    ('97,45 %', 'cobertura del check-in (pide 50 %)'),
    ('100 %', 'disponible de 5:00 a 22:00 en la semana medida'),
    ('9 de 10', 'defectos corregidos y verificados'),
    (RELEASES, 'releases en producción'),
]
for i, (num, etq) in enumerate(cifras):
    col, fila = i % 3, i // 3
    x, y = 0.6 + col * 4.1, 1.75 + fila * 2.6
    caja(s, x, y, 3.8, 2.2, RGBColor(0x2A, 0x20, 0x48), nombre=f'Cifra {etq}')
    texto(s, x + 0.3, y + 0.2, 3.3, 1.1, num, tam=48, negrita=True, color=BLANCO)
    texto(s, x + 0.3, y + 1.35, 3.3, 0.8, etq, tam=16, color=LAVANDA)

# ---------------------------------------------------------------- 5. Resumen checklist
s = diapositiva('La lista de chequeo T6, ítem por ítem', (
    'La lista tiene 15 ítems en cinco dimensiones. 13 están entregados con su evidencia en el repositorio. El ítem 3 '
    'está entregado con una aclaración, que se explica en la siguiente sección. El ítem 6 es una bonificación de IoT '
    'y no aplica, porque el proyecto no tiene un componente IoT.'))
items = [
    (1, 'D1', 'Visión de cierre honesta', 'ok'), (2, 'D1', 'Retrospectivas con reflexión de pruebas', 'ok'),
    (3, 'D2', '4.° backend sin errores y diferenciado', 'acl'), (4, 'D2', 'Validación, JWT e instalación desde cero', 'ok'),
    (5, 'D2', 'Arquitectura y demo de punta a punta', 'ok'), (6, 'D2*', 'Bonificación IoT', 'na'),
    (7, 'D3', 'Plan de pruebas y ambiente separado', 'ok'), (8, 'D3', 'Matriz de 29 casos de prueba', 'ok'),
    (9, 'D3', 'Pruebas unitarias y Postman', 'ok'), (10, 'D3', 'Reporte de ejecución y defectos', 'ok'),
    (11, 'D3', 'Ciclos detectar → corregir → verificar', 'ok'), (12, 'D4', 'README con pruebas y API documentada', 'ok'),
    (13, 'D4', 'Commits: construir y corregir aparte', 'ok'), (14, 'D5', 'Linter sin errores', 'ok'),
    (15, 'D5', 'Comparación de backends y deuda técnica', 'ok'),
]
ETQ = {'ok': 'Entregado', 'acl': 'Con aclaración', 'na': 'No aplica'}
for i, (n, dim, txt, est) in enumerate(items):
    col, fila = i // 8, i % 8
    x, y = 0.6 + col * 6.2, 1.45 + fila * 0.68
    circulo(s, x, y, 0.5, VIOLETA if est != 'na' else GRIS, str(n), tam=14)
    texto(s, x + 0.6, y + 0.04, 0.55, 0.45, dim, tam=12, color=GRIS, negrita=True, ancla=MSO_ANCHOR.MIDDLE)
    texto(s, x + 1.15, y + 0.04, 3.05, 0.45, txt, tam=14, color=TEXTO, ancla=MSO_ANCHOR.MIDDLE)
    chip(s, x + 4.2 if est != 'acl' else x + 4.2, y + 0.1, ETQ[est], est)

# ---------------------------------------------------------------- 6. D1
s = diapositiva('D1 · Gestión: cierre honesto y retrospectivas', (
    'Ítem 1: la visión de cierre dice qué quedó terminado y qué pasa a T7, con prioridad P1, P2 y P3. Ítem 2: '
    'retrospectivas de los Sprints 8 y 9 con la opinión de los tres y una sección de lo que aprendimos sobre las '
    'pruebas. Una lección para citar: una prueba en verde puede no probar nada; por eso cada prueba nueva se '
    'hizo fallar a propósito al menos una vez.'))
for i, (n, tit, puntos, ev) in enumerate([
    (1, 'Visión de cierre', [f'Lo terminado: 40 requisitos, pruebas y {RELEASES} releases',
                             'Lo que pasa a T7, con prioridad P1, P2 y P3',
                             'Lo que no se alcanza y los riesgos'], 'docs/cierre/vision-cierre-t6-t7.md'),
    (2, 'Retrospectivas', ['Sprints 8 y 9 de Azure DevOps',
                           'Opiniones de los tres integrantes',
                           '«Qué aprendimos sobre las pruebas» en cada una'], 'docs/cierre/retrospectivas.md'),
]):
    x = 0.6 + i * 6.2
    caja(s, x, 1.5, 5.9, 3.45, TINTE, nombre=f'Ítem {n}')
    circulo(s, x + 0.3, 1.75, 0.6, VIOLETA, str(n), tam=18)
    texto(s, x + 1.1, 1.8, 4.6, 0.5, tit, tam=22, negrita=True, color=OSCURO)
    vinetas(s, x + 0.3, 2.6, 5.4, 1.7, puntos, tam=16)
    texto(s, x + 0.3, 4.35, 5.4, 0.4, ev, tam=12, color=VIOLETA)
caja(s, 0.6, 5.25, 12.1, 1.15, BLANCO, borde=LAVANDA, nombre='Lección')
texto(s, 0.9, 5.4, 11.5, 1.2, [[('Una lección sobre pruebas: ', {'negrita': True, 'color': MAGENTA}),
                                ('una prueba en verde puede no probar nada. Por eso cada prueba nueva se hizo fallar a '
                                 'propósito al menos una vez antes de confiar en ella.', {})]], tam=17)

# ---------------------------------------------------------------- 7. D2 backend
s = diapositiva('D2 · El cuarto backend: lo explicamos tal cual', (
    'FitLoyalty tiene un solo backend: no hay un cuarto servicio aparte, y el mismo backend atiende al panel y a la app. '
    'Por dentro está dividido en módulos, cada uno con su '
    'trabajo y sus pruebas. Arranca sin errores en tres lugares: el CI de cada PR, Docker desde cero (26 de noviembre) '
    'y producción en Render (100 % de disponibilidad la semana medida). La diferencia con los backends anteriores está '
    'en la siguiente diapositiva.'))
texto(s, 0.6, 1.35, 12.1, 0.9, [[('Un solo backend', {'negrita': True, 'color': MAGENTA}),
                                 (', Node.js + Express + PostgreSQL, dividido en módulos con su trabajo y sus pruebas. '
                                  'No hay un cuarto servicio aparte.', {})]], tam=19)
mods = ['auth', 'staff', 'miembros', 'checkin y asistencia', 'dashboard', 'config', 'notificaciones y tareas',
        'campañas y retos', 'preferencias (Ley 2300)', 'cliente (app)', 'contrato', 'billing (prueba gratis)',
        'vista', 'admin (mantenimiento)']
for i, m in enumerate(mods):
    col, fila = i % 4, i // 4
    x, y = 0.6 + col * 1.95, 2.45 + fila * 0.72
    b = caja(s, x, y, 1.8, 0.55, TINTE, nombre=f'Módulo {m}')
    b.adjustments[0] = 0.3
    tf = b.text_frame
    tf.margin_left = tf.margin_right = Inches(0.05)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = m
    r.font.name = FUENTE
    r.font.size = Pt(12)
    r.font.color.rgb = OSCURO
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
texto(s, 0.6, 5.45, 7.6, 0.4, '17 archivos de rutas en backend/src/routes/', tam=12, color=VIOLETA)
caja(s, 8.6, 2.45, 4.1, 4.2, OSCURO, nombre='Arranca sin errores')
texto(s, 8.9, 2.6, 3.6, 0.5, 'Arranca sin errores en', tam=18, negrita=True, color=BLANCO)
for i, (t1, t2) in enumerate([('CI de cada PR', 'API contra PostgreSQL 16'), ('Docker desde cero', '26-nov: 22 migraciones'),
                              ('Producción (Render)', '100 % de 5:00 a 22:00')]):
    y = 3.3 + i * 1.07
    circulo(s, 8.9, y, 0.5, VERDE, '✓', tam=16)
    texto(s, 9.55, y - 0.05, 3.0, 0.4, t1, tam=16, negrita=True, color=BLANCO)
    texto(s, 9.55, y + 0.35, 3.0, 0.4, t2, tam=13, color=LAVANDA)

# ---------------------------------------------------------------- 8. D2 comparación
s = diapositiva('D2 · Cuatro backends, cuatro problemas distintos', (
    'Esta tabla es la responsabilidad diferenciada: cada backend del programa resuelve un problema distinto y muestra un '
    'cambio técnico. De CDAutoAlert, sin pruebas ni despliegue, a FitLoyalty, con cuatro niveles de prueba, umbral de '
    'cobertura y producción. El detalle completo está en la sección 4 de docs/cierre/deuda-tecnica.md.'))
filas = [
    ['', 'CDAutoAlert', 'FitLoyalty', 'Acuario', 'AI Knowledge Assistant'],
    ['Fecha', 'Abril 2026', 'Desde mayo 2026', 'Jul.–sep. 2026', 'Noviembre 2026'],
    ['Para qué', 'CRUD de CDA y vehículos', 'CRM de gimnasios', 'Tienda de acuario', 'Chat con modelo de lenguaje'],
    ['Lenguaje', 'JavaScript + Express 4', 'JavaScript + Express 4', 'TypeScript + Express 5', 'Python + FastAPI'],
    ['Datos', 'PostgreSQL', 'PostgreSQL + 22 migraciones', 'PostgreSQL y MongoDB', 'Sin base de datos'],
    ['Pruebas', 'Ninguna', '4 niveles + umbral', '65 pruebas', '37 pruebas'],
    ['Despliegue', 'Sin registro', 'Render, Vercel, Neon', 'Local', 'Local'],
]
tbl = s.shapes.add_table(len(filas), 5, Inches(0.6), Inches(1.5), Inches(12.1), Inches(4.9)).table
anchos = [1.7, 2.45, 2.85, 2.45, 2.65]
for j, a in enumerate(anchos):
    tbl.columns[j].width = Inches(a)
for i, fila in enumerate(filas):
    for j, val in enumerate(fila):
        c = tbl.cell(i, j)
        c.text = val
        c.margin_left = c.margin_right = Inches(0.1)
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = c.text_frame.paragraphs[0]
        r = p.runs[0] if p.runs else p.add_run()
        r.font.name = FUENTE
        r.font.size = Pt(15 if i else 16)
        r.font.bold = (i == 0 or j == 0)
        r.font.color.rgb = BLANCO if i == 0 else (OSCURO if j == 0 else TEXTO)
        c.fill.solid()
        if i == 0:
            c.fill.fore_color.rgb = MAGENTA if j == 2 else OSCURO
        elif j == 2:
            c.fill.fore_color.rgb = TINTE
        else:
            c.fill.fore_color.rgb = BLANCO if i % 2 else RGBColor(0xF8, 0xF8, 0xFA)

# ---------------------------------------------------------------- 9. D2 resto
s = diapositiva('D2 · Seguro, instalable y demostrable', (
    'Ítem 4: zod revisa cada dato y responde 400 diciendo qué campo falló; JWT con roles para el personal y el miembro; '
    'se instala desde cero con Docker y los .env.example. Ítem 5: diagrama de arquitectura y guion de demo de 15 pasos, '
    'más 44 pruebas automáticas de punta a punta. Ítem 6: no tenemos componente IoT; el lector de QR funciona como un '
    'teclado.'))
for i, (n, tit, puntos, chip_t) in enumerate([
    (4, 'Validación, JWT e instalación', ['zod: dato inválido → 400 con el campo que falló',
                                          'JWT con roles: personal y miembro',
                                          'Docker y .env.example: instalado desde cero el 26-nov'], 'ok'),
    (5, 'Arquitectura y demo', ['Diagrama, ambientes y flujos principales',
                                'Guion de demo de 15 pasos (panel + app)',
                                '44 pruebas automáticas de punta a punta'], 'ok'),
    (6, 'IoT (bonificación)', ['Sin componente IoT',
                               'El lector de QR funciona como un teclado'], 'na'),
]):
    x = 0.6 + i * 4.1
    caja(s, x, 1.5, 3.8, 4.4, TINTE, nombre=f'Ítem {n}')
    circulo(s, x + 0.3, 1.8, 0.6, VIOLETA if chip_t == 'ok' else GRIS, str(n), tam=18)
    chip(s, x + 1.1, 1.95, ETQ[chip_t], chip_t)
    texto(s, x + 0.3, 2.65, 3.3, 0.9, tit, tam=20, negrita=True, color=OSCURO)
    vinetas(s, x + 0.3, 3.55, 3.35, 2.8, puntos, tam=15)

# ---------------------------------------------------------------- 10. D3 pruebas
s = diapositiva('D3 · Pruebas: 2.512 en verde', (
    'Ítems 7 a 9. El plan dice qué se prueba, en qué niveles y en un ambiente aparte: una base de pruebas en el '
    'puerto 5433, distinta de la de desarrollo. La gráfica muestra las pruebas de la re-ejecución del 23 de '
    'noviembre por nivel; todas pasaron. La matriz tiene 29 casos, 10 positivos y 19 negativos, automatizados en '
    'Postman. El módulo crítico, el check-in, tiene 97,45 % de cobertura; la lista pide 50 %.'))
datos = CategoryChartData()
datos.categories = ['Unitarias backend', 'Integración con BD', 'Panel (Vitest)', 'De punta a punta', 'API (Postman)']
datos.add_series('Pruebas que pasan (23-nov)', (1343, 272, 895, 44, 29))
g = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(1.5), Inches(7.4), Inches(4.9), datos).chart
g.has_legend = False
g.has_title = True
g.chart_title.text_frame.text = 'Pruebas que pasan por nivel (23 de noviembre de 2026)'
tp = g.chart_title.text_frame.paragraphs[0].runs[0].font
tp.size, tp.bold, tp.name, tp.color.rgb = Pt(14), True, FUENTE, OSCURO
pl = g.plots[0]
pl.gap_width = 60
pl.has_data_labels = True
dl = pl.data_labels
dl.font.size, dl.font.name, dl.font.color.rgb = Pt(13), FUENTE, TEXTO
dl.number_format, dl.number_format_is_linked = '#,##0', False
dl.position = XL_LABEL_POSITION.OUTSIDE_END
pl.series[0].format.fill.solid()
pl.series[0].format.fill.fore_color.rgb = VIOLETA
g.category_axis.tick_labels.font.size = Pt(13)
g.category_axis.tick_labels.font.name = FUENTE
g.category_axis.reverse_order = True
g.value_axis.visible = False
g.value_axis.has_major_gridlines = False
g.category_axis.format.line.color.rgb = GRIS_T
texto(s, 0.6, 6.45, 7.4, 0.4, 'Las 71 pruebas que corren en los dos primeros niveles se cuentan una sola vez: total 2.512.',
      tam=11, color=GRIS)
for i, (num, etq) in enumerate([('97,45 %', 'cobertura del check-in (pide 50 %)'), ('29', 'casos en la matriz: 10 positivos y 19 negativos'),
                                ('5433', 'puerto de la base de pruebas, aparte de la de desarrollo')]):
    y = 1.5 + i * 1.68
    caja(s, 8.4, y, 4.3, 1.5, TINTE, nombre=f'Dato {etq}')
    texto(s, 8.65, y + 0.1, 3.9, 0.7, num, tam=30, negrita=True, color=MAGENTA)
    texto(s, 8.65, y + 0.8, 3.9, 0.65, etq, tam=14, color=TEXTO)

# ---------------------------------------------------------------- 11. D3 defectos
s = diapositiva('D3 · Defectos: detectar, corregir, verificar', (
    'Ítems 10 y 11. Los defectos están en GitHub Issues con etiquetas de severidad y de estado: 10 en total, 9 '
    'verificados y 1 en corrección (el #99, con su arreglo en revisión). Hay 7 ciclos completos y 2 verificaciones. Ejemplo, D-06: '
    'si se caía la red al comprobar la sesión, el panel mandaba al inicio de sesión. Lo corrigió Daniel en el PR #141 '
    'y lo verificó otra persona, Santiago, con 34 pruebas y una prueba manual sin red.'))
datos = CategoryChartData()
datos.categories = ['Alta', 'Media', 'Baja']
datos.add_series('Defectos', (4, 5, 1))
g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.5), Inches(4.6), Inches(4.2), datos).chart
g.has_legend = False
g.has_title = True
g.chart_title.text_frame.text = '10 defectos por severidad'
tp = g.chart_title.text_frame.paragraphs[0].runs[0].font
tp.size, tp.bold, tp.name, tp.color.rgb = Pt(14), True, FUENTE, OSCURO
pl = g.plots[0]
pl.gap_width = 70
pl.has_data_labels = True
pl.data_labels.font.size, pl.data_labels.font.name = Pt(14), FUENTE
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
pl.series[0].format.fill.solid()
pl.series[0].format.fill.fore_color.rgb = MAGENTA
g.value_axis.visible = False
g.value_axis.has_major_gridlines = False
g.category_axis.tick_labels.font.size = Pt(13)
g.category_axis.tick_labels.font.name = FUENTE
texto(s, 0.6, 5.85, 4.6, 0.8, [[('9 verificados', {'negrita': True, 'color': VERDE}), (' · 1 en corrección (D-07, #99)', {})]], tam=15)
pasos = [('Detectar', 'Prueba o caso que lo encuentra'), ('Corregir', 'Commit o PR que lo arregla'), ('Verificar', 'Re-ejecución, idealmente por otra persona')]
for i, (t1, t2) in enumerate(pasos):
    x = 5.7 + i * 2.4
    circulo(s, x + 0.75, 1.6, 0.7, VIOLETA, str(i + 1), tam=20)
    texto(s, x, 2.4, 2.2, 0.45, t1, tam=17, negrita=True, color=OSCURO, alinear=PP_ALIGN.CENTER)
    texto(s, x, 2.85, 2.2, 0.8, t2, tam=13, color=GRIS, alinear=PP_ALIGN.CENTER)
caja(s, 5.7, 4.0, 7.0, 2.3, TINTE, nombre='Ejemplo D-06')
texto(s, 6.0, 4.15, 6.5, 2.4, [
    [('Ejemplo: D-06 (#98)', {'negrita': True, 'color': MAGENTA})],
    [('Detectar: ', {'negrita': True}), ('un corte de red al comprobar la sesión mandaba al inicio de sesión.', {})],
    [('Corregir: ', {'negrita': True}), ('PR #141 (Daniel).', {})],
    [('Verificar: ', {'negrita': True}), ('Santiago corrió 34 pruebas de la sesión y probó el panel sin red.', {})],
], tam=15)

# ---------------------------------------------------------------- 12. D4 y D5
s = diapositiva('D4 y D5 · Documentación y calidad', (
    'Ítem 12: el README tiene la sección Pruebas y la API está documentada con 94 operaciones en OpenAPI; una prueba '
    'falla si el código y la documentación dejan de coincidir. Ítem 13: los commits usan feat para construir y fix '
    'para corregir; desde octubre de 2026 siguen la convención, salvo 5 «Revert» que crea git, y el registro de defectos enlaza cada arreglo con su commit. Ítem 14: ESLint con 0 errores en backend y panel, revisado en cada PR. '
    'Ítem 15: comparación de los cuatro backends y 43 elementos de deuda técnica priorizados: 5 altos, 17 medios y '
    '21 bajos.'))
datos = CategoryChartData()
datos.categories = ['test', 'fix', 'docs', 'feat', 'chore']
datos.add_series('Commits en develop', (181, 179, 157, 69, 33))  # de 697; 17 de otros tipos y 61 sin la convención (hasta septiembre)
g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.5), Inches(6.0), Inches(4.6), datos).chart
g.has_legend = False
g.has_title = True
g.chart_title.text_frame.text = 'Commits por tipo en develop (ítem 13)'
tp = g.chart_title.text_frame.paragraphs[0].runs[0].font
tp.size, tp.bold, tp.name, tp.color.rgb = Pt(14), True, FUENTE, OSCURO
pl = g.plots[0]
pl.gap_width = 60
pl.has_data_labels = True
pl.data_labels.font.size, pl.data_labels.font.name = Pt(13), FUENTE
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
pl.series[0].format.fill.solid()
pl.series[0].format.fill.fore_color.rgb = VIOLETA
g.value_axis.visible = False
g.value_axis.has_major_gridlines = False
g.category_axis.tick_labels.font.size = Pt(13)
g.category_axis.tick_labels.font.name = FUENTE
texto(s, 0.6, 6.2, 6.0, 0.5, 'feat = construir · fix = corregir · desde octubre de 2026 siguen la convención (salvo 5 «Revert» de git)', tam=12, color=GRIS)
for i, (n, num, etq) in enumerate([(12, '94', 'operaciones de la API documentadas en OpenAPI'),
                                   (14, '0', 'errores de ESLint en backend y panel'),
                                   (15, '43', 'elementos de deuda técnica: 5 altos, 17 medios y 21 bajos')]):
    y = 1.5 + i * 1.6
    caja(s, 7.0, y, 5.7, 1.42, TINTE, nombre=f'Ítem {n}')
    circulo(s, 7.25, y + 0.4, 0.6, VIOLETA, str(n), tam=16)
    texto(s, 8.05, y + 0.2, 1.5, 1.0, num, tam=32, negrita=True, color=MAGENTA, ancla=MSO_ANCHOR.MIDDLE)
    texto(s, 9.55, y + 0.2, 3.0, 1.1, etq, tam=14, color=TEXTO, ancla=MSO_ANCHOR.MIDDLE)

# ---------------------------------------------------------------- 13. Prueba de humo
s = diapositiva('Prueba de humo en producción, 30 de noviembre', (
    'La prueba de humo es un recorrido rápido por el sistema publicado. Lo principal funcionó. Encontró detalles en el '
    'panel y en la página de inicio, y se corrigieron el mismo día en el PR #146, con su revisión y sus pruebas. Lo que '
    'exige cambiar el servidor o la app del celular pasa a T7: eso no se cambia un día antes de la sustentación. '
    'El registro está en docs/evidencias/prueba-humo-2026-11-30.md.'))
cols = [
    ('Funcionó', VERDE, ['Inicio de sesión y alta de miembros', 'App del miembro', 'Check-in con QR y por documento',
                         'Congelación, retos y campañas (Ley 2300)']),
    ('Corregido el mismo día (PR #146)', VIOLETA, ['Página de inicio sin promesas que no se cumplen', 'WhatsApp con el indicativo 57',
                                                   'Celular de 10 dígitos en la ficha', 'Equipo y tablero ordenados']),
    ('Pasa a T7', MAGENTA, ['Fechas en hora UTC después de las 7 p. m.', 'Token del miembro desactivado',
                            'Detalles de la app del miembro', 'Pago en línea del plan']),
]
for i, (tit, col, puntos) in enumerate(cols):
    x = 0.6 + i * 4.1
    caja(s, x, 1.5, 3.8, 4.3, TINTE, nombre=f'Columna {tit}')
    circulo(s, x + 0.3, 1.75, 0.55, col, ['✓', '↻', '→'][i], tam=18)
    texto(s, x + 1.0, 1.72, 2.7, 0.9, tit, tam=17, negrita=True, color=OSCURO, ancla=MSO_ANCHOR.MIDDLE)
    vinetas(s, x + 0.3, 2.8, 3.35, 3.6, puntos, tam=15)

# ---------------------------------------------------------------- 14. T7
s = diapositiva('Lo que pasa a T7', (
    'Lo que pasa a T7, ordenado por prioridad. P1: lo que afecta datos, seguridad u operación diaria. P2: lo que pide '
    'la lista de T7 y todavía no existe. P3: mejoras que pueden esperar. El detalle con la evidencia de cada fila está '
    'en la sección 4 de docs/cierre/vision-cierre-t6-t7.md.'))
prios = [
    ('P1', MAGENTA, 'Datos, seguridad y operación', ['Render que se despliegue solo y no se duerma', 'Pendientes de seguridad',
                                                     'Hallazgos del servidor de la prueba de humo']),
    ('P2', VIOLETA, 'Lo que pide T7', ['Errores de la base como «intenta de nuevo» (#99)', 'Manuales y plan de implantación',
                                       'Historias a medias y revisión legal']),
    ('P3', GRIS, 'Mejoras', ['WhatsApp automático desde el servidor', 'Notificaciones en la app',
                             'Detalles de la app del miembro']),
]
for i, (p, col, tit, puntos) in enumerate(prios):
    x = 0.6 + i * 4.1
    caja(s, x, 1.5, 3.8, 4.3, BLANCO, borde=col, nombre=f'Prioridad {p}')
    circulo(s, x + 0.3, 1.8, 0.8, col, p, tam=20)
    texto(s, x + 1.25, 1.92, 2.4, 0.6, tit, tam=17, negrita=True, color=OSCURO)
    vinetas(s, x + 0.3, 2.95, 3.35, 3.5, puntos, tam=15)

# ---------------------------------------------------------------- 15. Cierre
s = diapositiva('Gracias', (
    'Idea principal: el sistema está construido, probado y en producción, y lo que falta está escrito y '
    'priorizado. Para las preguntas, si piden ver algo, abrir el informe de cierre en PDF (carpeta Documentación) o el '
    'panel en producción.'), oscura=True)
texto(s, 0.6, 1.6, 12, 1.2, 'Construido, probado y en producción. Lo que falta, escrito y priorizado.',
      tam=28, color=LAVANDA)
for i, (t1, t2) in enumerate([('Repositorio', REPO), ('Panel en producción', 'fitloyalty-zeta.vercel.app'),
                              ('Informe de cierre', 'Documentación/Informe de Cierre T6 FitLoyalty.pdf')]):
    y = 3.4 + i * 1.0
    circulo(s, 0.6, y, 0.6, VIOLETA, str(i + 1), tam=16)
    texto(s, 1.4, y - 0.05, 3.5, 0.4, t1, tam=16, negrita=True, color=BLANCO)
    texto(s, 1.4, y + 0.32, 10, 0.4, t2, tam=15, color=LAVANDA)
texto(s, 8.4, 6.2, 4.3, 0.5, '¿Preguntas?', tam=30, negrita=True, color=BLANCO, alinear=PP_ALIGN.RIGHT)

prs.core_properties.title = 'FitLoyalty · Cierre del trimestre 6'
prs.core_properties.author = 'Luis Fernando Sánchez Loaiza, Santiago Salamanca Narváez, Daniel Felipe Torres'
os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
prs.save(SALIDA)
print('PPTX:', SALIDA, '| diapositivas:', len(prs.slides))
