# -*- coding: utf-8 -*-
"""Agrega las notas para quien presenta a la presentación de T6 exportada de Gamma.

La presentación se diseña en Gamma y se exporta a PowerPoint; la exportación no
lleva notas, así que se agregan con este script:

    python Documentación/entrega-t6/notas.py "Documentación/Presentación T6 FitLoyalty.pptx"

Sin segundo argumento, reescribe el mismo archivo. Requiere python-pptx.
Una nota por diapositiva, en orden; si cambia el número de diapositivas, el
script se detiene en vez de poner notas donde no van.
"""
import sys
from pptx import Presentation

NOTAS = [
    # 1. Portada
    'Equipo y ficha. FitLoyalty en una frase: un sistema para que los gimnasios pequeños lleven a sus miembros, '
    'sus pagos y sus ingresos, y no los pierdan. La presentación sigue la Lista de Chequeo T6; el detalle y las '
    'evidencias están en el informe de cierre en PDF, en la carpeta Documentación del repositorio.',
    # 2. Qué es y cómo está construido
    'El problema: los gimnasios de barrio no saben a tiempo quién dejó de venir o quién está por vencer. '
    'FitLoyalty tiene tres partes: el panel web para el dueño y recepción, la app para el miembro y la API que '
    'guarda todo y aplica las reglas. Cada cambio pasa 6 revisiones automáticas antes de entrar, y UptimeRobot '
    'revisa cada 5 minutos que la API responda. El diagrama completo está en Documentación/arquitectura-y-api/arquitectura.md.',
    # 3. Cifras
    '14 de 15 ítems entregados; el ítem 6 no aplica '
    'porque el proyecto no tiene componente IoT. 40 de 40 requisitos. 2.512 pruebas en verde en la re-ejecución '
    'del 23 de noviembre. El check-in, el módulo crítico, tiene 97,45 % de cobertura; la lista pide 50 %. 100 % de '
    'disponibilidad de 5:00 a 22:00 la semana del 23 al 29 de noviembre. 10 defectos registrados y 9 verificados.',
    # 4. D1
    'Ítem 1: la visión de cierre dice qué quedó terminado y qué pasa a T7, con prioridad P1, P2 y P3 '
    '(Documentación/cierre-t6/vision-cierre-t6-t7.md). Ítem 2: retrospectivas de los Sprints 8 y 9 con la opinión de los tres '
    'integrantes y lo que aprendimos sobre las pruebas (Documentación/cierre-t6/retrospectivas.md).',
    # 5. D2, cada módulo con su responsabilidad
    'Ítem 3: pide que cada funcionalidad del backend tenga su responsabilidad aparte y funcione de forma '
    'independiente. El backend tiene 17 módulos, uno por funcionalidad, cada uno en su archivo de rutas. Los 17 tienen '
    'pruebas que los levantan solos, sin los demás; por ejemplo, auth-rutas.test.js monta solo el de autenticación. '
    'Las tareas programadas corren aparte: si fallan al arrancar, la API sigue funcionando. Arranca sin errores en el '
    'CI de cada PR, en Docker desde cero y en producción. La tabla lo compara con los otros tres backends del '
    'programa. El detalle está en las secciones 4 y 5 de Documentación/cierre-t6/deuda-tecnica.md.',
    # 6. D2, seguro e instalable
    'Ítem 4: zod revisa cada dato y responde 400 diciendo qué campo falló; JWT con roles para el personal y el '
    'miembro; se instaló desde cero con Docker y los .env.example el 26 de noviembre, y el 1 de diciembre '
    'backend/.env.example quedó con todas las variables que lee el backend, con una prueba que falla si falta una. Ítem 5: diagrama de '
    'arquitectura y guion de demo de 15 pasos, más 44 pruebas automáticas de punta a punta. Ítem 6: no hay '
    'componente IoT.',
    # 7. D3
    'Ítems 7 a 9: el plan dice qué se prueba, en qué niveles y en un ambiente aparte, con una base de pruebas en el '
    'puerto 5433. La matriz tiene 29 casos, automatizados en Postman. Ítems 10 y 11: los defectos están en GitHub '
    'Issues con etiquetas de severidad y de estado; hay 7 ciclos completos y 2 verificaciones. En el ejemplo D-06, '
    'quien verificó no fue quien corrigió.',
    # 8. D4 y D5
    'Ítem 12: el README tiene la sección de pruebas, y una prueba falla si el código y la documentación de la API '
    'dejan de coincidir. Ítem 13: feat para construir y fix para corregir; desde octubre de 2026 siguen la '
    'convención, salvo 5 «Revert» que crea git. Ítem 14: ESLint con 0 errores, revisado en cada PR; y sin regresiones: '
    'las 251 pruebas del backend de octubre, corridas contra el código de hoy, pasan 228, y las 23 restantes son cambios '
    'hechos a propósito, cada uno con su commit. Ítem 15: la '
    'comparación de los cuatro backends y la deuda técnica priorizada están en Documentación/cierre-t6/deuda-tecnica.md.',
    # 9. Prueba de humo y T7
    'La prueba de humo es un recorrido rápido por el sistema publicado. Lo principal funcionó. Varios hallazgos del '
    'panel y de la página de inicio se corrigieron el mismo día en el PR #146, que está en producción desde la release 5 '
    '(#147); el 1 de diciembre se repitió la prueba, solo mirando, y los arreglos que se ven en pantalla ya están en '
    'el panel publicado. '
    'Lo que exige cambiar el servidor o la app del celular, y algunos detalles del panel, pasa a T7. El registro está en Documentación/evidencias/prueba-humo-2026-11-30.md y la lista '
    'priorizada, en la sección 4 de Documentación/cierre-t6/vision-cierre-t6-t7.md.',
    # 10. Gracias
    'Idea principal: el sistema está construido, probado y en producción, y lo que falta está escrito y '
    'priorizado. Si piden ver algo, abrir el informe de cierre en PDF (carpeta Documentación) o el panel en '
    'producción.',
]

entrada = sys.argv[1]
salida = sys.argv[2] if len(sys.argv) > 2 else entrada
prs = Presentation(entrada)
assert len(prs.slides) == len(NOTAS), (len(prs.slides), len(NOTAS))
for diapositiva, nota in zip(prs.slides, NOTAS):
    diapositiva.notes_slide.notes_text_frame.text = nota
prs.save(salida)
print('notas en', len(NOTAS), 'diapositivas')
