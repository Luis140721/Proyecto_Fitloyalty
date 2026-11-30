# Entrega de T6: informe de cierre y presentación

Los archivos que se presentan están en la carpeta [`Documentación/`](../../Documentación), junto a los demás documentos oficiales del proyecto:

| Archivo | Qué es |
|---|---|
| `Documentación/Informe de Cierre T6 FitLoyalty.pdf` | Informe con los 15 ítems de la Lista de Chequeo T6: qué pide cada uno, qué hicimos, dónde se comprueba y el resultado. Incluye la prueba de humo del 2026-11-30, lo que pasa a T7, un glosario y la fuente de cada cifra |
| `Documentación/Presentación T6 FitLoyalty.pptx` | Presentación de la sustentación (15 diapositivas, con notas para quien presenta) |
| `Documentación/Presentación T6 FitLoyalty.pdf` | La misma presentación en PDF, para verla en GitHub sin PowerPoint |

## Cómo se generan

Los dos documentos salen de scripts de esta carpeta, para que las cifras se puedan revisar y actualizar en un solo lugar:

```bash
# Informe: escribe el HTML y lo convierte a PDF con Edge o Chrome (sin ventana)
python docs/entrega-t6/informe.py

# Presentación: escribe el .pptx con python-pptx
python docs/entrega-t6/presentacion.py
```

El PDF de la presentación se exporta desde PowerPoint («Guardar como» → PDF).

Requisitos: Python 3 con `pypdf` y `python-pptx`, y Microsoft Edge o Google Chrome instalado.

## De dónde salen las cifras

La sección 13 del informe, «Fuentes de las cifras», dice de qué archivo del repositorio sale cada número. Las principales:

- Requisitos: [`docs/matriz-requisitos.md`](../matriz-requisitos.md).
- Pruebas y cobertura: [`docs/pruebas/reporte-ejecucion-2026-11-22.md`](../pruebas/reporte-ejecucion-2026-11-22.md) y [`docs/pruebas/evidencias/`](../pruebas/evidencias).
- Defectos: [`docs/pruebas/defectos.md`](../pruebas/defectos.md).
- Cierre y T7: [`docs/cierre/`](../cierre).
