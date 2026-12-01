# -*- coding: utf-8 -*-
"""
Genera «Documentación/Documentos de la Lista de Chequeo T6 FitLoyalty.pdf».

Es el texto completo, sin resumir, de cada documento con el que se cumple la Lista
de Chequeo T6, ordenado ítem por ítem. El informe de cierre resume; este documento
reúne los originales. El contenido se lee del repositorio al generar el PDF, así
que siempre coincide con los archivos.

Uso (desde la raíz del repositorio):
    python Documentación/entrega-t6/documentos-completos.py

Requiere Python 3 con `markdown` y `pypdf`, Microsoft Edge o Google Chrome, y la
CLI `gh` con sesión iniciada para la lista de defectos de GitHub (si no está, el
PDF dice que no se pudo consultar). Los diagramas Mermaid se dibujan con
mermaid.js desde cdn.jsdelivr.net, así que hace falta conexión a internet.
"""
import datetime
import json
import os
import re
import subprocess
import sys
from urllib.parse import unquote, quote

import markdown

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import informe as inf  # noqa: E402  (reutiliza los ítems, el estilo y la conversión a PDF)

RAIZ = inf.RAIZ
HTML_SALIDA = os.path.join(AQUI, 'documentos-completos-t6.html')
PDF_SALIDA = os.path.join(RAIZ, 'Documentación', 'Documentos de la Lista de Chequeo T6 FitLoyalty.pdf')
REPO = inf.REPO
e = inf.e


def git(*args):
    return subprocess.run(['git', '-c', 'core.quotepath=off', *args], cwd=RAIZ, capture_output=True,
                          text=True, encoding='utf-8', check=True).stdout.strip()


# Commit de develop del que se copian los documentos (en una rama, el de origin/develop).
try:
    BASE = git('rev-parse', '--short', 'origin/develop')
except subprocess.CalledProcessError:
    BASE = git('rev-parse', '--short', 'HEAD')
SHA = BASE
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre',
         'noviembre', 'diciembre']
HOY = datetime.date.today()
FECHA = f'{HOY.day} de {MESES[HOY.month - 1]} de {HOY.year}'


# ---------------------------------------------------------------------------
# Markdown → HTML
# ---------------------------------------------------------------------------
def leer(ruta):
    with open(os.path.join(RAIZ, ruta), encoding='utf-8') as f:
        return f.read().replace('\r\n', '\n')


def preparar(md):
    """Ajusta el markdown de GitHub a Python-Markdown:
    - línea en blanco antes de listas y tablas, y sangría de 4 espacios en las listas anidadas;
    - bloques de código con sangría (dentro de una lista): se les quita la sangría, porque si no salen en una línea;
    - «#83» al inicio de una línea no es un título en GitHub: se escapa el «#»;
    - tachado (~~texto~~) y casillas de tareas ([ ] y [x])."""
    salida, en_codigo, anterior, sangria = [], False, '', 0
    for linea in md.split('\n'):
        if linea.lstrip().startswith('```'):
            if not en_codigo:
                sangria = len(linea) - len(linea.lstrip())
                if sangria and anterior.strip():
                    salida.append('')
            linea = linea[sangria:] if linea[:sangria].strip() == '' else linea.lstrip()
            en_codigo = not en_codigo
            salida.append(linea)
            anterior = linea
            if not en_codigo:
                sangria = 0
            continue
        if en_codigo:
            if sangria and linea[:sangria].strip() == '':
                linea = linea[sangria:]
        else:
            linea = re.sub(r'^(\s*(?:(?:[-*+]|\d+\.)\s+)?)#(?=\d)', lambda m: m.group(1) + '\\#', linea)
            linea = re.sub(r'~~(.+?)~~', r'<del>\1</del>', linea)
            linea = re.sub(r'^(\s*[-*+]\s+)\[ \]\s', lambda m: m.group(1) + '☐ ', linea)
            linea = re.sub(r'^(\s*[-*+]\s+)\[[xX]\]\s', lambda m: m.group(1) + '☑ ', linea)
            m = re.match(r'^( +)(?=([-*+]|\d+\.) |\S)', linea)
            if m and anterior.strip() and len(m.group(1)) < 8:
                linea = ' ' * (len(m.group(1)) * 2) + linea[len(m.group(1)):]
            empieza_bloque = re.match(r'^(\s*([-*+]|\d+\.) |\|)', linea)
            anterior_bloque = re.match(r'^(\s*([-*+]|\d+\.) |\||\s)', anterior) or not anterior.strip()
            if empieza_bloque and not anterior_bloque:
                salida.append('')
        salida.append(linea)
        anterior = linea
    return '\n'.join(salida)


def enlace_absoluto(destino, ruta_doc):
    if re.match(r'^(https?:|mailto:|data:)', destino):
        return destino
    if destino.startswith('#'):
        return f'{REPO}/blob/develop/{quote(ruta_doc)}{destino}'
    base, _, ancla = destino.partition('#')
    ruta = os.path.normpath(os.path.join(os.path.dirname(ruta_doc), unquote(base))).replace('\\', '/')
    tipo = 'tree' if os.path.isdir(os.path.join(RAIZ, ruta)) else 'blob'
    return f'{REPO}/{tipo}/develop/{quote(ruta)}' + (f'#{ancla}' if ancla else '')


def md_a_html(md, ruta_doc, subir=2):
    # lazy_ol=False: una lista numerada que sigue después de un bloque de código conserva su número.
    h = markdown.markdown(preparar(md), extensions=['tables', 'fenced_code', 'sane_lists'], lazy_ol=False)
    h = re.sub(r'href="([^"]+)"', lambda m: f'href="{enlace_absoluto(m.group(1), ruta_doc)}"', h)
    # Un diagrama de izquierda a derecha (flowchart LR) queda muy ancho y con letra diminuta en la hoja:
    # en el PDF se dibuja de arriba abajo, con los mismos nodos y flechas.
    def mermaid(m):
        codigo = m.group(1)
        if codigo.lstrip().startswith('flowchart LR'):
            codigo = codigo.replace('flowchart LR', 'flowchart TB', 1)
            return ('<p class="nota">En el PDF este diagrama se dibuja de arriba abajo para que ocupe mejor la hoja; '
                    'tiene los mismos elementos y flechas que en el archivo. La letra es pequeña: en pantalla se puede '
                    'ampliar sin perder nitidez, y el original está en el archivo enlazado arriba.</p>'
                    f'<div class="mermaid grande">{codigo}</div>')
        return f'<div class="mermaid">{codigo}</div>'
    h = re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>', mermaid, h, flags=re.S)
    h = re.sub(r'<(/?)h([1-6])', lambda m: f'<{m.group(1)}h{min(6, int(m.group(2)) + subir)}', h)
    return h


def partes(md):
    """Divide un markdown en (título, preámbulo, [(encabezado ##, texto)])."""
    titulo = ''
    m = re.match(r'#\s+(.+)\n', md)
    if m:
        titulo, md = m.group(1).strip(), md[m.end():]
    trozos = re.split(r'(?m)^(?=## )', md)
    pre = trozos[0] if not trozos[0].startswith('## ') else ''
    secciones = [(t.split('\n', 1)[0][3:].strip(), t) for t in trozos if t.startswith('## ')]
    return titulo, pre, secciones


# ---------------------------------------------------------------------------
# Documentos de cada ítem
# ---------------------------------------------------------------------------
DOCS = []          # (id, número de ítem o anexo, título, ruta, html)
TOC = []           # (id, nivel, texto)


def doc_md(ruta, solo=None, titulo=None, nota='', preambulo=False):
    """Documento markdown completo, o solo las secciones ## cuyos títulos empiezan por algo de `solo`
    (con `preambulo`, también el texto que va antes de la primera sección)."""
    t, pre, secciones = partes(leer(ruta))
    if solo:
        elegidas = [txt for enc, txt in secciones if any(enc.startswith(s) for s in solo)]
        assert len(elegidas) == len(solo), (ruta, solo, [enc for enc, _ in secciones])
        cuerpo = (pre if preambulo else '') + '\n'.join(elegidas)
    else:
        cuerpo = pre + '\n'.join(txt for _, txt in secciones)
    return (titulo or t or os.path.basename(ruta)), ruta, (f'<p class="nota">{nota}</p>' if nota else '') + md_a_html(cuerpo, ruta)


def doc_txt(ruta, titulo):
    return titulo, ruta, f'<pre class="salida">{e(leer(ruta))}</pre>'


def doc_html(titulo, ruta, html):
    return titulo, ruta, html


def coleccion_postman(ruta):
    """La colección Postman completa en forma legible: cada petición con su método, URL, encabezados,
    cuerpo y el script de pruebas, sin dejar nada del archivo por fuera."""
    c = json.loads(leer(ruta))
    partes_html = [f'<p><b>{e(c["info"].get("name", ""))}</b></p>']
    if c['info'].get('description'):
        partes_html.append(md_a_html(c['info']['description'], ruta, subir=3))
    for v in c.get('variable', []):
        partes_html.append(f'<p>Variable de la colección: <code>{e(v.get("key", ""))}</code> = '
                           f'<code>{e(str(v.get("value", "")))}</code></p>')
    total = [0]

    def peticion(it):
        total[0] += 1
        r = it['request']
        url = r['url']['raw'] if isinstance(r.get('url'), dict) else r.get('url', '')
        h = [f'<h5>{e(it["name"])}</h5>', f'<p><code>{e(r.get("method", ""))} {e(url)}</code></p>']
        if r.get('description'):
            h.append(f'<p>{e(r["description"])}</p>')
        for cab in r.get('header', []):
            h.append(f'<p class="pie-izq">Encabezado: <code>{e(cab.get("key", ""))}: {e(cab.get("value", ""))}</code></p>')
        if r.get('body', {}).get('raw'):
            h.append(f'<p class="pie-izq">Cuerpo:</p><pre class="salida">{e(r["body"]["raw"])}</pre>')
        for ev in it.get('event', []):
            codigo = '\n'.join(ev.get('script', {}).get('exec', []))
            nombre = 'Pruebas' if ev.get('listen') == 'test' else 'Antes de la petición'
            h.append(f'<p class="pie-izq">{nombre}:</p><pre class="salida">{e(codigo)}</pre>')
        return ''.join(h)

    def recorrer(items):
        for it in items:
            if 'item' in it:
                partes_html.append(f'<h4>{e(it["name"])}</h4>')
                if it.get('description'):
                    partes_html.append(f'<p>{e(it["description"])}</p>')
                recorrer(it['item'])
            else:
                partes_html.append(peticion(it))
    recorrer(c['item'])
    intro = (f'<p>El archivo es JSON; aquí va completo en forma legible: las {total[0]} peticiones, cada una con su '
             f'método, URL, encabezados, cuerpo y el script de pruebas.</p>')
    return 'Colección Postman: las peticiones y sus pruebas', ruta, intro + ''.join(partes_html)


def doc_codigo(ruta, titulo):
    return titulo, ruta, f'<pre class="salida">{e(leer(ruta))}</pre>'


def defectos_github():
    try:
        datos = json.loads(subprocess.run(
            ['gh', 'issue', 'list', '--repo', 'Luis140721/Proyecto_Fitloyalty', '--label', 'bug', '--state', 'all',
             '--limit', '100', '--json', 'number,title,state,labels'], capture_output=True, text=True,
            encoding='utf-8', check=True, timeout=60).stdout)
    except Exception as err:  # sin gh o sin red
        return f'<p class="nota">No se pudo consultar GitHub al generar este documento ({e(type(err).__name__)}).</p>'
    filas = []
    for d in sorted(datos, key=lambda x: x['number']):
        etiquetas = [l['name'] for l in d['labels']]
        sev = ', '.join(x.split(': ', 1)[1] for x in etiquetas if x.startswith('severidad: ')) or '—'
        est = ', '.join(x.split(': ', 1)[1] for x in etiquetas if x.startswith('estado: ')) or '—'
        filas.append([inf.issue(d['number']), e(d['title']), sev, est, 'abierto' if d['state'] == 'OPEN' else 'cerrado'])
    return (f'<p>Issues de GitHub con la etiqueta <code>bug</code>, consultados el {FECHA} '
            f'(<a href="{REPO}/issues?q=label%3Abug">lista en GitHub</a>). Son {len(filas)}.</p>'
            + inf.tabla(['Issue', 'Título', 'Severidad', 'Estado del defecto', 'Abierto o cerrado'], filas))


def operaciones_openapi():
    ruta = 'Documentación/arquitectura-y-api/openapi.json'
    spec = json.loads(leer(ruta))
    filas = []
    for p, ops in spec.get('paths', {}).items():
        for metodo, op in ops.items():
            if metodo.lower() in ('get', 'post', 'put', 'patch', 'delete'):
                filas.append([f'<code>{metodo.upper()}</code>', f'<code>{e(p)}</code>', e(op.get('summary', ''))])
    return ('Especificación OpenAPI: las operaciones', ruta,
            f'<p>Lista completa de las {len(filas)} operaciones de <code>openapi.json</code>, en el orden del archivo. '
            f'La prueba <code>backend/tests/openapi-rutas.test.js</code> falla si el código y esta especificación '
            f'dejan de coincidir.</p>' + inf.tabla(['Método', 'Ruta', 'Qué hace'], filas, 'openapi'))


def historial_commits():
    lineas = git('log', '--no-merges', '--date=short', '--format=%h %ad %s', BASE).split('\n')
    return (f'<p>Todos los commits de <code>develop</code> sin contar los de fusión ({len(lineas)}), del más nuevo '
            f'al más antiguo, al {FECHA} (commit <code>{BASE}</code>). Muestran el tipo de cada cambio: '
            f'<code>feat</code> construye, <code>fix</code> corrige, <code>test</code> agrega pruebas y '
            f'<code>docs</code> documenta.</p>'
            f'<p class="nota">El informe de cierre dice 697 commits porque los contó antes, con <code>develop</code> en '
            f'<code>4954de1</code> (PR #146). Los que vinieron después son los PR #148 a #154, un commit '
            f'cada uno: del #148 al #153 de documentación y el #154 de pruebas.</p>'
            f'<pre class="salida commits">{e(chr(10).join(lineas))}</pre>')


TITULOS = {
    1: 'Visión de cierre T6 → T7', 2: 'Retrospectivas con reflexión sobre las pruebas',
    3: 'Cada módulo del backend con su responsabilidad', 4: 'Validación, JWT e instalación desde cero',
    5: 'Diagrama de arquitectura y demo de punta a punta', 6: 'Componente IoT (bonificación)',
    7: 'Plan de pruebas', 8: 'Matriz de casos de prueba', 9: 'Pruebas unitarias y colección Postman',
    10: 'Reporte de ejecución y defectos registrados', 11: 'Ciclos detectar → corregir → verificar',
    12: 'README con sección de pruebas y API documentada', 13: 'Commits que separan construir de corregir',
    14: 'Linter sin errores críticos', 15: 'Comparación de los 4 backends y deuda técnica',
}
R = 'Documentación/pruebas/resultados-de-ejecucion/'
ITEM_DOCS = {
    1: [doc_md('Documentación/cierre-t6/vision-cierre-t6-t7.md')],
    2: [doc_md('Documentación/cierre-t6/retrospectivas.md')],
    3: [doc_md('Documentación/cierre-t6/deuda-tecnica.md', ['4.', '5.'],
               titulo='Deuda técnica: secciones 4 y 5 (los 4 backends y cada módulo con su responsabilidad)',
               nota='Las secciones 1 a 3 del mismo documento, la deuda técnica priorizada, están en el ítem 15.')],
    4: [doc_md('README.md', ['Arranque rápido con Docker', 'Arranque sin Docker', 'Variables de entorno'],
               titulo='README: arranque e instalación desde cero'),
        doc_md('Documentación/evidencias/rqnf-08-portabilidad.md'),
        doc_codigo('.env.example', 'Variables de ejemplo para Docker (.env.example de la raíz)'),
        doc_codigo('backend/.env.example', 'Variables de ejemplo del backend (backend/.env.example)'),
        doc_codigo('backend/tests/env-example.test.js',
                   'Prueba que mantiene completa la plantilla del backend (env-example.test.js)')],
    5: [doc_md('Documentación/arquitectura-y-api/arquitectura.md')],
    6: [doc_html('No aplica', 'Documentación/Informe de Cierre T6 FitLoyalty.pdf',
                 '<p>El proyecto no incorpora un componente IoT. El lector de códigos QR de la recepción funciona como '
                 'un teclado: escribe el código y pulsa Enter, así que no envía datos por un protocolo de comunicación '
                 'propio. Por eso el ítem 6, que es una bonificación, no aplica. Así lo dice también el informe de cierre '
                 '(ítem 6 y tabla «Datos del proyecto»).</p>')],
    7: [doc_md('Documentación/pruebas/plan-de-pruebas.md'),
        doc_md('Documentación/pruebas/plan-pruebas-bootcamp.md')],
    8: [doc_md('Documentación/pruebas/matriz-casos-prueba.md')],
    9: [doc_md('Documentación/pruebas/postman/README.md'),
        coleccion_postman('Documentación/pruebas/postman/FitLoyalty.postman_collection.json'),
        doc_codigo('Documentación/pruebas/postman/iniciar-api-pruebas.cjs',
                   'Script que levanta la API de pruebas para Newman (iniciar-api-pruebas.cjs)'),
        doc_txt(R + 'cobertura-linea-base-backend.txt', 'Cobertura del backend: línea base (semana 1)'),
        doc_txt(R + 'cobertura-linea-base-frontend.txt', 'Cobertura del panel: línea base (semana 1)'),
        doc_txt(R + 'cobertura-backend-2026-11-22.txt', 'Cobertura del backend, 22 de noviembre de 2026'),
        doc_txt(R + 'cobertura-backend-2026-11-23.txt', 'Cobertura del backend, 23 de noviembre de 2026'),
        doc_txt(R + 'cobertura-frontend-2026-11-22.txt', 'Cobertura del panel, 22 de noviembre de 2026'),
        doc_txt(R + 'cobertura-frontend-2026-11-23.txt', 'Cobertura del panel, 23 de noviembre de 2026'),
        doc_txt(R + 'newman-develop-2026-11-22.txt', 'Colección Postman con Newman, 22 de noviembre de 2026'),
        doc_txt(R + 'newman-develop-2026-11-23.txt', 'Colección Postman con Newman, 23 de noviembre de 2026')],
    10: [doc_md('Documentación/pruebas/reporte-ejecucion-2026-11-22.md'),
         doc_html('Defectos registrados en GitHub Issues', 'GitHub Issues', defectos_github())],
    11: [doc_md('Documentación/pruebas/defectos.md')],
    12: [doc_md('README.md', ['Pruebas'], titulo='README: sección Pruebas'),
         doc_md('Documentación/arquitectura-y-api/rutas-de-la-api.md'),
         operaciones_openapi()],
    13: [doc_md('CONTRIBUTING.md'),
         doc_html('Historial de commits', 'git log develop',
                  '<p>El historial completo de commits está en el <b>Anexo B</b>, al final de este documento.</p>')],
    14: [doc_md('Documentación/evidencias/t6-linter.md'),
         doc_txt(R + 'regresion-pruebas-octubre-2026-12-01.txt',
                 'Las pruebas del backend de octubre contra el código del 1 de diciembre de 2026')],
    15: [doc_md('Documentación/cierre-t6/deuda-tecnica.md', ['1.', '2.', '3.'], preambulo=True,
                titulo='Deuda técnica: encabezado y secciones 1 a 3 (criterio, deuda priorizada y deuda pagada)',
                nota='Las secciones 4 y 5 del mismo documento, la reflexión comparativa de los 4 backends y los módulos del backend, están en el ítem 3.')],
}
ANEXOS = [('A', 'Pruebas de humo en producción del 30 de noviembre y del 1 de diciembre de 2026',
           [doc_md('Documentación/evidencias/prueba-humo-2026-11-30.md')]),
          ('B', 'Historial completo de commits de develop',
           [doc_html('Commits de develop', 'git log develop', historial_commits())])]


# ---------------------------------------------------------------------------
# Página
# ---------------------------------------------------------------------------
CSS = inf.CSS.replace('FitLoyalty · Informe de cierre T6', 'FitLoyalty · Documentos de la Lista de Chequeo T6') + """
h2.doc { font-size: 13pt; margin: .8cm 0 .1cm; color: #1d1d1d; break-after: avoid; }
h2.doc .num { color: #39a900; margin-right: .2cm; }
p.ruta { font-size: 9pt; color: #555; margin: 0 0 .35cm; border-bottom: 1px solid #e3e7ea; padding-bottom: .15cm; }
h3 { font-size: 12pt; } h4 { text-transform: none; letter-spacing: 0; font-size: 11pt; }
h5 { font-size: 10.5pt; margin: .3cm 0 .1cm; break-after: avoid; } h6 { font-size: 10pt; margin: .25cm 0 .1cm; }
pre { font: 8.3pt/1.35 Consolas, monospace; background: #f6f8fa; border: 1px solid #e3e7ea; border-radius: 4px;
      padding: .2cm .25cm; white-space: pre-wrap; word-break: break-word; }
pre code { background: none; padding: 0; font-size: inherit; }
pre.commits { font-size: 7.4pt; line-height: 1.3; }
blockquote { margin: .2cm 0 .3cm; padding: .1cm .35cm; border-left: 3px solid #cfd5da; color: #333; }
.mermaid { text-align: center; margin: .3cm 0; break-inside: avoid; }
.mermaid svg { max-width: 100%; height: auto; }
.criterio { background: #f6f8fa; padding: .25cm .35cm; border-radius: 4px; margin-bottom: .2cm; }
.eyebrow { font-size: 9pt; color: #39a900; font-weight: bold; letter-spacing: .05em; margin-bottom: .05cm; }
h1.it { margin-top: 0; }
h2.toc { break-before: page; }
.mermaid.grande { break-inside: avoid; }
.mermaid.grande svg { max-height: 23cm; }
table.openapi td:nth-child(1) { white-space: nowrap; width: 1.6cm; }
.pie-izq { font-size: 9pt; color: #555; margin: .1cm 0; }
del { color: #777; }
"""

INTRO = f"""
<p>Este documento reúne, <b>sin resumir</b>, el texto completo de cada documento con el que FitLoyalty cumple la
Lista de Chequeo T6 (Cierre de Construcción del Software). Está ordenado por los 15 ítems de la lista. Para cada
ítem aparece primero lo que pide la lista, con su texto oficial, y después los documentos completos que lo cumplen.</p>
<p>El <a href="{REPO}/blob/develop/{quote('Documentación/Informe de Cierre T6 FitLoyalty.pdf')}">Informe de Cierre
T6</a> es el resumen: dice qué hicimos en cada ítem, dónde se comprueba y el resultado. Este documento es el
respaldo: los documentos originales tal como están en el repositorio.</p>
<p>El texto se copió de la rama <code>develop</code> el {FECHA} (commit <code>{SHA}</code>). Los enlaces llevan a
cada archivo en GitHub. Lo que en los documentos aparece como ruta, por ejemplo
<code>Documentación/pruebas/defectos.md</code>, es la ubicación del archivo en el repositorio.</p>
<p>Dos archivos son para máquinas, no para leer, y van en forma legible sin quitarles contenido. La colección
Postman (JSON) aparece petición por petición, con su script de pruebas. La especificación OpenAPI aparece como la
lista de sus operaciones; el archivo completo está en el enlace.</p>
"""


def construir(paginas=None):
    paginas = paginas or {}
    toc, cuerpo = [], []

    def entrada(sid, texto, sub=False):
        clase = ' class="sub"' if sub else ''
        toc.append(f'<li{clase}><span class="t">{e(texto)}</span><span class="dots"></span>'
                   f'<span class="p">{paginas.get(sid, "")}</span></li>')

    entrada('intro', 'Cómo leer este documento')
    cuerpo.append(f'<h1 id="intro" class="nueva">Cómo leer este documento</h1>{INTRO}')
    for n, dim, criterio, estado, _ in inf.ITEMS:
        sid = f'item{n}'
        entrada(sid, f'Ítem {n} · {TITULOS[n]}')
        cuerpo.append(f'<h1 id="{sid}" class="nueva it"><span class="num">Ítem {n}</span> · {e(TITULOS[n])} '
                      f'{inf.chip(estado)}</h1>'
                      f'<p class="eyebrow">{e(dim)}</p>'
                      f'<p class="criterio"><b>Qué pide la lista:</b> «{e(criterio)}»</p>')
        for k, (titulo, ruta, html) in enumerate(ITEM_DOCS[n], 1):
            did = f'item{n}-{k}'
            entrada(did, f'{n}.{k} {titulo}', sub=True)
            enlace = (f'<a href="{REPO}/blob/develop/{quote(ruta)}">{e(ruta)}</a>'
                      if os.path.exists(os.path.join(RAIZ, ruta)) else e(ruta))
            cuerpo.append(f'<h2 class="doc" id="{did}"><span class="num">{n}.{k}</span>{e(titulo)}</h2>'
                          f'<p class="ruta">Archivo: {enlace}</p>{html}')
    for letra, titulo_anexo, docs in ANEXOS:
        sid = f'anexo{letra}'
        entrada(sid, f'Anexo {letra} · {titulo_anexo}')
        cuerpo.append(f'<h1 id="{sid}" class="nueva"><span class="num">Anexo {letra}</span> · {e(titulo_anexo)}</h1>')
        for titulo, ruta, html in docs:
            enlace = (f'<a href="{REPO}/blob/develop/{quote(ruta)}">{e(ruta)}</a>'
                      if os.path.exists(os.path.join(RAIZ, ruta)) else e(ruta))
            cuerpo.append(f'<p class="ruta">Archivo: {enlace}</p>{html}')

    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>Documentos de la Lista de Chequeo T6 — FitLoyalty</title>
<meta name="author" content="Luis Fernando Sánchez Loaiza, Santiago Salamanca Narváez, Daniel Felipe Torres">
<style>{CSS}</style>
<script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script>
<script>mermaid.initialize({{ startOnLoad: true, theme: 'neutral', securityLevel: 'strict',
  flowchart: {{ useMaxWidth: true }}, sequence: {{ useMaxWidth: true }} }});</script>
</head><body>
<div class="portada">
  <div class="doc">DOCUMENTOS DE LA LISTA DE CHEQUEO T6</div>
  <div class="nombre">FitLoyalty</div>
  <div class="linea"></div>
  <div class="sub">Sistema de Gestión y Fidelización para Gimnasios</div>
  <div class="que">Texto completo de cada documento con el que se cumple la Lista de Chequeo T6 — Cierre de
  Construcción del Software, ítem por ítem</div>
  <div class="autores"><b>Autores:</b><br>Luis Fernando Sánchez Loaiza<br>Santiago Salamanca Narváez<br>Daniel Felipe Torres</div>
  <div class="inst">Servicio Nacional de Aprendizaje SENA<br>Análisis y Desarrollo de Software · Ficha 3228973 A<br>Bogotá D.C., {MESES[HOY.month - 1]} de {HOY.year}</div>
</div>
<h2 class="toc">TABLA DE CONTENIDO</h2>
<ul class="toc">{''.join(toc)}</ul>
{''.join(cuerpo)}
</body></html>"""


def a_pdf(html_txt, pdf):
    with open(HTML_SALIDA, 'w', encoding='utf-8', newline='\n') as f:
        f.write(html_txt)
    url = 'file:///' + HTML_SALIDA.replace('\\', '/')
    subprocess.run([inf.navegador(), '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=20000', '--run-all-compositor-stages-before-draw',
                    f'--print-to-pdf={pdf}', url], check=True, capture_output=True, timeout=300)


def normal(t):
    return re.sub(r'\s+', ' ', t)


def ubicar(pdf):
    from pypdf import PdfReader
    textos = [normal(p.extract_text() or '') for p in PdfReader(pdf).pages]
    inicio = next(i for i, t in enumerate(textos) if i > 0 and 'Este documento reúne' in t)
    claves = {'intro': 'Cómo leer este documento'}
    for n, *_ in inf.ITEMS:
        claves[f'item{n}'] = f'Ítem {n} · {TITULOS[n]}'[:40]
        for k, (titulo, _, _) in enumerate(ITEM_DOCS[n], 1):
            claves[f'item{n}-{k}'] = normal(f'{n}.{k}{titulo}')[:30]
    for letra, titulo_anexo, _ in ANEXOS:
        claves[f'anexo{letra}'] = f'Anexo {letra} · {titulo_anexo}'[:40]
    res = {}
    for sid, clave in claves.items():
        c = normal(clave)
        for i in range(inicio, len(textos)):
            if c in textos[i] or c.replace(' ', '') in textos[i].replace(' ', ''):
                res[sid] = i + 1
                break
    return res, [s for s in claves if s not in res], len(textos)


if __name__ == '__main__':
    a_pdf(construir(), PDF_SALIDA)
    pags, faltan, total = ubicar(PDF_SALIDA)
    a_pdf(construir(pags), PDF_SALIDA)
    pags2, faltan2, total2 = ubicar(PDF_SALIDA)
    print('PDF:', PDF_SALIDA)
    print('Páginas:', total2, '| sin ubicar:', faltan2, '| cambian al numerar:', [s for s in pags if pags.get(s) != pags2.get(s)])
