# -*- coding: utf-8 -*-
"""Convierte el guion de la sustentación de T6 (Markdown) a PDF con Edge o Chrome sin ventana.

    python Documentación/entrega-t6/guion.py

Lee Documentación/cierre-t6/guion-sustentacion-t6.md y escribe
Documentación/Guion Sustentación T6 FitLoyalty.pdf. Hay que volver a correrlo
cada vez que cambie el guion. Requiere `markdown` y `pypdf`.
"""
import os
import re
import subprocess
import sys
import urllib.parse

import markdown

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
GUION = os.path.join(RAIZ, 'Documentación', 'cierre-t6', 'guion-sustentacion-t6.md')
HTML_SALIDA = os.path.join(AQUI, 'guion-sustentacion-t6.html')
PDF_SALIDA = os.path.join(RAIZ, 'Documentación', 'Guion Sustentación T6 FitLoyalty.pdf')
# Los enlaces relativos del guion no sirven dentro del PDF: apuntan a GitHub.
BASE = 'https://github.com/Luis140721/Proyecto_Fitloyalty/blob/develop/Documentación/cierre-t6/'

CSS = """
@page { size: A4; margin: 16mm 15mm 16mm 15mm; }
* { box-sizing: border-box; }
body { font-family: 'Segoe UI', Arial, sans-serif; font-size: 10.2pt; line-height: 1.42; color: #1f2328; }
h1 { font-size: 21pt; margin: 0 0 4px; color: #0b3d6b; border-bottom: 3px solid #0b3d6b; padding-bottom: 6px; }
h2 { font-size: 13.5pt; margin: 20px 0 8px; color: #0b3d6b; border-bottom: 1px solid #c9d6e3; padding-bottom: 3px;
     break-after: avoid; page-break-after: avoid; }
p { margin: 6px 0; }
a { color: #0b5cad; text-decoration: none; }
code { font-family: Consolas, monospace; font-size: 9pt; background: #eef2f6; padding: 1px 4px; border-radius: 3px; }
blockquote { margin: 8px 0; padding: 8px 12px; background: #f2f7fc; border-left: 4px solid #2b7bc9; border-radius: 0 6px 6px 0;
             break-inside: avoid; page-break-inside: avoid; }
blockquote p { margin: 4px 0; }
table { border-collapse: collapse; width: 100%; margin: 8px 0 12px; font-size: 9.5pt;
        break-inside: avoid; page-break-inside: avoid; }
tr { break-inside: avoid; page-break-inside: avoid; }
th { background: #0b3d6b; color: #fff; text-align: left; padding: 5px 7px; }
td { border: 1px solid #c9d6e3; padding: 5px 7px; vertical-align: top; }
tr:nth-child(even) td { background: #f7f9fb; }
ul { margin: 6px 0; padding-left: 20px; }
li { margin: 3px 0; }
em { color: #5a3e00; }
p.nota { background: #fff8e6; border-left: 4px solid #e0a100; padding: 6px 10px; border-radius: 0 6px 6px 0;
         break-inside: avoid; page-break-inside: avoid; }
p.nota em { font-weight: 600; }
p.quien { margin: 12px 0 2px; color: #0b3d6b; break-after: avoid; page-break-after: avoid; }
strong { color: #10253a; }
"""


def enlace(m):
    etiqueta, destino = m.group(1), m.group(2)
    if re.match(r'^(https?:|#)', destino):
        return m.group(0)
    ruta, _, ancla = destino.partition('#')
    absoluta = urllib.parse.urljoin(BASE, urllib.parse.unquote(ruta))
    absoluta = urllib.parse.quote(absoluta, safe=':/')
    return f'[{etiqueta}]({absoluta}{"#" + ancla if ancla else ""})'


def construir():
    texto = open(GUION, encoding='utf-8').read()
    texto = texto.replace('- [ ] ', '- ☐ ')  # casillas de «Antes de empezar»
    texto = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', enlace, texto)
    cuerpo = markdown.markdown(texto, extensions=['tables', 'sane_lists'])
    # Las notas «Si preguntan…» van en recuadro, y el nombre de quien habla queda pegado a su texto.
    cuerpo = cuerpo.replace('<p><em>', '<p class="nota"><em>')
    cuerpo = re.sub(r'<p><strong>(\w+):</strong></p>', r'<p class="quien"><strong>\1:</strong></p>', cuerpo)
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Guion de la sustentación de T6 — FitLoyalty</title>
<style>{CSS}</style></head>
<body>{cuerpo}</body></html>"""


def navegador():
    for c in (r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
              r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
              r'C:\Program Files\Google\Chrome\Application\chrome.exe',
              '/usr/bin/google-chrome', '/usr/bin/chromium'):
        if os.path.exists(c):
            return c
    sys.exit('No encontré Edge ni Chrome para convertir a PDF.')


if __name__ == '__main__':
    with open(HTML_SALIDA, 'w', encoding='utf-8', newline='\n') as f:
        f.write(construir())
    url = 'file:///' + HTML_SALIDA.replace('\\', '/')
    subprocess.run([navegador(), '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    f'--print-to-pdf={PDF_SALIDA}', url], check=True, capture_output=True, timeout=180)
    from pypdf import PdfReader
    print('PDF:', PDF_SALIDA, '| páginas:', len(PdfReader(PDF_SALIDA).pages))
