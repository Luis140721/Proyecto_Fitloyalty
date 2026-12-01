# Documentación de FitLoyalty

**Toda la documentación del proyecto está en esta carpeta.** Fuera de ella solo quedan los archivos que GitHub y las herramientas buscan en un lugar fijo:
- el [README principal](../README.md), con el resumen del proyecto, cómo arrancarlo y la sección de pruebas;
- [CONTRIBUTING](../CONTRIBUTING.md), con la forma de trabajar en equipo;
- los README de cada parte del código: [e2e](../e2e/README.md) y [app del miembro](../fitloyalty_cliente/README.md).
- la [matriz de rotación del bootcamp de pruebas](../docs/matriz-rotacion.md), en `docs/matriz-rotacion.md`, porque el bootcamp exige esa ruta exacta y los correos al profesor la enlazan.

## Entrega de T6

| Documento | Qué es |
|---|---|
| [Informe de Cierre T6 FitLoyalty.pdf](Informe%20de%20Cierre%20T6%20FitLoyalty.pdf) | El documento oficial de la entrega. Para cada uno de los 15 ítems de la Lista de Chequeo T6 dice qué pide, qué hicimos, dónde se comprueba y el resultado |
| [Documentos de la Lista de Chequeo T6 FitLoyalty.pdf](Documentos%20de%20la%20Lista%20de%20Chequeo%20T6%20FitLoyalty.pdf) | **Todos los documentos de la lista en uno solo, completos.** Para cada ítem, el texto oficial de lo que pide y el texto completo de cada documento que lo cumple, sin resumir |
| [Presentación T6 FitLoyalty.pdf](Presentación%20T6%20FitLoyalty.pdf) | La presentación de la sustentación (10 diapositivas) |
| [Presentación T6 FitLoyalty.pptx](Presentación%20T6%20FitLoyalty.pptx) | La misma presentación en PowerPoint, con notas para quien presenta |
| [Guion Sustentación T6 FitLoyalty.pdf](Guion%20Sustentación%20T6%20FitLoyalty.pdf) | Guion de la sustentación: quién presenta cada diapositiva, qué decir, la demo y las preguntas probables del jurado. El original está en [`cierre-t6/guion-sustentacion-t6.md`](cierre-t6/guion-sustentacion-t6.md) |
| [`entrega-t6/`](entrega-t6/) | Cómo se generan el informe, los documentos completos, el guion en PDF y las notas de la presentación |

### Lista de chequeo T6: dónde está cada ítem

| Ítem | Qué pide | Dónde está |
|---|---|---|
| 1 | Visión de cierre: qué queda terminado y qué pasa a T7 | [`cierre-t6/vision-cierre-t6-t7.md`](cierre-t6/vision-cierre-t6-t7.md) |
| 2 | Al menos 2 sprints con retrospectiva y reflexión sobre las pruebas | [`cierre-t6/retrospectivas.md`](cierre-t6/retrospectivas.md) |
| 3 | El backend arranca sin errores, y cada uno de sus 17 módulos tiene su responsabilidad y funciona por separado | [`cierre-t6/deuda-tecnica.md`](cierre-t6/deuda-tecnica.md), secciones 4 y 5 |
| 4 | Validación de datos, JWT e instalación desde cero | [README principal](../README.md), la plantilla [`backend/.env.example`](../backend/.env.example) (con una prueba que la mantiene completa) y [`evidencias/rqnf-08-portabilidad.md`](evidencias/rqnf-08-portabilidad.md) |
| 5 | Diagrama de arquitectura y demo de punta a punta | [`arquitectura-y-api/arquitectura.md`](arquitectura-y-api/arquitectura.md) |
| 6 | Bonificación IoT | No aplica: el proyecto no tiene componente IoT |
| 7 | Plan de pruebas con ambiente separado | [`pruebas/plan-de-pruebas.md`](pruebas/plan-de-pruebas.md) |
| 8 | Matriz de al menos 20 casos de prueba | [`pruebas/matriz-casos-prueba.md`](pruebas/matriz-casos-prueba.md) |
| 9 | Pruebas unitarias (≥ 50 % del módulo crítico) y colección Postman | [`pruebas/resultados-de-ejecucion/`](pruebas/resultados-de-ejecucion/) y [`pruebas/postman/`](pruebas/postman/) |
| 10 | Reporte de ejecución y defectos con severidad y estado | [`pruebas/reporte-ejecucion-2026-11-22.md`](pruebas/reporte-ejecucion-2026-11-22.md) y los [issues de GitHub con la etiqueta `bug`](https://github.com/Luis140721/Proyecto_Fitloyalty/issues?q=label%3Abug) |
| 11 | Al menos 2 defectos con el ciclo detectar → corregir → verificar | [`pruebas/defectos.md`](pruebas/defectos.md) |
| 12 | README con sección de pruebas y API documentada | [README principal, sección Pruebas](../README.md#pruebas), [`arquitectura-y-api/rutas-de-la-api.md`](arquitectura-y-api/rutas-de-la-api.md) y [`arquitectura-y-api/openapi.json`](arquitectura-y-api/openapi.json) |
| 13 | Commits que separan construir de corregir | [CONTRIBUTING](../CONTRIBUTING.md) y el historial de `develop` |
| 14 | Linter sin errores críticos y sin regresiones respecto a T5 | [`evidencias/t6-linter.md`](evidencias/t6-linter.md), con la sección «Sin regresiones respecto a T5» |
| 15 | Comparación de los 4 backends y deuda técnica priorizada | [`cierre-t6/deuda-tecnica.md`](cierre-t6/deuda-tecnica.md) |

Las pruebas de humo en producción del 30 de noviembre y del 1 de diciembre están en [`evidencias/prueba-humo-2026-11-30.md`](evidencias/prueba-humo-2026-11-30.md).

## Documentos oficiales (en esta misma carpeta)

| Archivo | Qué es |
|---|---|
| [Product Backlog FitLoyalty.xlsx](Product%20Backlog%20FitLoyalty.xlsx) | Backlog del producto |
| [Plantilla historias de usuario.xlsx](Plantilla%20historias%20de%20usuario.xlsx) | Historias de usuario con sus criterios de aceptación |
| [FitLoyalty Casos de Uso.xlsx](FitLoyalty%20Casos%20de%20Uso.xlsx) | Casos de uso |
| [Matriz Priorizacion FitLoyalty.xlsx](Matriz%20Priorizacion%20FitLoyalty.xlsx) | Matriz de priorización |
| [Estimacion Costos FitLoyalty.xlsx](Estimacion%20Costos%20FitLoyalty.xlsx) | Estimación de costos |
| [Calculo de horas FitLoyalty.xlsx](Calculo%20de%20horas%20FitLoyalty.xlsx) | Cálculo de horas |
| [Daily Scrum FitLoyalty.xlsx](Daily%20Scrum%20FitLoyalty.xlsx) | Registro del daily scrum |
| [Propuesta Tecnica FitLoyalty.pdf](Propuesta%20Tecnica%20FitLoyalty.pdf) | Propuesta técnica |
| [Proyecto FitLoyalty.docx](Proyecto%20FitLoyalty.docx) | Documento original del proyecto. La versión con los requisitos al día está en [`requisitos/`](requisitos/) |

## Carpetas

| Carpeta | Qué hay |
|---|---|
| [`cierre-t6/`](cierre-t6/) | Cierre de T6: [visión T6 → T7](cierre-t6/vision-cierre-t6-t7.md), [retrospectivas](cierre-t6/retrospectivas.md), [deuda técnica y comparación de los 4 backends](cierre-t6/deuda-tecnica.md) y [estado de las 53 historias de Azure](cierre-t6/estado-historias.md) |
| [`requisitos/`](requisitos/) | [Matriz de requisitos](requisitos/matriz-de-requisitos.md), [estado de cada requisito con su evidencia](requisitos/estado-de-requisitos.md), el Excel de avance y el documento del proyecto con los requisitos al día |
| [`pruebas/`](pruebas/README.md) | Todo el proceso de pruebas: plan, matriz de casos, colección Postman, reporte de ejecución, defectos, resultados de cada corrida y el plan del bootcamp de pruebas. La matriz de rotación del bootcamp está en [`docs/matriz-rotacion.md`](../docs/matriz-rotacion.md) |
| [`evidencias/`](evidencias/) | Una evidencia por requisito (RQF y RQNF), con capturas; la prueba de humo y el linter de T6 |
| [`arquitectura-y-api/`](arquitectura-y-api/) | [Arquitectura y guion de la demo](arquitectura-y-api/arquitectura.md), [las 94 rutas de la API](arquitectura-y-api/rutas-de-la-api.md), la especificación [OpenAPI](arquitectura-y-api/openapi.json), el [mapa de la base de datos](arquitectura-y-api/mapa-de-la-base-de-datos.md), la [guía del código](arquitectura-y-api/guia-del-codigo.md) y la [decisión del QR dinámico](arquitectura-y-api/decision-0001-qr-dinamico-del-miembro.md) |
| [`guias/`](guias/) | Cómo correr el proyecto: [sin Docker](guias/como-correr-sin-docker.md) y [con Docker](guias/como-correr-con-docker.md) |
| [`gestion-del-proyecto/`](gestion-del-proyecto/) | [Plan de trabajo](gestion-del-proyecto/plan-de-trabajo.md) y versiones de trabajo de las historias de usuario, con capturas del tablero de Azure |
| [`sustentacion-junio-2026/`](sustentacion-junio-2026/) | Guion, guía de estudio y evidencias de la sustentación de junio de 2026 |
| [`entrega-t6/`](entrega-t6/) | Scripts que generan el informe de cierre y las notas de la presentación |
| [`archivo/`](archivo/) | Versiones anteriores que se conservan por historia |
