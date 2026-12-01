# -*- coding: utf-8 -*-
"""
Genera el «Informe de cierre T6» de FitLoyalty en PDF.

Uso (desde la raíz del repositorio):
    python Documentación/entrega-t6/informe.py

Escribe Documentación/entrega-t6/informe-cierre-t6.html y lo convierte a PDF con
Microsoft Edge o Google Chrome en modo sin ventana. Corre dos veces: la
primera para saber en qué página queda cada sección y la segunda para
escribir esos números en la tabla de contenido.

Todas las cifras salen de archivos del repositorio; la tabla «Fuentes» al
final dice de cuál.
"""
import html
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
HTML_SALIDA = os.path.join(AQUI, 'informe-cierre-t6.html')
PDF_SALIDA = os.path.join(RAIZ, 'Documentación', 'Informe de Cierre T6 FitLoyalty.pdf')

REPO = 'https://github.com/Luis140721/Proyecto_Fitloyalty'
ARCH = REPO + '/blob/develop/'
CARP = REPO + '/tree/develop/'

# Estado de la release 5 al generar el PDF. Se cambia y se vuelve a generar.
RELEASE_5 = os.environ.get('RELEASE_5', 'publicada el 1 de diciembre de 2026 con el PR #147')
RELEASES = int(os.environ.get('RELEASES', '5'))
RELEASES_TXT = os.environ.get('RELEASES_TXT', 'cinco releases, la última el 1 de diciembre de 2026')


def e(t):
    return html.escape(t, quote=False)


def arch(ruta, texto=None):
    return f'<a href="{ARCH}{ruta}">{e(texto or ruta)}</a>'


def carp(ruta, texto=None):
    return f'<a href="{CARP}{ruta}">{e(texto or ruta)}</a>'


def pr(n):
    return f'<a href="{REPO}/pull/{n}">PR #{n}</a>'


def issue(n):
    return f'<a href="{REPO}/issues/{n}">#{n}</a>'


ESTADO = {
    'ok': ('Entregado', 'ok'),
    'acl': ('Entregado con aclaración', 'acl'),
    'na': ('No aplica', 'na'),
}


def chip(clave):
    t, c = ESTADO[clave]
    return f'<span class="chip chip-{c}">{t}</span>'


# ---------------------------------------------------------------------------
# Los 15 ítems de la lista de chequeo T6 (texto oficial de ergrato-dev)
# ---------------------------------------------------------------------------
ITEMS = [
    # (número, dimensión, criterio oficial, estado, evidencia corta)
    (1, 'D1', 'Visión de cierre documentada: qué queda terminado en T6 y qué se lleva a T7, de forma honesta.', 'ok', 'Documentación/cierre-t6/vision-cierre-t6-t7.md'),
    (2, 'D1', '≥2 sprints con retrospectiva que incluya reflexión explícita sobre el proceso de pruebas.', 'ok', 'Documentación/cierre-t6/retrospectivas.md'),
    (3, 'D2', '(FINAL) 4.° backend arranca sin errores; responsabilidad diferenciada justificada frente a los backends anteriores.', 'ok', 'Documentación/cierre-t6/deuda-tecnica.md, secciones 4 y 5'),
    (4, 'D2', '(FINAL) Validación de datos de entrada + JWT funcional; instalable desde cero (.env.example).', 'ok', 'README.md y Documentación/evidencias/rqnf-08-portabilidad.md'),
    (5, 'D2', 'Diagrama de arquitectura actualizado; demo end-to-end del sistema completo.', 'ok', 'Documentación/arquitectura-y-api/arquitectura.md'),
    (6, 'D2*', 'Bonificación — IoT: prototipo funcional, datos llegan al sistema y protocolo de comunicación explicado.', 'na', 'Sin componente IoT'),
    (7, 'D3', 'Plan de pruebas (alcance, niveles, ambiente de prueba separado del de desarrollo).', 'ok', 'Documentación/pruebas/plan-de-pruebas.md'),
    (8, 'D3', 'Matriz de ≥20 casos de prueba (positivos y negativos) con datos, pasos y resultado esperado/obtenido.', 'ok', 'Documentación/pruebas/matriz-casos-prueba.md'),
    (9, 'D3', 'Pruebas unitarias automatizadas (≥50 % cobertura del módulo crítico) + colección Postman con tests.', 'ok', 'Documentación/pruebas/resultados-de-ejecucion/ y Documentación/pruebas/postman/'),
    (10, 'D3', 'Reporte de ejecución + defectos registrados en sistema de seguimiento con severidad y estado.', 'ok', 'Documentación/pruebas/reporte-ejecucion-2026-11-22.md y GitHub Issues'),
    (11, 'D3', '≥2 defectos con ciclo detectar → corregir → verificar demostrado (caso, commit y re-ejecución).', 'ok', 'Documentación/pruebas/defectos.md'),
    (12, 'D4', 'README actualizado con sección de pruebas; API del 4.° backend documentada.', 'ok', 'README.md#pruebas, Documentación/arquitectura-y-api/'),
    (13, 'D4', 'Commits distinguen construcción de corrección de defectos (idealmente referencian el issue).', 'ok', 'Historial de develop y CONTRIBUTING.md'),
    (14, 'D5', 'Linter (PEP8/ESLint u otro) sin errores críticos; sin regresiones respecto a T5.', 'ok', 'Documentación/evidencias/t6-linter.md'),
    (15, 'D5', 'Reflexión comparativa de los 4 backends del programa; deuda técnica documentada y priorizada.', 'ok', 'Documentación/cierre-t6/deuda-tecnica.md'),
]
CRITERIO = {n: c for n, _, c, _, _ in ITEMS}


def item(n, titulo, pide_extra, hicimos, comprobar, resultado):
    """Bloque de un ítem: qué pide, qué hicimos, cómo se comprueba y resultado."""
    estado = next(est for num, _, _, est, _ in ITEMS if num == n)
    partes = [f'<section class="item" id="item-{n}">',
              f'<h3><span class="num">Ítem {n}</span> {e(titulo)} {chip(estado)}</h3>',
              f'<p class="pide"><b>Qué pide la lista:</b> «{e(CRITERIO[n])}»{(" " + pide_extra) if pide_extra else ""}</p>',
              '<h4>Qué hicimos</h4>', hicimos]
    if comprobar:
        partes += ['<h4>Dónde se comprueba</h4>', '<ul class="evid">' + ''.join(f'<li>{c}</li>' for c in comprobar) + '</ul>']
    if resultado:
        partes += [f'<p class="resultado"><b>Resultado:</b> {resultado}</p>']
    partes.append('</section>')
    return '\n'.join(partes)


def ul(*xs):
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'


def tabla(cabeza, filas, clase=''):
    t = [f'<table class="{clase}"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in cabeza) + '</tr></thead><tbody>']
    for f in filas:
        t.append('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>')
    t.append('</tbody></table>')
    return ''.join(t)


# ---------------------------------------------------------------------------
# Contenido
# ---------------------------------------------------------------------------
SECCIONES = []  # (id, número, título, html)


NUEVA_PAGINA = {'intro', 'resumen', 'd1', 'd2', 'd3', 'd4', 'd5', 'humo', 't7'}


def seccion(sid, num, titulo, cuerpo):
    SECCIONES.append((sid, num, titulo, cuerpo))


seccion('intro', '1', 'Introducción', f"""
<p>Este informe presenta el cierre del trimestre 6 (T6) del proyecto <b>FitLoyalty</b>. Recorre, uno por uno, los quince ítems de la
<a href="https://github.com/ergrato-dev/checklist-proyectos-adso/blob/HEAD/listas-de-chequeo/listas-oferta-abierta/t6/6t-lista-de-chequeo-oa.md">Lista de Chequeo T6 — Cierre de Construcción del Software</a>
y muestra, para cada uno, qué se hizo y en qué archivo del repositorio está la prueba.</p>
<p>Cada ítem tiene la misma estructura:</p>
{ul('<b>Qué pide la lista:</b> el texto oficial del ítem.',
    '<b>Qué hicimos:</b> lo que el equipo construyó o documentó, explicado en palabras sencillas.',
    '<b>Dónde se comprueba:</b> el archivo, el PR o el issue de GitHub donde se puede revisar. Todos los enlaces llevan a la rama <code>develop</code> del repositorio.',
    '<b>Resultado:</b> la cifra o el hecho que resume el ítem.')}
<p>Al final hay una sección con las pruebas hechas en producción el 30 de noviembre y el 1 de diciembre de 2026, lo que pasa al trimestre 7 (T7), un glosario con los términos técnicos y la tabla de fuentes de cada cifra.</p>
<div class="nota"><b>Sobre el estado de cada ítem.</b> «Entregado» quiere decir que el artefacto existe y se puede revisar en el repositorio.
«No aplica» quiere decir que el ítem no corresponde a este proyecto (ítem 6, el componente IoT).
La calificación la pone el jurado.</div>
""")

seccion('datos', '2', 'Datos del proyecto', tabla(['Campo', 'Valor'], [
    ['Programa', 'Tecnología en Análisis y Desarrollo de Software (ADSO), SENA'],
    ['Ficha', '3228973 A'],
    ['Equipo', 'Luis Fernando Sánchez Loaiza · Santiago Salamanca Narváez · Daniel Felipe Torres'],
    ['Producto', 'FitLoyalty, sistema de gestión y fidelización para gimnasios pequeños (modelo SaaS: cada gimnasio crea su cuenta y ve solo sus datos)'],
    ['Stack completo', 'API: Node.js + Express 4 + PostgreSQL (Neon en producción) · Panel web: React + Vite · App del miembro: Flutter (Android) · Pruebas: Jest, Supertest, Vitest, Playwright, Postman/Newman · Calidad: ESLint · Integración continua: GitHub Actions · Despliegue: Render (API), Vercel (panel), Docker para instalación local'],
    ['Repositorio', f'<a href="{REPO}">{REPO}</a>'],
    ['En producción', 'Panel: <a href="https://fitloyalty-zeta.vercel.app">https://fitloyalty-zeta.vercel.app</a> · API: <a href="https://fitloyalty-api.onrender.com/api/health">https://fitloyalty-api.onrender.com</a>'],
    ['¿Incorpora componente IoT?', 'No'],
    ['Requisitos implementados', '40 de 40 (22 funcionales y 18 no funcionales): 100 %'],
    ['Sustentación', 'Martes 1 de diciembre de 2026'],
], 'datos'))

DIAGRAMA = """
<div class="diagrama">
  <div class="fila">
    <div class="caja"><b>Panel web</b><br>React + Vite<br><small>Vercel · lo usan el dueño y recepción</small></div>
    <div class="flecha">→</div>
    <div class="caja central"><b>API (backend)</b><br>Node.js + Express<br><small>Render · un solo servicio dividido en módulos</small></div>
    <div class="flecha">→</div>
    <div class="caja"><b>Base de datos</b><br>PostgreSQL<br><small>Neon · 22 migraciones</small></div>
  </div>
  <div class="fila">
    <div class="caja"><b>App del miembro</b><br>Flutter (Android)<br><small>QR que cambia cada 30 s, plan, retos</small></div>
    <div class="flecha">↗</div>
    <div class="caja"><b>GitHub Actions</b><br><small>6 revisiones automáticas en cada PR</small></div>
    <div class="flecha"> </div>
    <div class="caja"><b>UptimeRobot</b><br><small>revisa /api/healthz cada 5 minutos</small></div>
  </div>
</div>
<p class="pie">Figura 1. Partes de FitLoyalty y cómo se conectan. El diagrama completo, con los ambientes y los flujos, está en
""" + arch('Documentación/arquitectura-y-api/arquitectura.md') + '.</p>'

seccion('producto', '3', 'Qué es FitLoyalty y cómo está construido', f"""
<p>FitLoyalty ayuda a un gimnasio pequeño a llevar a sus miembros, sus planes y sus pagos, a registrar cada ingreso con un código QR
y a saber a tiempo quién está por vencer o dejó de venir. Con eso el gimnasio puede avisar, motivar con retos y enviar campañas,
respetando la Ley 2300 de 2023 sobre mensajes comerciales.</p>
{DIAGRAMA}
<p>Tiene tres partes que se usan en el día a día:</p>
{ul('<b>El panel web</b>, donde el dueño y recepción registran miembros, planes, pagos e ingresos, y ven el tablero con las cifras del gimnasio.',
    '<b>La app del miembro</b>, donde cada miembro ve su plan, su QR de acceso, su asistencia, sus retos y los mensajes del gimnasio.',
    '<b>La API</b>, que recibe todo lo que piden el panel y la app, revisa los datos, aplica las reglas y guarda en la base de datos.')}
""")

# Tabla de resumen
filas = []
for n, dim, crit, est, ev in ITEMS:
    filas.append([f'<a href="#item-{n}">{n}</a>', dim, e(crit), chip(est)])
seccion('resumen', '4', 'Resumen del cumplimiento de la lista de chequeo', f"""
<p>La lista tiene cinco dimensiones: D1 Gestión (10 %), D2 Artefactos técnicos (35 %), D3 Pruebas de software (25 %),
D4 Documentación (15 %) y D5 Calidad (15 %). El ítem 6 es una bonificación opcional sobre D2.</p>
{tabla(['#', 'Dim.', 'Criterio oficial', 'Estado'], filas, 'resumen')}
<p class="pie">El número de cada fila lleva al detalle del ítem.</p>
""")

# ---------------------------------------------------------------- D1
d1 = item(1, 'Visión de cierre', '', f"""
<p>Escribimos un documento que dice, sin adornos, qué quedó terminado en T6 y qué pasa a T7:</p>
{ul(f'<b>Lo terminado:</b> los 40 requisitos por bloque, las pruebas que se corren en cada cambio y lo que está en producción ({RELEASES_TXT}).',
    '<b>Lo que pasa a T7, con prioridad:</b> P1 son los temas que afectan datos, seguridad u operación diaria (por ejemplo, que el servidor de Render no se despliega solo); P2, lo que pide la lista de T7 y todavía no existe (manuales, plan de implantación); P3, mejoras que el gimnasio puede esperar.',
    '<b>Lo que no se va a alcanzar y por qué</b>, y los <b>riesgos</b> para la entrega.')}
""", [arch('Documentación/cierre-t6/vision-cierre-t6-t7.md') + ' (' + pr(145) + ')'],
    f'40 de 40 requisitos implementados, {RELEASES} releases en producción y 13 pendientes para T7 ordenados por prioridad (3 P1, 5 P2 y 5 P3).')

d2 = item(2, 'Retrospectivas con reflexión sobre las pruebas', '', f"""
<p>Hicimos la retrospectiva de dos sprints de Azure DevOps: el <b>Sprint 8</b> (26 de octubre a 6 de noviembre de 2026) y el
<b>Sprint 9</b> (9 al 20 de noviembre). Cada una tiene lo que se entregó, qué salió bien, qué salió mal, una sección
<b>«Qué aprendimos sobre las pruebas»</b> y las acciones acordadas, con su cumplimiento. Las opiniones del equipo están en las dos:
Luis respondió en cada sprint, y Santiago y Daniel respondieron una vez para los dos.</p>
<p>Algunas de las lecciones sobre pruebas que quedaron escritas:</p>
{ul('<b>Una prueba en verde puede no probar nada.</b> Por eso cada prueba nueva se hizo fallar a propósito al menos una vez antes de confiar en ella.',
    '<b>Una prueba que simula todo no prueba nada del backend.</b> Una prueba de punta a punta tiene que ir contra la API y la base reales, o simular solo lo que no se puede provocar.',
    '<b>El SQL se prueba contra la base.</b> Las pruebas de integración corren contra PostgreSQL 16 en cada cambio.',
    '<b>La revisión independiente encuentra lo que el autor no busca.</b> En el #108, las revisiones encontraron que «Guardar plan» podía guardar el plan en el miembro equivocado.')}
""", [arch('Documentación/cierre-t6/retrospectivas.md'), carp('Documentación/gestion-del-proyecto/historias-de-usuario/Capturas_Azure', 'Capturas del tablero de Azure por sprint')],
    'Dos retrospectivas (Sprints 8 y 9) con la reflexión sobre las pruebas y las opiniones de los tres integrantes.')

seccion('d1', '5', 'D1 · Gestión', d1 + d2)

# ---------------------------------------------------------------- D2
SOLO = 'Sí: '
MODULOS = tabla(['Módulo', 'De qué se encarga', '¿Una prueba lo levanta solo?'], [
    ['<b>auth</b>', 'Registrar el gimnasio, iniciar sesión, recuperar la clave y borrar la cuenta', SOLO + '<code>auth-rutas.test.js</code>'],
    ['<b>staff</b>', 'Invitar y administrar al personal (administradores y recepción)', SOLO + '<code>staff-personal.test.js</code>'],
    ['<b>miembros</b>', 'Alta, edición, planes y pagos, congelación y QR', SOLO + '<code>miembros-rutas.test.js</code>'],
    ['<b>checkin</b>', 'Registrar el ingreso del miembro, con su QR o a mano en la recepción', SOLO + '<code>qr-dinamico.test.js</code>'],
    ['<b>asistencia</b>', 'Consultar el historial de ingresos', SOLO + '<code>asistencia-rutas.test.js</code>'],
    ['<b>dashboard</b>', 'Las cifras del tablero', SOLO + '<code>dashboard-rutas.test.js</code>'],
    ['<b>config</b>', 'Precios, recordatorios y umbrales de alerta', SOLO + '<code>config-rutas.test.js</code>'],
    ['<b>notificaciones</b>', 'Avisos de vencimiento y alertas de abandono', SOLO + '<code>ley2300-envios.test.js</code>'],
    ['<b>jobs</b>', 'Lanzar a mano las tareas de vencimiento y abandono', SOLO + '<code>jobs-por-gimnasio.test.js</code>'],
    ['<b>campanas</b>', 'Mensajes a grupos de miembros, con las reglas de la Ley 2300', SOLO + '<code>campanas-rutas.test.js</code>'],
    ['<b>retos</b>', 'Metas de asistencia para los miembros', SOLO + '<code>retos-rutas.test.js</code>'],
    ['<b>preferencias</b>', 'Aceptar o cancelar los mensajes comerciales y el enlace de baja', SOLO + '<code>preferencias-rutas.test.js</code>'],
    ['<b>cliente</b>', 'Todo lo que usa la app del miembro', SOLO + '<code>cliente-rutas.test.js</code>'],
    ['<b>admin-contrato</b>', 'Enviar el contrato al miembro', SOLO + '<code>contrato.test.js</code>'],
    ['<b>billing</b>', 'El estado de la prueba gratis del gimnasio', SOLO + '<code>billing-rutas.test.js</code>'],
    ['<b>vista</b>', 'La lista de miembros activos, leída de una vista de la base', SOLO + '<code>vista-rutas.test.js</code>'],
    ['<b>admin</b>', 'Tareas de mantenimiento protegidas con una clave aparte', SOLO + '<code>admin-seed-supremo.test.js</code>'],
], 'modulos')

COMPARA = tabla(['', 'CDAutoAlert', 'FitLoyalty', 'Acuario', 'AI Knowledge Assistant'], [
    ['<b>Fecha del repositorio</b>', 'Abril de 2026', 'Desde mayo de 2026', 'Julio a septiembre de 2026', 'Noviembre de 2026'],
    ['<b>Para qué sirve</b>', 'CRUD de centros de diagnóstico automotor, sus usuarios y vehículos', 'CRM de gimnasios: miembros, planes, check-in, retención, campañas, retos y cumplimiento legal', 'Tienda de acuario: peces, usuarios con roles y ventas', 'Chat que responde preguntas con un modelo de lenguaje'],
    ['<b>Lenguaje</b>', 'JavaScript + Express 4', 'JavaScript + Express 4', 'TypeScript + Express 5', 'Python + FastAPI'],
    ['<b>Datos</b>', 'PostgreSQL, SQL a mano', 'PostgreSQL, SQL a mano y 22 migraciones', 'PostgreSQL con Prisma y luego MongoDB', 'Sin base de datos'],
    ['<b>Pruebas</b>', 'Ninguna', 'Unitarias, integración, de punta a punta y Postman, con umbral de cobertura', '65 pruebas', '37 pruebas'],
    ['<b>Despliegue</b>', 'Sin despliegue registrado', 'Render, Vercel y Neon', 'Local con Docker', 'Local'],
], 'compara')

d3 = item(3, 'Cada módulo del backend con su responsabilidad', '', f"""
<p><b>Lo que averiguamos:</b> el ítem se refiere a que <b>cada funcionalidad tenga su responsabilidad aparte y funcione
de forma independiente dentro del backend</b>. El backend de FitLoyalty, una API en Node.js con Express y PostgreSQL, está dividido
en <b>17 módulos</b>, uno por funcionalidad. Cada módulo es un archivo de rutas en <code>backend/src/routes/</code>:</p>
{MODULOS}
<p><b>Cada módulo funciona de forma independiente:</b></p>
{ul('<b>Se conecta por separado:</b> <code>backend/src/index.js</code> conecta cada módulo con su propia línea.',
    '<b>Las pruebas lo levantan solo:</b> los 17 módulos tienen al menos una prueba que arma un servidor con ese módulo y nada más, y lo prueba sin los demás. Por ejemplo, <code>auth-rutas.test.js</code> monta únicamente el módulo de autenticación. Las de asistencia, vista, preferencias y billing se agregaron el 30 de noviembre (PR #154).',
    '<b>Las tareas programadas van aparte:</b> los avisos de vencimiento, las alertas de abandono y las campañas arrancan después de que la API está escuchando, y si fallan al arrancar, la API sigue funcionando.',
    '<b>Lo que comparten es lo común:</b> todos usan la misma conexión a la base; todos menos admin, que tiene su propia clave, usan la misma revisión del token y de los roles, y los errores que no atienden ellos mismos llegan al mismo manejador. Entre los módulos de rutas hay una sola dependencia directa: campañas usa de notificaciones la función que dice por qué canal avisa cada gimnasio.')}
<p><b>Arranca sin errores</b> en tres lugares distintos:</p>
{ul('En la <b>integración continua</b>: en cada PR, GitHub Actions arranca la API contra PostgreSQL 16, espera a que responda y le corre las pruebas de punta a punta.',
    'En <b>Docker, desde cero</b>: el 26 de noviembre de 2026 se construyeron las imágenes y se arrancaron como en <code>docker-compose.yml</code>, sobre una base vacía: se aplicaron las 22 migraciones y se registró un gimnasio.',
    'En <b>producción</b> (Render): del 23 al 29 de noviembre de 2026 respondió el 100 % del tiempo entre las 5:00 y las 22:00, según UptimeRobot.')}
<p><b>Frente a los backends anteriores:</b> el equipo construyó cuatro backends en el programa. Cada uno
resuelve un problema distinto y muestra un avance técnico distinto:</p>
{COMPARA}
""", [carp('backend/src/routes', 'backend/src/routes/ (17 módulos)'), carp('backend/tests', 'backend/tests/ (las pruebas de cada módulo)'),
      arch('backend/src/index.js', 'backend/src/index.js (dónde se conecta cada módulo y el arranque de las tareas programadas)'),
      arch('README.md', 'README.md, sección «Arranque rápido con Docker»'),
      arch('Documentación/evidencias/rqnf-08-portabilidad.md'), arch('Documentación/evidencias/rqnf-02-disponibilidad.md'),
      arch('Documentación/cierre-t6/deuda-tecnica.md', 'Documentación/cierre-t6/deuda-tecnica.md, secciones 4 (comparación) y 5 (este ítem)')],
    '17 módulos, cada uno con su responsabilidad y una prueba que lo levanta solo; la API arranca sin errores en el CI, en Docker y en producción.')

d4 = item(4, 'Validación de datos, JWT e instalación desde cero', '', f"""
{ul('<b>Validación de entrada:</b> la API revisa cada dato que recibe con la librería zod. Si algo está mal, responde 400 y dice qué campo falló, en vez de guardar datos dañados.',
    '<b>Inicio de sesión con JWT:</b> el personal recibe un token con vencimiento (8 horas por defecto; en producción, <code>render.yaml</code> lo pone en 24 horas, y ajustarlo es un pendiente de seguridad de T7) y el miembro uno de 30 días. Cada ruta privada revisa el rol (administrador, recepción o miembro), las contraseñas se guardan con bcrypt y hay un límite de intentos de inicio de sesión por minuto.',
    '<b>Instalable desde cero:</b> los archivos <code>.env.example</code> (en la raíz, para Docker, y en <code>backend/</code>) traen las variables para arrancar el sistema, y el README explica paso a paso el arranque con Docker. El 26 de noviembre de 2026 se construyeron las imágenes y se arrancaron desde cero.',
    '<b>Plantilla completa:</b> desde el 1 de diciembre, <code>backend/.env.example</code> nombra todas las variables que lee el backend, cada una con su valor por defecto y para qué sirve (antes faltaban 18, como las claves del QR y del enlace de baja). La prueba <code>backend/tests/env-example.test.js</code> falla si alguien agrega una variable al código sin ponerla en la plantilla.')}
""", [arch('.env.example'), arch('backend/.env.example'), arch('backend/tests/env-example.test.js'), arch('README.md', 'README.md, secciones «Arranque rápido con Docker» y «Variables de entorno»'),
      arch('Documentación/evidencias/rqnf-08-portabilidad.md')],
    'La API rechaza los datos inválidos con un 400 claro, protege las rutas privadas con JWT y roles, y se instala desde cero con Docker.')

d5 = item(5, 'Diagrama de arquitectura y demo de todo el sistema', '', f"""
<p>El documento de arquitectura tiene el diagrama de las partes del sistema, los ambientes (local, pruebas y producción), las capas
del backend, los flujos principales (el check-in con QR que cambia cada 30 segundos y una campaña con las reglas de la Ley 2300)
y un <b>guion de demostración de punta a punta</b> en 15 pasos: una persona usa el panel y otra la app del miembro.</p>
<p>Además, 44 pruebas automáticas de punta a punta (Playwright) recorren el panel en cada cambio; la mayoría va contra la API y la base reales.</p>
""", [arch('Documentación/arquitectura-y-api/arquitectura.md'), 'Panel en producción: <a href="https://fitloyalty-zeta.vercel.app">fitloyalty-zeta.vercel.app</a>'],
    'Diagrama actualizado y guion de demo listo para la sustentación.')

d6 = item(6, 'Componente IoT (bonificación)', '', """
<p>No incorporamos un componente IoT. El lector de códigos QR de la recepción funciona como un teclado: escribe el código y pulsa
Enter, así que no envía datos por un protocolo de comunicación propio.</p>
""", [], '')

seccion('d2', '6', 'D2 · Artefactos técnicos', d3 + d4 + d5 + d6)

# ---------------------------------------------------------------- D3
d7 = item(7, 'Plan de pruebas', '', f"""
<p>El plan dice qué se prueba, con qué tipo de prueba y dónde:</p>
{ul('<b>Alcance:</b> los módulos de la API, el panel web y los flujos completos.',
    '<b>Niveles:</b> pruebas unitarias, de integración con la base de datos real, de punta a punta en el navegador y de la API con Postman.',
    '<b>Ambiente separado:</b> las pruebas usan su propia base de datos (PostgreSQL 16 en Docker, puerto 5433, base <code>fitloyalty_test</code>), distinta de la de desarrollo, y el backend corre sin correo, sin WhatsApp y sin tareas programadas. En el CI cada corrida levanta su propio PostgreSQL 16. Una guardia impide que las pruebas apunten a una base que no sea de pruebas.')}
""", [arch('Documentación/pruebas/plan-de-pruebas.md'), arch('Documentación/pruebas/plan-pruebas-bootcamp.md')],
    'Plan con alcance, cuatro niveles de prueba y un ambiente de pruebas separado del de desarrollo.')

d8 = item(8, 'Matriz de casos de prueba', '', """
<p>La matriz tiene <b>29 casos</b> (CP-01 a CP-29): <b>10 positivos</b> (lo que debe funcionar) y <b>19 negativos</b> (lo que debe rechazar, como un
inicio de sesión con contraseña equivocada o un nombre de 101 caracteres). Cada caso tiene sus datos, sus pasos, el resultado
esperado y el resultado obtenido. Los 29 están automatizados en la colección de Postman.</p>
""", [arch('Documentación/pruebas/matriz-casos-prueba.md')],
    '29 casos, más de los 20 pedidos. En la re-ejecución del 23 de noviembre de 2026 pasaron los 29.')

d9 = item(9, 'Pruebas unitarias y colección Postman', '', f"""
{ul('<b>Pruebas automáticas:</b> Jest en el backend y Vitest en el panel. Se corren solas en cada PR y el CI no deja fusionar si la cobertura del backend baja del umbral (91 % de líneas).',
    '<b>Módulo crítico:</b> el check-in, que es lo que recepción usa todo el día. Su cobertura es de <b>97,45 %</b> de líneas.',
    '<b>Colección Postman:</b> los 29 casos de la matriz, con 62 verificaciones automáticas, que se corren con Newman.')}
{tabla(['Medición del 23 de noviembre de 2026', 'Resultado'], [
    ['Cobertura del backend (líneas)', '93,29 %'],
    ['Cobertura del módulo check-in (líneas)', '97,45 %'],
    ['Cobertura del panel (líneas)', '87,29 %'],
    ['Newman: solicitudes / verificaciones / fallas', '31 / 62 / 0'],
])}
""", [arch('Documentación/pruebas/resultados-de-ejecucion/cobertura-backend-2026-11-23.txt'), arch('Documentación/pruebas/resultados-de-ejecucion/cobertura-frontend-2026-11-23.txt'),
      carp('Documentación/pruebas/postman'), arch('Documentación/pruebas/resultados-de-ejecucion/newman-develop-2026-11-23.txt')],
    'El módulo crítico tiene 97,45 % de cobertura (la lista pide 50 %) y la colección Postman pasa completa.')

TABLA_REPORTE = tabla(['Nivel', 'Herramienta', '22 de noviembre', '23 de noviembre'], [
    ['Unitarias del backend', 'Jest', '1.093 / 1.093', '1.343 / 1.343'],
    ['Integración con la base real', 'Jest + PostgreSQL', '236 / 236', '272 / 272'],
    ['(ya contadas arriba)', '', '−71', '−71'],
    ['Componentes y unitarias del panel', 'Vitest', '615 / 615', '895 / 895'],
    ['De punta a punta', 'Playwright', '44 / 44', '44 / 44'],
    ['API: matriz de casos', 'Postman + Newman', '29 / 28', '29 / 29'],
    ['<b>Total de pruebas distintas</b>', '', '<b>1.946 / 1.945</b>', '<b>2.512 / 2.512</b>'],
], 'num')

d10 = item(10, 'Reporte de ejecución y registro de defectos', '', f"""
<p>El reporte de ejecución dice qué se corrió, en qué ambiente, con qué resultado y qué falló. Cada celda dice «ejecutadas / pasan»:</p>
{TABLA_REPORTE}
<p>La única falla del 22 fue el caso CP-12, que se registró como el defecto D-10. Se corrigió y el 23 pasaron todas.</p>
<p>Los defectos se registran en <b>GitHub Issues</b> con la etiqueta <code>bug</code>, una etiqueta de severidad y una de estado.
Hay <b>10 defectos</b> (D-01 a D-10): 4 de severidad alta, 5 media y 1 baja. <b>9 están corregidos y verificados</b> y 1 está en
corrección: D-07 ({issue(99)}), con su arreglo en revisión.</p>
""", [arch('Documentación/pruebas/reporte-ejecucion-2026-11-22.md'), arch('Documentación/pruebas/defectos.md'),
      f'<a href="{REPO}/issues?q=label%3Abug">Issues con la etiqueta bug</a>'],
    '2.512 pruebas en verde el 23 de noviembre de 2026 y 10 defectos registrados con severidad y estado: 9 verificados.')

CICLOS = tabla(['Defecto', 'Qué pasaba', 'Corrección', 'Verificación'], [
    [f'D-02 ({issue(80)}) · alta', 'Dos check-in casi al mismo tiempo guardaban dos ingresos', 'Commit <code>67478b9</code>: bloqueo en la base', 'Prueba con dos ingresos al mismo tiempo: antes del arreglo quedaban 2; después, 1'],
    [f'D-01 ({issue(24)}) · alta', 'El registro de mensajes de retención no guardaba nada', f'{pr(73)}, commit <code>30cb421</code>', 'Re-ejecución: 5 de 7 pruebas fallan sin el arreglo y 7 de 7 pasan con él'],
    [f'D-03 ({issue(87)}) · alta', 'Dos altas simultáneas podían crear dos miembros con el mismo documento', f'{pr(137)}, commit <code>e4da07a</code>', 'Prueba de integración <code>miembro-duplicado</code>; verificado el 29 de noviembre'],
    [f'D-08 ({issue(111)}) · media', 'Un WhatsApp de campaña enviado quedaba como FALLIDO si fallaba guardar su constancia', f'{pr(128)}, commit <code>23af072</code>', 'Verificado por Daniel el 29 de noviembre (' + pr(140) + ')'],
    [f'D-06 ({issue(98)}) · media', 'Un corte de red al comprobar la sesión mandaba al inicio de sesión', f'{pr(141)}, commit <code>22d3272</code>', 'Lo verificó otra persona: 34 pruebas de la sesión y prueba manual sin red'],
])
d11 = item(11, 'Ciclos detectar → corregir → verificar', '', f"""
<p>Para cada defecto queda el caso que lo detectó, el commit que lo corrigió y la re-ejecución que lo verificó. Hay <b>7 ciclos
completos</b> (D-01, D-02, D-03, D-05, D-06, D-08 y D-09). Algunos ejemplos:</p>
{CICLOS}
<p>Los ciclos de D-05 y D-09 están en el registro de defectos con el mismo formato. Además hay <b>2 verificaciones</b> de arreglos
que ya existían: D-04, que no se presenta como ciclo completo porque la versión anterior al arreglo no puede correr la prueba,
y D-10, cuyo caso CP-12 pasó en la re-ejecución del 23 de noviembre.</p>
""", [arch('Documentación/pruebas/defectos.md'), pr(140) + ' (verificación de los ciclos 3 a 6)'],
    'Siete defectos con el ciclo completo documentado y dos verificaciones; la lista pide dos ciclos.')

seccion('d3', '7', 'D3 · Pruebas de software', d7 + d8 + d9 + d10 + d11)

# ---------------------------------------------------------------- D4
d12 = item(12, 'README con pruebas y API documentada', '', f"""
{ul('El <b>README</b> tiene la sección «Pruebas», que explica cómo correr cada tipo de prueba, y las secciones de arranque, variables de entorno y API.',
    '<b>La API está documentada</b> en dos formas: una guía en texto (<code>rutas-de-la-api.md</code>) y la especificación OpenAPI (<code>openapi.json</code>), con <b>94 operaciones</b>. Una prueba automática (<code>openapi-rutas.test.js</code>) falla si el código y la documentación dejan de coincidir.',
    'Es la API del backend de FitLoyalty, el de los 17 módulos del ítem 3.')}
""", [arch('README.md', 'README.md, sección «Pruebas»'), arch('Documentación/arquitectura-y-api/rutas-de-la-api.md'), arch('Documentación/arquitectura-y-api/openapi.json'),
      arch('backend/tests/openapi-rutas.test.js')],
    'README con sección de pruebas y 94 operaciones de la API documentadas y comprobadas por una prueba.')

d13 = item(13, 'Commits que distinguen construir de corregir', '', f"""
<p>La convención es <code>tipo(área): qué cambia</code>, escrita en CONTRIBUTING.md. Desde octubre de 2026 todos los commits de
<code>develop</code> la siguen, salvo 5 «Revert» que crea git al deshacer un commit; los de antes no siempre. Así quedan los 697 commits de <code>develop</code>, sin contar las fusiones:</p>
{tabla(['Tipo', 'Para qué', 'Commits en develop'], [
    ['<code>feat</code>', 'Funcionalidad nueva (construcción)', '69'],
    ['<code>fix</code>', 'Corrección de un error', '179'],
    ['<code>test</code>', 'Pruebas', '181'],
    ['<code>docs</code>', 'Documentación', '157'],
    ['<code>chore</code>', 'Mantenimiento, dependencias, CI', '33'],
    ['Otros tipos', '<code>refactor</code>, <code>style</code>, <code>perf</code>, <code>ci</code> y <code>debug</code>', '17'],
    ['Sin la convención', 'Sin tipo o con «santiago:», hasta septiembre de 2026 (56), y 5 «Revert» que crea git', '61'],
], 'num')}
<p>Los arreglos de D-05, D-06, D-08 y D-09 citan el issue en el commit, por ejemplo:
<code>fix(sesion): sin red al comprobar la sesión, ofrecer reintentar en vez de mandar al login (cierra #98)</code>.
Los demás no: D-02, D-03 y D-10 se corrigieron con commits <code>fix</code> sin el número del issue, y D-01 y D-04
con commits <code>feat</code>. El registro de defectos dice qué commit corrigió cada uno.</p>
""", [arch('CONTRIBUTING.md'), f'<a href="{REPO}/commits/develop">Historial de commits de develop</a>'],
    'Desde octubre de 2026 los commits siguen la convención, que separa construir (feat) de corregir (fix), salvo 5 «Revert» que crea git; el registro de defectos enlaza cada arreglo con su commit.')

seccion('d4', '8', 'D4 · Documentación', d12 + d13)

# ---------------------------------------------------------------- D5
d14 = item(14, 'Linter sin errores críticos', '', f"""
{ul('ESLint revisa el backend y el panel. Los dos tienen <b>0 errores</b>; quedan avisos menores, como variables sin usar.',
    'El linter corre en el CI de cada PR: si aparece un error, el PR no se puede fusionar.',
    'Antes de T6 el proyecto no tenía linter, así que no hay un resultado de T5 para comparar. Las regresiones se controlan con las pruebas automáticas, que corren completas en cada PR (6 revisiones obligatorias).',
    '<b>Sin regresiones respecto a T5:</b> el 1 de diciembre se corrieron las 251 pruebas del backend de octubre, sin tocarlas, contra el código de hoy: <b>228 pasan</b>. Las 23 que fallan son de cambios hechos a propósito, cada uno con su commit: el check-in y los avisos de vencimiento ahora guardan en una transacción, el registro de envíos pide el texto enviado, el contrato no sale si le faltan datos y la base caída responde 503. Además, el umbral de cobertura nunca baja: el de líneas del backend pasó de 41 % a 91 %.')}
""", [arch('Documentación/evidencias/t6-linter.md') + ' (' + pr(130) + ')', arch('.github/workflows/tests.yml'),
      arch('Documentación/pruebas/resultados-de-ejecucion/regresion-pruebas-octubre-2026-12-01.txt')],
    'Backend y panel con 0 errores de ESLint, revisados en cada PR, y las pruebas de octubre siguen pasando salvo donde el cambio fue a propósito.')

d15 = item(15, 'Reflexión comparativa y deuda técnica', '', f"""
{ul('<b>Reflexión comparativa:</b> la sección 4 compara los cuatro backends que el equipo construyó en el programa (tabla del ítem 3): para qué sirve cada uno, el lenguaje, la base de datos, la validación, la autenticación, las pruebas y el despliegue, y qué cambió de uno al siguiente.',
    '<b>Deuda técnica:</b> 43 elementos en tres niveles: <b>5 de prioridad alta</b> (pueden dañar datos, exponer credenciales o dejar producción distinta de lo que se probó), <b>17 media</b> y <b>21 baja</b>. Cada uno dice qué es, su impacto, el esfuerzo estimado y en qué parte del código está. Lo que se pagó durante T6 está aparte, en la sección 3.')}
""", [arch('Documentación/cierre-t6/deuda-tecnica.md')],
    'Comparación de los cuatro backends y 43 elementos de deuda técnica priorizados.')

seccion('d5', '9', 'D5 · Calidad', d14 + d15)

# ---------------------------------------------------------------- Producción
seccion('humo', '10', 'Pruebas de humo en producción (30 de noviembre y 1 de diciembre)', f"""
<p>Una <b>prueba de humo</b> es un recorrido rápido por el sistema publicado para comprobar que lo principal funciona después de
subir una versión. El 30 de noviembre de 2026 se hizo sobre la release 4, en el gimnasio de prueba del equipo y con datos inventados.
El registro completo, con cómo se comprobó cada punto, está en {arch('Documentación/evidencias/prueba-humo-2026-11-30.md')}.</p>
<p><b>Lo que funcionó:</b> el inicio de sesión, el alta de miembros, la app del miembro, el check-in con QR y por documento,
el bloqueo por membresía congelada, los retos y las campañas con las reglas de la Ley 2300. En el recorrido por las siete secciones
del panel, todas las llamadas a la API respondieron bien y no hubo errores en el navegador.</p>
<p><b>Lo que se encontró y se corrigió el mismo día</b> en el panel web ({pr(146)}; release 5 {e(RELEASE_5)}):</p>
{ul('La página de inicio prometía cobro automático por PSE o Nequi, cifras y un testimonio que no eran reales. Ahora solo dice lo que el sistema hace y muestra cifras medidas.',
    'El botón «Enviar QR por WhatsApp» no ponía el indicativo 57 y WhatsApp decía que el número no existía.',
    'La ficha del miembro dejaba guardar el celular con +57, y entonces la app del miembro no lo encontraba.',
    'En Equipo, los textos se salían de la tarjeta y la fecha mostrada era la de vencimiento de la invitación; además ofrecía un rol que la API no acepta.',
    'En el tablero, «Actividad reciente» no tenía estilos y las tablas partían números y fechas.')}
<p><b>Lo que se encontró y pasa a T7</b>, porque arreglarlo exige cambiar el servidor o la app del celular, y eso no se cambia un día
antes de la sustentación:</p>
{ul('Algunas fechas se calculan en hora UTC: entre las 7 p. m. y la medianoche el servidor toma el día siguiente (por ejemplo, un plan que vence ese día sale vencido).',
    'El token del miembro dura 30 días y no se vuelve a revisar: un miembro desactivado sigue viendo la app hasta que vence.',
    'Si un celular está en varios miembros, la app entra con el más antiguo.',
    '«En riesgo» cuenta a miembros recién creados y congelados, y «Asistencia hoy» cuenta entradas, no personas.',
    'En la app del miembro: la hora de los ingresos, el nombre del gimnasio, el perfil, la membresía congelada y textos sin tilde.',
    'El pago en línea del plan del gimnasio («Activar plan») no está construido.',
    'Detalles del panel: una campaña sin envíos queda como «ENVIADA», el campo «Días de prueba» de Configuración no se usa y recepción ve botones que la API no le deja usar.',
    'Cabeceras de seguridad: el panel se puede mostrar dentro de otra página y la API anuncia que usa Express.')}
<p><b>Segunda vuelta, 1 de diciembre.</b> Después de la release 5 se repitió la prueba en el panel publicado, solo mirando y
sin cambiar datos. Lo que se ve en pantalla de los arreglos del {pr(146)} ya está en producción: la página de inicio, Equipo,
las fechas del tablero, Miembros y el encabezado. Check-in abre normal, las llamadas a la API al abrir el Dashboard respondieron 200 y la consola del
navegador no mostró errores. El botón de WhatsApp del alta y el teléfono de la ficha no se volvieron a probar, porque cambian datos; los cubren
las pruebas automáticas del {pr(146)}. Se vieron dos detalles de presentación (en Equipo, un correo largo se parte en varias
líneas; en Miembros, algunos nombres y correos se parten a mitad de palabra), que pasan a T7.</p>
""")

# ---------------------------------------------------------------- T7
seccion('t7', '11', 'Lo que pasa a T7', f"""
<p>El detalle, con la evidencia de cada fila, está en la sección 4 de la visión de cierre. En resumen:</p>
{tabla(['Prioridad', 'Qué pasa a T7'], [
    ['P1', 'Despliegue confiable: que Render se despliegue solo y que el servicio no se duerma.'],
    ['P1', 'Pendientes de seguridad: clave del QR con valor por defecto, vigencia del token en Render, cuentas de ejemplo y cabeceras de seguridad del panel y de la API.'],
    ['P1', 'Los hallazgos del servidor de la prueba de humo (fechas en UTC y token del miembro desactivado).'],
    ['P2', 'Errores de la base que se responden como «intenta de nuevo» (D-07, #99) y la invitación con un correo de otro gimnasio.'],
    ['P2', 'Documentos que pide T7: plan de implantación, manual técnico, manual de usuario, plan de capacitación y de mantenimiento.'],
    ['P2', 'Historias de usuario a medias o sin hacer: decidir cuáles se terminan.'],
    ['P2', 'Revisión de los textos legales por un abogado.'],
    ['P3', 'WhatsApp automático desde el servidor, otros horarios de contacto, etiquetas de comportamiento, notificaciones en la app, y los hallazgos de la app del miembro y los detalles del panel de la prueba de humo.'],
], 'prioridad')}
""" + '<p>Fuente: ' + arch('Documentación/cierre-t6/vision-cierre-t6-t7.md') + ', sección 4.</p>')

# ---------------------------------------------------------------- Glosario
GLOSARIO = [
    ('400, 401, 404, 503', 'Códigos con que la API responde un error: 400, datos inválidos; 401, falta iniciar sesión; 404, no existe; 503, el servidor no pudo atender.'),
    ('API', 'La parte del sistema que recibe lo que piden el panel y la app, aplica las reglas y guarda en la base de datos.'),
    ('Backend', 'Lo que corre en el servidor. En FitLoyalty es la API.'),
    ('CI (integración continua)', 'Revisiones automáticas que GitHub corre en cada cambio propuesto: pruebas, cobertura y linter.'),
    ('bcrypt', 'Un método para guardar las contraseñas de forma que no se puedan leer, ni siquiera desde la base de datos.'),
    ('Cobertura', 'Qué porcentaje del código se ejecuta cuando corren las pruebas.'),
    ('CRM', 'Sistema para llevar la relación con los clientes; en FitLoyalty, con los miembros del gimnasio.'),
    ('CRUD', 'Crear, leer, actualizar y borrar registros: lo básico de una API.'),
    ('Defecto', 'Un error encontrado por una prueba o por una revisión del código. Se registra, se corrige y se verifica.'),
    ('Despliegue', 'Publicar una versión nueva del sistema para que la gente la use.'),
    ('Docker', 'Una forma de empaquetar el sistema con todo lo que necesita, para que arranque igual en cualquier computador.'),
    ('IoT', 'Internet de las cosas: aparatos físicos, como sensores, que envían datos a un sistema.'),
    ('JWT (token)', 'Una credencial que el sistema entrega al iniciar sesión y que vence; con ella cada petición dice quién la hace.'),
    ('Linter', 'Un programa que revisa el código y avisa de errores y malas prácticas antes de que el código corra.'),
    ('Migración', 'Un archivo que cambia la estructura de la base de datos de forma ordenada y repetible.'),
    ('OpenAPI', 'Un formato estándar para describir todas las rutas de una API, sus datos y sus respuestas.'),
    ('Postman y Newman', 'Postman guarda una colección de llamadas a la API con sus verificaciones; Newman la corre de forma automática.'),
    ('PR (pull request)', 'Una propuesta de cambio que otros revisan antes de juntarla con el resto del código.'),
    ('Prueba de punta a punta (E2E)', 'Una prueba que usa el sistema como una persona: abre el navegador, hace clic y revisa el resultado.'),
    ('Prueba de humo', 'Un recorrido rápido por el sistema publicado para ver que lo principal funciona.'),
    ('Prueba de integración', 'Una prueba que revisa varias partes juntas, por ejemplo la API con la base de datos real.'),
    ('Prueba unitaria', 'Una prueba pequeña que revisa una sola parte del código, sin la base de datos ni el navegador.'),
    ('Release', 'Pasar lo nuevo de la rama de desarrollo (develop) a la de producción (main).'),
    ('Retrospectiva', 'Reunión al final de un sprint para revisar qué salió bien, qué salió mal y qué cambiar.'),
    ('Sprint', 'Un periodo corto de trabajo, aquí de dos semanas, con metas definidas.'),
    ('UTC', 'La hora universal. Colombia va 5 horas atrás: las 7 p. m. de Colombia son la medianoche en UTC.'),
    ('zod', 'Una librería que revisa que cada dato que llega a la API tenga el formato correcto.'),
]
GLOSARIO.sort(key=lambda t: t[0].casefold())
seccion('glosario', '12', 'Glosario', tabla(['Término', 'Qué quiere decir'], [[f'<b>{e(t)}</b>', e(d)] for t, d in GLOSARIO], 'glosario'))

# ---------------------------------------------------------------- Fuentes
seccion('fuentes', '13', 'Fuentes de las cifras', tabla(['Cifra', 'Fuente en el repositorio'], [
    ['40 de 40 requisitos', arch('Documentación/requisitos/matriz-de-requisitos.md')],
    ['2.512 pruebas y 1.946 / 1.945', arch('Documentación/pruebas/reporte-ejecucion-2026-11-22.md')],
    ['Cobertura 93,29\u00a0%, 97,45\u00a0% y 87,29\u00a0%', arch('Documentación/pruebas/resultados-de-ejecucion/cobertura-backend-2026-11-23.txt', 'cobertura-backend-2026-11-23.txt') + ' y ' + arch('Documentación/pruebas/resultados-de-ejecucion/cobertura-frontend-2026-11-23.txt', 'cobertura-frontend-2026-11-23.txt')],
    ['Umbral de cobertura del 91 %', arch('backend/jest.config.js')],
    ['29 casos, 31 solicitudes y 62 verificaciones', arch('Documentación/pruebas/matriz-casos-prueba.md', 'matriz-casos-prueba.md') + ' y ' + arch('Documentación/pruebas/resultados-de-ejecucion/newman-develop-2026-11-23.txt', 'newman-develop-2026-11-23.txt')],
    ['10 defectos y sus ciclos', arch('Documentación/pruebas/defectos.md')],
    ['94 operaciones de la API', arch('Documentación/arquitectura-y-api/openapi.json')],
    ['22 migraciones', carp('backend/migrations')],
    ['100 % de disponibilidad del 23 al 29 de noviembre', arch('Documentación/evidencias/rqnf-02-disponibilidad.md')],
    ['0 errores de ESLint', arch('Documentación/evidencias/t6-linter.md')],
    ['43 elementos de deuda técnica', arch('Documentación/cierre-t6/deuda-tecnica.md')],
    ['44 pruebas de punta a punta', arch('Documentación/pruebas/reporte-ejecucion-2026-11-22.md')],
    ['Guion de demo de 15 pasos', arch('Documentación/arquitectura-y-api/arquitectura.md', 'arquitectura.md') + ', sección 4'],
    ['Releases en producción', arch('Documentación/cierre-t6/vision-cierre-t6-t7.md', 'vision-cierre-t6-t7.md') + ', sección 2.3'],
    ['6 revisiones obligatorias en cada PR', arch('.github/workflows/tests.yml') + ', ' + arch('.github/workflows/ci.yml') + ' y la protección de la rama develop en GitHub'],
    ['Token de 8 horas (24 en producción) y de 30 días', arch('backend/src/lib/auth-helpers.js') + ' y ' + arch('render.yaml')],
    ['Base de pruebas en el puerto 5433', arch('Documentación/pruebas/plan-de-pruebas.md')],
    ['7 ciclos, 2 verificaciones y las 34 pruebas de la sesión', arch('Documentación/pruebas/defectos.md')],
    ['Pruebas de humo del 30 de noviembre y del 1 de diciembre', arch('Documentación/evidencias/prueba-humo-2026-11-30.md')],
    ['13 pendientes para T7', arch('Documentación/cierre-t6/vision-cierre-t6-t7.md', 'vision-cierre-t6-t7.md') + ', sección 4.2'],
    ['Commits por tipo', 'Historial de <code>develop</code> antes de este informe: <code>git log --no-merges --format=%s</code>, contado el 30 de noviembre de 2026'],
], 'fuentes'))


# ---------------------------------------------------------------------------
# Página
# ---------------------------------------------------------------------------
CSS = """
@page { size: A4; margin: 2.5cm 2.2cm 2.3cm 2.5cm;
  @bottom-right { content: counter(page); font: 9.5pt Arial, sans-serif; color: #555; }
  @bottom-left { content: "FitLoyalty · Informe de cierre T6"; font: 8.5pt Arial, sans-serif; color: #888; } }
@page :first { @bottom-right { content: none; } @bottom-left { content: none; } }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font: 11pt/1.5 Arial, Helvetica, sans-serif; color: #1d1d1d; margin: 0; }
a { color: #1f5fa8; text-decoration: none; word-break: break-word; }
code { font: 9.5pt Consolas, monospace; background: #f1f3f5; padding: 0 3px; border-radius: 3px; }
.portada { height: 24.5cm; display: flex; flex-direction: column; align-items: center; text-align: center; padding-top: 1.5cm; }
.portada .doc { font-size: 15pt; font-weight: bold; letter-spacing: .04em; }
.portada .nombre { font-size: 30pt; font-weight: bold; margin-top: 1.2cm; color: #39a900; }
.portada .linea { width: 9cm; border-top: 1.5px solid #1d1d1d; margin: .3cm 0 .4cm; }
.portada .sub { font-size: 13pt; }
.portada .que { font-size: 11.5pt; margin-top: .6cm; color: #333; max-width: 13cm; }
.portada .autores { margin-top: 2.2cm; font-size: 11.5pt; line-height: 1.7; }
.portada .inst { margin-top: auto; font-size: 11.5pt; line-height: 1.7; }
h1 { font-size: 15pt; margin: .9cm 0 .5cm; padding-bottom: .15cm; border-bottom: 2px solid #39a900; break-after: avoid; }
h1.nueva { break-before: page; margin-top: 0; }
h2.toc { font-size: 15pt; border-bottom: 2px solid #39a900; padding-bottom: .15cm; }
h3 { font-size: 12pt; margin: .7cm 0 .25cm; break-after: avoid; }
h3 .num { color: #39a900; margin-right: .15cm; }
h4 { font-size: 10.5pt; margin: .35cm 0 .1cm; color: #2d2d2d; text-transform: uppercase; letter-spacing: .03em; break-after: avoid; }
p { margin: 0 0 .25cm; }
ul { margin: 0 0 .3cm; padding-left: .6cm; } li { margin-bottom: .1cm; }
.item { border-left: 3px solid #e3e7ea; padding-left: .4cm; margin-bottom: .4cm; }
.item .pide { background: #f6f8fa; padding: .2cm .3cm; border-radius: 4px; text-align: left; }
.item .resultado { background: #eef8e6; border: 1px solid #cfe9bd; padding: .2cm .3cm; border-radius: 4px; text-align: left; break-inside: avoid; }
.evid li { font-size: 10pt; }
.chip { display: inline-block; font-size: 8.5pt; font-weight: bold; padding: 1px 7px; border-radius: 10px; vertical-align: middle; margin-left: .15cm; white-space: nowrap; }
.chip-ok { background: #e2f4d6; color: #276b00; } .chip-acl { background: #fff1d1; color: #7a5200; } .chip-na { background: #eceef0; color: #555; }
table { width: 100%; border-collapse: collapse; margin: .2cm 0 .35cm; font-size: 9.5pt; break-inside: auto; }
th, td { border: 1px solid #cfd5da; padding: 4px 6px; vertical-align: top; text-align: left; }
th { background: #eef1f3; font-weight: bold; }
tr { break-inside: avoid; }
table.num td:nth-child(n+3) { text-align: right; white-space: nowrap; }
table.datos td:first-child { width: 4.2cm; font-weight: bold; background: #fafbfc; }
table.resumen td:nth-child(1), table.resumen td:nth-child(2) { white-space: nowrap; text-align: center; }
table.resumen { font-size: 9pt; } table.resumen td { padding: 3px 5px; } table.resumen td:nth-child(4) { white-space: nowrap; }
table.compara { font-size: 8.8pt; } table.compara td:first-child { width: 2.6cm; }
table.glosario td:first-child { width: 4.6cm; }
table.prioridad td:first-child { width: 2cm; text-align: center; font-weight: bold; }
.nota { background: #f6f8fa; border-left: 3px solid #1f5fa8; padding: .25cm .35cm; margin: .3cm 0; font-size: 10pt; text-align: left; }
.diagrama { margin: .4cm 0 .1cm; break-inside: avoid; }
.diagrama .fila { display: flex; align-items: stretch; gap: .2cm; margin-bottom: .3cm; }
.diagrama .caja { flex: 1; border: 1.5px solid #39a900; border-radius: 6px; padding: .2cm; text-align: center; font-size: 9.5pt; line-height: 1.35; }
.diagrama .caja.central { background: #eef8e6; }
.diagrama .flecha { align-self: center; font-size: 16pt; color: #39a900; width: .7cm; text-align: center; }
.diagrama small { color: #555; }
.pie { font-size: 9pt; color: #555; text-align: center; }
.toc { list-style: none; padding: 0; margin: .3cm 0 0; }
.toc li { display: flex; align-items: baseline; margin-bottom: .18cm; font-size: 11pt; }
.toc li .t { flex: 0 0 auto; } .toc li .p { flex: 0 0 auto; margin-left: .15cm; }
.toc li .dots { flex: 1; border-bottom: 1px dotted #888; margin: 0 .15cm; transform: translateY(-3px); }
.toc li.sub { padding-left: .6cm; font-size: 10pt; color: #333; }
"""


def construir(paginas=None):
    paginas = paginas or {}
    toc = []
    for sid, num, titulo, _ in SECCIONES:
        toc.append(f'<li><span class="t">{num}. {e(titulo)}</span><span class="dots"></span><span class="p">{paginas.get(sid, "")}</span></li>')
    cuerpo = []
    for sid, num, titulo, contenido in SECCIONES:
        clase = ' class="nueva"' if sid in NUEVA_PAGINA else ''
        cuerpo.append(f'<h1 id="{sid}"{clase}>{num}. {e(titulo)}</h1>\n{contenido}')
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>Informe de cierre T6 — FitLoyalty</title>
<meta name="author" content="Luis Fernando Sánchez Loaiza, Santiago Salamanca Narváez, Daniel Felipe Torres">
<style>{CSS}</style></head><body>
<div class="portada">
  <div class="doc">INFORME DE CIERRE DEL TRIMESTRE 6</div>
  <div class="nombre">FitLoyalty</div>
  <div class="linea"></div>
  <div class="sub">Sistema de Gestión y Fidelización para Gimnasios</div>
  <div class="que">Cumplimiento de la Lista de Chequeo T6 — Cierre de Construcción del Software</div>
  <div class="autores"><b>Autores:</b><br>Luis Fernando Sánchez Loaiza<br>Santiago Salamanca Narváez<br>Daniel Felipe Torres</div>
  <div class="inst">Servicio Nacional de Aprendizaje SENA<br>Análisis y Desarrollo de Software · Ficha 3228973 A<br>Bogotá D.C., diciembre de 2026</div>
</div>
<h2 class="toc">TABLA DE CONTENIDO</h2>
<ul class="toc">{''.join(toc)}</ul>
{''.join(cuerpo)}
</body></html>"""


def navegador():
    for c in (r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
              r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
              r'C:\Program Files\Google\Chrome\Application\chrome.exe',
              '/usr/bin/google-chrome', '/usr/bin/chromium'):
        if os.path.exists(c):
            return c
    sys.exit('No encontré Edge ni Chrome para convertir a PDF.')


def a_pdf(html_txt, pdf):
    with open(HTML_SALIDA, 'w', encoding='utf-8', newline='\n') as f:
        f.write(html_txt)
    url = 'file:///' + HTML_SALIDA.replace('\\', '/')
    subprocess.run([navegador(), '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={pdf}', url], check=True, capture_output=True, timeout=180)


def paginas_de_secciones(pdf):
    from pypdf import PdfReader
    textos = [p.extract_text() or '' for p in PdfReader(pdf).pages]
    res = {}
    for sid, num, titulo, _ in SECCIONES:
        clave = re.sub(r'\s+', ' ', f'{num}. {titulo}')
        for i, t in enumerate(textos[2:], start=3):  # portada y tabla de contenido no cuentan
            if clave in re.sub(r'\s+', ' ', t):
                res[sid] = i
                break
    return res


if __name__ == '__main__':
    os.makedirs(os.path.dirname(PDF_SALIDA), exist_ok=True)
    a_pdf(construir(), PDF_SALIDA)
    pags = paginas_de_secciones(PDF_SALIDA)
    a_pdf(construir(pags), PDF_SALIDA)
    faltan = [sid for sid, *_ in SECCIONES if sid not in pags]
    print('PDF:', PDF_SALIDA)
    print('Páginas:', pags, '| sin ubicar:', faltan)
