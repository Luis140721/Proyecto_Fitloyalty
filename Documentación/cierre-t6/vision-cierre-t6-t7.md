# Visión de cierre: qué queda terminado en T6 y qué se lleva a T7

Documento de cierre de T6 — 2026-11-23, actualizado el 2026-11-25, el 2026-11-29, el 2026-11-30 y el 2026-12-01

> **Criterio que cubre (lista T6, ítem 1, D1):** «Visión de cierre documentada: qué queda terminado en T6 y qué se lleva a T7, de forma honesta.»
>
> **Base:** `develop` @ `5119059` y `main` @ `eb39adb` (release 4, desplegada el 2026-11-29); la release 5 (#147) se fusionó en `main` el 2026-12-01 (`c8e7e72`). Las cifras de las pruebas son las del workflow `tests` en `develop` @ `799eb60` (2026-11-25, run 45692786821). Lo demás sale de `Documentación/requisitos/estado-de-requisitos.md`, `Documentación/requisitos/matriz-de-requisitos.md`, las evidencias de `Documentación/evidencias/`, los PR e issues de GitHub y los documentos de `Documentación/pruebas/`.

## 1. Resumen en cinco líneas

1. **Requisitos:** 40 en total (22 RF y 18 RNF), **los 40 Implementados (100 %)** desde la actualización del 2026-11-29 de `Documentación/requisitos/estado-de-requisitos.md`. Los dos últimos fueron RQNF-04 (3 de 3 personas sin formación técnica registraron el ingreso en 2 interacciones) y RQNF-02 (la semana del 23 al 29 de noviembre cerró sin caídas en el horario operativo).
2. **Pruebas:** seis checks obligatorios en `main` y `develop` (`rama`, `backend`, `frontend`, `integracion`, `e2e`, `evidencia-individual`), con umbral de cobertura y linter. 10 defectos registrados: 9 verificados y cerrados y 1 en corrección, con 7 ciclos detectar → corregir → verificar.
3. **Producción:** la release 4 (#136) se fusionó en `main` el 2026-11-29 a las 22:01 y Santiago la desplegó en Render esa noche. La release 5 (#147), con los arreglos del panel que pidió la prueba de humo del 2026-11-30, se fusionó el 2026-12-01 a las 04:38; Vercel publicó el panel automáticamente y la API de Render no cambia. Ese mismo día se repitió la prueba de humo en el panel, solo mirando, y los arreglos que se pueden ver sin cambiar datos ya están en producción. Producción queda congelada hasta la sustentación.
4. **`develop` y `main`:** con la release 5, todo lo que estaba en `develop` llegó a `main`, incluidos el arreglo del #98 (#141) y los documentos de defectos y de cierre (#140, #144 y este).
5. **A T7 pasan:** el #99 (arreglo en los PR #142 y #143, abiertos), lo pendiente de seguridad y despliegue, las historias a medias y los documentos que pide T7 (manuales, implantación, capacitación, mantenimiento).

## 2. Qué queda terminado y entregado en T6

### 2.1 Requisitos

Estado en `Documentación/requisitos/matriz-de-requisitos.md` (2026-11-29).

| Bloque | Requisitos | Estado | PR principales | Evidencia |
|---|---|---|---|---|
| Usuarios y sesión | RQF-01, RQF-02, RQF-17, RQF-19, RQF-22 | Implementados | #18, #19, #15, #21, #28, #120, #133 | `Documentación/requisitos/matriz-de-requisitos.md`, filas RQF-01, 02, 17, 19 y 22 |
| Miembros y membresías | RQF-03, RQF-04, RQF-14, RQF-20, RQF-21 | Implementados | #17, #30, #10, #55, #137 | Filas RQF-03, 04, 14, 20 y 21 |
| Check-in | RQF-05, RQF-06, RQNF-01 | Implementados | #23, #56, #109, #40 | `Documentación/evidencias/rqnf-01-checkin.md` (p95 de 13 ms con 200 miembros frente al límite de 2 s) |
| Dashboard | RQF-07, RQF-18 | Implementados | #16, #22, #131 | Filas RQF-07 y 18 |
| Retención y campañas | RQF-08, RQF-09, RQF-10 | Implementados | #39, #73 (cierra #24), #100, #104, #134 | `Documentación/evidencias/rqf-09-registro-envio.md`, `Documentación/evidencias/rqf-10-12-qr-dinamico.md` |
| Gamificación | RQF-11, RQF-12 | Implementados | #32, #100, #104 | Filas RQF-11 y 12 |
| Contrato, app del miembro y prueba gratuita | RQF-13, RQF-15, RQF-16 | Implementados (RQF-13 con limitación de despliegue, ver 4.3) | #9, #10, #122, #129, #133 | Filas RQF-13, 15 y 16 |
| Calidad, seguridad y despliegue | RQNF-03, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15 | Implementados | #11, #14, #27, #28, #33, #41, #71, #72, #130, #132, #138 | `Documentación/evidencias/rqnf-06-navegadores.md` (45 de 45 en Chrome, Edge y Firefox), `Documentación/evidencias/rqnf-08-portabilidad.md` (imágenes de Docker desde cero) |
| Cumplimiento legal | RQNF-17, RQNF-18 | Implementados | #102 | `Documentación/evidencias/rqnf-17-datos-sensibles-menores.md`, `Documentación/evidencias/rqnf-18-contrato-consumidor.md` |
| Cumplimiento legal | RQNF-16 (Ley 2300 de 2023) | Implementado, en producción desde la release 4 | #108, #116, #121 | `Documentación/evidencias/rqnf-16-ley-2300.md`, `Documentación/evidencias/rqnf-16-pruebas-bootcamp.md` |
| Usabilidad | RQNF-04 | Implementado (2026-11-29) | #56, #109; protocolo de Daniel en el #53 | `Documentación/evidencias/rqnf-04-usabilidad.md`: 3 de 3 personas en 2 interacciones, en 45,07 s, 18 s y 40 s, sin ayuda y con el método MANUAL |
| Disponibilidad | RQNF-02 | Implementado (2026-11-29) | #42, #70, #119, #121 | `Documentación/evidencias/rqnf-02-disponibilidad.md`: 0 minutos caídos de 7.140 en el horario de la semana del 23 al 29 de noviembre (100 %) |

RQNF-16 tuvo seis revisiones independientes en su PR (#108), la última sin bloqueos, y los 6 checks en verde.

### 2.2 Pruebas

| Qué | Dato | Fuente |
|---|---|---|
| Checks obligatorios en `main` y `develop` | `rama`, `backend`, `frontend`, `integracion`, `e2e` y `evidencia-individual` | Regla de rama (consultada el 2026-11-23); el #113 comprobó que un test roto en cada capa bloquea la fusión |
| Umbral de cobertura del backend | sentencias 90, ramas 84, funciones 89, líneas 91 | `backend/jest.config.js:35-37` |
| CI de `develop` @ `799eb60` (2026-11-25) | backend 1492 pasan (263 de integración se saltan en ese job), con 95,15 % de líneas, 87,76 % de ramas y 93,09 % de funciones; integración 283 de 283; panel 983 de 983, con 92,34 % de líneas, 93,37 % de ramas y 93,72 % de funciones; E2E 44 de 44, sin saltadas ni inestables | Workflow `tests`, run 45692786821 |
| Linter | ESLint en el backend y el panel, sin errores, en el CI (ítem 14) | #130, `Documentación/evidencias/t6-linter.md` |
| Plan, matriz de 29 casos, colección Postman, reporte y defectos | 1.946 pruebas distintas el 2026-11-22 (2.512 en la re-ejecución del 23), 1 falla (CP-12, defecto #117, corregido en el #83 y verificado el 2026-11-23) | Daniel, #118 y #124: `Documentación/pruebas/reporte-ejecucion-2026-11-22.md` y `Documentación/pruebas/defectos.md` |
| Defectos en GitHub Issues | 10 registrados con etiqueta de severidad y estado: 9 verificados y cerrados (#24, #80, #87, #88, #89, #95, #98, #111 y #117) y 1 en corrección (#99, con su arreglo en los PR #142 y #143) | `gh issue list --label bug`; tabla en `Documentación/pruebas/defectos.md` |
| Ciclos detectar → corregir → verificar | 7 completos: #80 y #24 (re-ejecución del 2026-11-22); D-03 (#87), D-05 (#89), D-08 (#111) y D-09 (#88), verificados por Daniel el 2026-11-29 (#140); y D-06 (#98), corregido por Daniel y verificado por Santiago el 2026-11-29 (#144). Además, 2 verificaciones de arreglos que ya existían (#117 y #95) | `Documentación/pruebas/defectos.md` |
| Usabilidad | 3 sesiones con personas sin formación técnica (2026-11-26 y 2026-11-29): las 3 en 2 interacciones | `Documentación/evidencias/rqnf-04-usabilidad.md` |
| Mutaciones y revisiones independientes | En RQNF-16: 155 cambios temporales para comprobar que cada prueba nueva falla (40 en backend y 115 en el panel), y seis revisiones independientes del #108 | `Documentación/evidencias/rqnf-16-pruebas-bootcamp.md`, `Documentación/evidencias/rqnf-16-ley-2300.md` |

### 2.3 Producción

| Release | PR | Fecha en `main` | Qué llevó |
|---|---|---|---|
| 1 | #45 | 2026-11-20 | Todo lo fusionado en `develop` hasta `55923b6` |
| 2 | #112 | 2026-11-22 | Bootcamp de pruebas (#48), campañas y retos (#100, #104), requisitos legales RQNF-17 y 18 (#102), #109; migraciones 015, 016, 019 y 020 |
| 3 | #115 | 2026-11-23 | Fotos de la landing (#114) |
| 4 | #136 | 2026-11-29, 22:01 (`eb39adb`); desplegada en Render esa noche | RQNF-16 (#108, #116), contraseña de la app desde el panel (#122), panel con datos reales (#131), correcciones de cuentas, jobs y campañas (#120, #127 a #129, #132 a #134), ESLint en el CI (#130), miembros sin duplicados (#137), índices de producción (#138) y la especificación OpenAPI (#139); migraciones 017, 018 y 021 |
| 5 | #147 | 2026-12-01, 04:38 (`c8e7e72`); Vercel publicó el panel automáticamente y Render no se vuelve a desplegar, porque en el backend solo cambiaron comentarios y pruebas | Arreglos del panel de la prueba de humo (#146), reintentar si falla la red al comprobar la sesión (#141, D-06), los 4 archivos de prueba del ítem 3 (#154) y los documentos de cierre, el informe y la presentación (#140, #144, #145, #148 a #153) |

- **Panel:** https://fitloyalty-zeta.vercel.app · **API:** https://fitloyalty-api.onrender.com (`render.yaml`, `Documentación/evidencias/rqnf-02-disponibilidad.md`).
- **Release 4 comprobada desde afuera** el 2026-11-29 a las 23:30: `/api/health` responde con la base conectada, `/api/baja/x` responde `ENLACE_INVALIDO` y `POST /api/admin/campanas/1/reintentar` responde 401; las dos rutas solo existen desde la release 4. Santiago confirmó en el log de Render que la 017, la 018 y la 021 quedaron aplicadas.
- **Claves de Render:** con la release 4 se definió `QR_DINAMICO_SECRET` (ya se puede activar «Exigir QR dinámico») y se cambió la `JWT_SECRET`.
- **Render se despliega a mano:** el aviso de GitHub no le llega (ver #115), así que cada release con cambios de backend hay que desplegarla con «Manual Deploy → Deploy latest commit». Vercel despliega solo el panel.
- **Release 5 (#147), 2026-12-01:** llevó a `main` lo que entró a `develop` después de la release 4: #140 y #144 (documentos de defectos), #141 (arreglo del #98), este cierre, los arreglos del panel de la prueba de humo (#146), el informe, la presentación y la carpeta `Documentación` (#148 a #153) y los archivos de prueba del ítem 3 (#154). Del sistema cambia únicamente el panel web, que Vercel publica automáticamente.

## 3. Lo que se cerró antes de la entrega de T6

**Sustentación:** martes 2026-12-01.

| # | Qué | Estado | Responsable | Efecto en el avance |
|---|---|---|---|---|
| 1 | Marcar RQNF-16 en `estado.md`, la matriz, el Excel y el docx | **Hecho** (#121) | Luis (tarea L7) | 93,8 % → 96,3 % |
| 2 | RQNF-02 a Parcial con el primer día operativo completo (lunes 2026-11-23) | **Hecho** (#121) | Luis / Daniel | 96,3 % → 97,5 % |
| 3 | Las 3 sesiones de usabilidad del check-in manual (RQNF-04) | **Hecho:** P1 y P3 el 2026-11-26, P2 el 2026-11-29 | Luis, Santiago y Daniel, una cada uno | 97,5 % → 98,8 % |
| 4 | RQNF-02 a Implementado con la semana del 23 al 29 de noviembre | **Hecho:** 0 minutos caídos en el horario (100 %) | Luis (UptimeRobot) | 98,8 % → 100 % |
| 5 | Release 4: `develop` → `main` y despliegue a mano en Render | **Hecho** el 2026-11-29 | Luis fusionó el #136; Santiago lo aprobó y lo desplegó | — |
| 6 | Verificar y cerrar los defectos corregidos (#95, #117, #87, #88, #89, #111 y #98) | **Hecho** (#118, #140 y #144) | Daniel; el #98 lo verificó Santiago | — |
| 7 | Definir `QR_DINAMICO_SECRET` en Render | **Hecho** con la release 4 | Santiago | — |
| 8 | Prueba de humo en producción y congelar producción hasta la sustentación | **Hecha** el 2026-11-30 (`Documentación/evidencias/prueba-humo-2026-11-30.md`) y repetida el 2026-12-01 con la release 5, solo mirando: los arreglos del #146 que se ven en pantalla ya están en producción; el alta y la ficha los cubren sus pruebas automáticas. Producción queda congelada hasta la sustentación, salvo la release 5 (fila 9) | Luis | — |
| 9 | Release 5: `develop` → `main` con los arreglos del panel de la prueba de humo (#146) y el del #98 (#141) | **Hecho** el 2026-12-01 | Luis fusionó el #147; Daniel lo aprobó | — |

**Ítem 14 (linter):** ESLint corre en el CI sin errores en el backend y el panel (#130, `Documentación/evidencias/t6-linter.md`).

## 4. Qué se lleva a T7, priorizado

### 4.1 Criterio de prioridad

- **P1:** afecta datos reales, la seguridad o la operación diaria del gimnasio, o es requisito para que T7 empiece (la lista T7 pregunta si el sistema «está listo para ser entregado y operado por alguien que no perteneció al equipo»).
- **P2:** lo pide la lista T7 como documento o proceso y hoy no existe.
- **P3:** mejoras funcionales que no se alcanzan y que el gimnasio puede operar sin ellas.

### 4.2 Lista

| Prioridad | Qué pasa a T7 | Por qué (evidencia) | Ítem de la lista T7 |
|---|---|---|---|
| P1 | Despliegue confiable: despliegue automático de Render, servicio que no se duerma y horas gratuitas de Render (750 al mes) | #115 (Render no desplegó el release 2), issue #13 (plan gratuito, se duerme a los 15 minutos), `rqnf-02-disponibilidad.md` («Pendiente para completar D3», punto 3) | 5, 6 |
| P1 | Pendientes de seguridad: clave del QR con valor por defecto (A5), vigencia del token de 24 h en Render, cuentas de los gimnasios de ejemplo y la revocación de la contraseña de aplicación de Gmail que quedó en el historial (la `JWT_SECRET` ya se cambió); además, cabeceras de seguridad que faltan: el panel se puede mostrar dentro de otra página (no envía `X-Frame-Options` ni CSP) y la API anuncia `x-powered-by: Express` (prueba de humo del 2026-11-30) | Detalle y ubicación en `Documentación/cierre-t6/deuda-tecnica.md` | 3 |
| P1 | Hallazgos del servidor en la prueba de humo del 2026-11-30: fechas calculadas en hora UTC (de 7 p. m. a medianoche el servidor toma el día siguiente: un plan que vence ese día sale vencido en Check-in y en Miembros), token del miembro de 30 días que no se vuelve a revisar contra la base (un miembro desactivado sigue viendo la app), un celular repetido en varios miembros (la app entra con el más antiguo), «En riesgo» que cuenta miembros nuevos y congelados, y «Asistencia hoy» que cuenta entradas y no personas | Prueba de humo del 2026-11-30; los arreglos del panel que encontró salieron con la release 5 (#146) | 5 |
| P2 | Errores de la BD que se responden como 503 «intenta de nuevo» (#99), invitación con un correo de otro gimnasio (M21) y mensaje de campaña que puede repetirse si la base no vuelve a tiempo (B14) | El #99 tiene su arreglo en los PR #142 y #143, abiertos y pendientes de revisión; el #142 también arregla en parte M21 | 1, 11 |
| P2 | Documentos que T7 pide y hoy no existen: plan de implantación (migración, respaldo, contingencia), manual técnico, manual de usuario con capturas del sistema desplegado, plan de capacitación con ≥5 pruebas de aceptación, plan de mantenimiento, estándar de calidad (ISO 25010 u otro) y hoja de ruta a la etapa productiva | Lista T7, ítems 4, 7, 8, 12, 13, 14 y 17 | 4, 7, 8, 12, 13, 14, 17 |
| P2 | Historias a medias (HU-04, HU-20, HU-25, HU-34, HU-36, HU-37, HU-46, HU-49 y HU-52) y sin hacer (HU-33, HU-35, HU-38, HU-43, HU-44, HU-47, HU-48, HU-51 y HU-53): decidir cuáles se terminan y cuáles salen del alcance | El tablero de Azure y los Excel del backlog se actualizaron el 2026-11-24: 35 de 53 historias se pueden usar (66,0 %); `Documentación/cierre-t6/estado-historias.md` | 2 |
| P2 | Revisión de los textos legales por un abogado | `rqnf-16-ley-2300.md`, `rqnf-17-datos-sensibles-menores.md` y `rqnf-18-contrato-consumidor.md` lo recomiendan | 3 |
| P2 | Mantener al día la documentación de la API (`Documentación/arquitectura-y-api/rutas-de-la-api.md`, `Documentación/arquitectura-y-api/openapi.json`) y la colección Postman (#118) | Lista T7 | 15 |
| P3 | WhatsApp automático desde el servidor y QR de vinculación en el panel | Render no tiene Chrome (`render.yaml`, `Dockerfile`); el QR solo sale en los logs (issue #12); hosting en el issue #13 | 4 |
| P3 | Otros horarios de contacto a pedido del miembro (Ley 2300, art. 3) | No implementado (`rqnf-16-ley-2300.md`, «Límites y riesgos») | — |
| P3 | Etiquetas de comportamiento del miembro (HU-47 y HU-48) | El segmento ETIQUETA existe en la base pero la aplicación no tiene etiquetas (`Documentación/evidencias/rqf-10-12-qr-dinamico.md:58`) | 2 |
| P3 | Notificaciones push en la app | La bandeja se actualiza al abrir la app (matriz, fila RQF-12) | — |
| P3 | Hallazgos de la app del miembro en la prueba de humo del 2026-11-30: hora de los ingresos con 5 horas de diferencia, nombre del gimnasio que no aparece, perfil con «—» en datos guardados, membresía congelada que se ve «al día», campo «Código o NIT del gimnasio» que el servidor no usa y textos sin tilde; y el pago en línea del plan del gimnasio («Activar plan»), que no está construido; y detalles del panel: una campaña sin envíos queda como «ENVIADA», el campo «Días de prueba» de Configuración no se usa (la prueba gratis es de 14 días) y recepción ve botones que la API no le deja usar; además, dos detalles de presentación que se vieron al repetir la prueba el 2026-12-01: en «Invitaciones enviadas» un correo largo se parte en varias líneas, y en Miembros algunos nombres y correos se parten a mitad de palabra | Pruebas de humo del 2026-11-30 y del 2026-12-01 | — |

**Responsables y fechas:** se reparten al planear T7; en T6 no se fijaron. Como punto de partida, cada fila la toma el dueño del área en `Documentación/gestion-del-proyecto/plan-de-trabajo.md`: Render y Vercel, Santiago; las pruebas y los defectos, Daniel; el panel, las releases y la matriz de requisitos, Luis.

Dos pendientes más, que se registran aquí:

- **Registro de salida en el check-in:** hoy solo se registra la entrada. Se anotó al decidir el QR (ADR 0001, decisión de Luis del 2026-11-21) y queda para T7.
- **Despliegue automático de Render:** hay que revisar con qué cuenta de GitHub está conectado el servicio y si la app de Render tiene acceso al repositorio; mientras tanto, despliegue manual después de cada release con backend.

### 4.3 Lo que no se va a alcanzar, y por qué

| Qué | Decisión o causa | Fuente |
|---|---|---|
| Envío automático de WhatsApp desde Render (contrato, avisos de vencimiento, campañas) | Render y la imagen Docker no tienen Chrome; por decisión de Luis, RQF-13 y RQF-14 cuentan como Implementados con esa limitación. En producción los mensajes se envían a mano con wa.me y quedan registrados | `Documentación/requisitos/estado-de-requisitos.md:150`, matriz (filas RQF-13 y RQF-14), `rqf-10-12-qr-dinamico.md:58` |
| Disponibilidad medida 30 días | En T6 alcanzó para una semana (100 % en el horario); el documento dice que lo ideal son 30 días | `rqnf-02-disponibilidad.md`, «Criterio de estado» |
| Edge 156 probado directamente | Se cubre con Chromium 156, por decisión de Luis | `Documentación/requisitos/estado-de-requisitos.md:85` |
| Varias tareas del primer kanban de pruebas (`docs/estrategia-pruebas.md`, `docs/dependencias-externas.md`, Dependabot, `pnpm audit` en el CI) | No se hicieron; el bootcamp siguió el plan de `Documentación/pruebas/plan-pruebas-bootcamp.md` y la matriz de rotación | `Documentación/pruebas/kanban-de-pruebas.md` (todas las casillas sin marcar) |

## 5. Riesgos para la entrega

- **Render gratuito:** se duerme tras 15 minutos sin tráfico; UptimeRobot lo mantiene despierto, pero eso gasta casi todas las horas gratuitas del mes (`rqnf-02-disponibilidad.md`).
- **Producción congelada:** después de la prueba de humo del 2026-11-30 no se sube nada a `main` hasta la sustentación, salvo un arreglo que esa prueba pida. Plan B para la demo: un video grabado de la demo y la versión local con Docker.
- **Dos pruebas del panel son inestables** (B22 en la deuda técnica): pueden poner el CI en rojo sin que cambie el código.
- **Bootcamp de pruebas:** el reparto por semanas está en `docs/matriz-rotacion.md`. Daniel entregó los documentos de pruebas de T6 (#118, #124) y, en la última semana, la sesión P3, la verificación de #88, #89 y #111 (#140), el arreglo del #98 (#141) y su registro (#144).
