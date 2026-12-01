# Entrega de T6: informe de cierre, documentos completos y presentación

Los archivos que se presentan están en la carpeta [`Documentación/`](..), junto a los demás documentos oficiales del proyecto:

| Archivo | Qué es |
|---|---|
| `Documentación/Informe de Cierre T6 FitLoyalty.pdf` | Informe con los 15 ítems de la Lista de Chequeo T6: qué pide cada uno, qué hicimos, dónde se comprueba y el resultado. Incluye las pruebas de humo del 2026-11-30 y del 2026-12-01, lo que pasa a T7, un glosario y la fuente de cada cifra |
| `Documentación/Documentos de la Lista de Chequeo T6 FitLoyalty.pdf` | El texto completo, sin resumir, de cada documento con el que se cumple la lista, ítem por ítem. El informe resume; este reúne los originales, con dos anexos: la prueba de humo y el historial completo de commits |
| `Documentación/Presentación T6 FitLoyalty.pptx` | Presentación de la sustentación (10 diapositivas, con notas para quien presenta) |
| `Documentación/Presentación T6 FitLoyalty.pdf` | La misma presentación en PDF, para verla en GitHub sin PowerPoint |
| `Documentación/Guion Sustentación T6 FitLoyalty.pdf` | Guion de la sustentación: quién presenta cada diapositiva, qué decir, la demo y las preguntas probables del jurado. Sale de `Documentación/cierre-t6/guion-sustentacion-t6.md` |

## Cómo se generan

El informe sale de un script de esta carpeta, para que las cifras se puedan revisar y actualizar en un solo lugar:

```bash
# Informe: escribe el HTML y lo convierte a PDF con Edge o Chrome (sin ventana)
python Documentación/entrega-t6/informe.py

# Documentos completos: copia del repositorio el texto de cada documento de la lista
python Documentación/entrega-t6/documentos-completos.py

# Guion de la sustentación: convierte cierre-t6/guion-sustentacion-t6.md a PDF
python Documentación/entrega-t6/guion.py
```

`documentos-completos.py` lee los archivos al generar el PDF, así que hay que volver a correrlo cada vez que cambie uno de ellos. La lista de defectos la consulta en GitHub con `gh`, y los diagramas los dibuja con mermaid.js, que carga desde internet.

La presentación se diseñó en [Gamma](https://gamma.app) con las mismas cifras del informe y se exportó a PowerPoint y a PDF. La exportación no trae notas: las notas para quien presenta están en `notas.py`, que las agrega al `.pptx`:

```bash
python Documentación/entrega-t6/notas.py "Documentación/Presentación T6 FitLoyalty.pptx"
```

Si cambia una cifra, se corrige en el informe, en Gamma y en `notas.py`; luego se exportan de nuevo el PDF y el `.pptx` desde Gamma y se vuelven a agregar las notas.

Requisitos: Python 3 con `pypdf`, `python-pptx` y `markdown`, Microsoft Edge o Google Chrome, y la CLI `gh` con sesión iniciada.

## De dónde salen las cifras

La sección 13 del informe, «Fuentes de las cifras», dice de qué archivo del repositorio sale cada número. Las principales:

- Requisitos: [`Documentación/requisitos/matriz-de-requisitos.md`](../requisitos/matriz-de-requisitos.md).
- Pruebas y cobertura: [`Documentación/pruebas/reporte-ejecucion-2026-11-22.md`](../pruebas/reporte-ejecucion-2026-11-22.md) y [`Documentación/pruebas/resultados-de-ejecucion/`](../pruebas/resultados-de-ejecucion).
- Defectos: [`Documentación/pruebas/defectos.md`](../pruebas/defectos.md).
- Cierre y T7: [`Documentación/cierre-t6/`](../cierre-t6).
