# Deuda técnica priorizada y reflexión de los 4 backends

Documento de cierre de T6 — 2026-11-23, actualizado el 2026-11-26, el 2026-11-29, el 2026-11-30 y el 2026-12-01

> **Criterio que cubre (lista T6, ítem 15, D5):** «Reflexión comparativa de los 4 backends del programa; deuda técnica documentada y priorizada.» La sección 5 trata también el ítem 3 (D2): que cada funcionalidad del backend tenga su responsabilidad aparte y funcione de forma independiente.
>
> **Base:** `develop` @ `799eb60` (2026-11-25). Las citas `archivo:línea` se comprobaron en ese commit; las de `Documentación/requisitos/estado-de-requisitos.md` usan la numeración de la versión del 2026-11-29. Los elementos salen de los issues abiertos, de los límites anotados en `Documentación/evidencias/`, de las observaciones de la matriz y de `Documentación/requisitos/estado-de-requisitos.md`, de las revisiones de los PR y del PR #118 de Daniel. El estado de los issues, los PR y producción se actualizó el 2026-11-29 (`develop` @ `5119059`, `main` @ `eb39adb`, release 4). Los esfuerzos (S, M, L) son estimaciones del equipo para planear T7, no mediciones.

## 1. Criterio de prioridad

| Prioridad | Cuándo | Ejemplo |
|---|---|---|
| **Alta** | Puede dañar o duplicar datos reales, exponer datos o credenciales, o dejar producción distinta de lo que se probó | Dos miembros con el mismo documento; un secreto con valor por defecto en el código |
| **Media** | Error visible o engañoso para el usuario o el equipo, sin pérdida de datos; pruebas o CI que no cubren algo que ya falló; riesgo legal | Un 503 «intenta de nuevo» que en realidad es un dato mal validado |
| **Baja** | Mantenimiento, código muerto, documentación vieja o casos raros con salida conocida | Prefijos de migración repetidos |

Los números que faltan (A1, A2, M2, M3, M4, M6, M7, M13, B1 y B5) se pagaron: están en la sección 3. Dentro de cada nivel van primero los de más impacto y menos esfuerzo. **Esfuerzo:** S = hasta 2 horas; M = medio día a un día; L = más de un día o requiere una decisión de infraestructura.

## 2. Deuda técnica priorizada

### Prioridad alta

| # | Descripción | Impacto | Esfuerzo | Dónde | ¿T7? |
|---|---|---|---|---|---|
| A3 | **Secretos que quedaron en el historial** del repositorio: una `JWT_SECRET` y una `SMTP_PASSWORD` reales estuvieron en `Documentación/guias/como-correr-sin-docker.md` | La `JWT_SECRET` de Render se cambió el 2026-11-29 con la release 4. Falta confirmar que se revocó la contraseña de aplicación de Gmail | S | `Documentación/requisitos/estado-de-requisitos.md:332` | Sí: solo la revocación de Gmail |
| A4 | **Cuentas de los gimnasios de ejemplo:** falta comprobar que en producción no usen las contraseñas de los datos de prueba (una estuvo en un documento de evidencias; la línea ya se quitó) | Si existen, hay que cambiarles la contraseña o desactivarlas | S | `Documentación/requisitos/estado-de-requisitos.md`, «Seguridad» | Sí: comprobarlo en producción (Santiago) |
| A5 | **Clave de cifrado del QR con valor por defecto** en el código | Si `QR_ENCRYPTION_KEY` no está definida en Render, la clave es pública (está en el repositorio). Con la release 4 se definió `QR_DINAMICO_SECRET`, que es otra variable | S | `backend/src/routes/miembros.js:80`, `backend/src/routes/checkin.js:24`. Desde el 2026-12-01 `backend/.env.example` la documenta y avisa que en producción necesita un valor propio (M7) | Sí: comprobar en Render que `QR_ENCRYPTION_KEY` tenga un valor propio |
| A6 | **El despliegue de Render es a mano.** Render no recibe el aviso de GitHub al fusionar en `main`; después del release 2 siguió con el código anterior hasta que se desplegó a mano. La release 4 (#136) se fusionó y se desplegó el 2026-11-29, así que hoy producción coincide con `main` | Si alguien olvida el despliegue manual, lo que se prueba no es lo que corre en producción | M | #115 («Ojo con Render»); `Documentación/guias/como-correr-sin-docker.md:83` (Manual Deploy) | Sí: despliegue automático |
| A7 | **Backend en el plan gratuito de Render,** con los crons dentro del proceso web | Si el servicio duerme a las 8:00, 9:00 o 14:00, no corren los jobs de abandono ni de vencimientos; UptimeRobot lo mantiene despierto, pero eso gasta casi las 750 horas gratuitas del mes | L | Issue #13; matriz, filas RQF-08 y RQF-14; `Documentación/evidencias/rqnf-02-disponibilidad.md` | Sí |

### Prioridad media

| # | Descripción | Impacto | Esfuerzo | Dónde | ¿T7? |
|---|---|---|---|---|---|
| M1 | **Cualquier error de la BD se responde 503 `DB_UNREACHABLE`** («intenta de nuevo») | Esconde datos mal validados, restricciones violadas y defectos del código; la persona reintenta sin éxito. #88, #89 y #117 eran casos de esto y ya se corrigieron; el 503 genérico sigue en producción | M (ayudante) a L (aplicarlo en todas las rutas) | Issue #99; arreglo en los PR #142 y #143, abiertos y pendientes de revisión | Sí |
| M5 | **Dos suites contra base real no corren en el CI:** `retos-campanas-real` y `bandeja-mensajes-real` siguen con `TEST_DATABASE_URL` y no están en `test:integracion` | Un cambio que rompa campañas, retos o la bandeja contra PostgreSQL pasa el CI | M | `backend/tests/retos-campanas-real.test.js`, `backend/tests/bandeja-mensajes-real.test.js`, `backend/package.json:12`; `Documentación/evidencias/rqnf-16-ley-2300.md` | Sí |
| M8 | **Vigencia del token y nombre del servicio desalineados:** `render.yaml` usa 24 h y `docker-compose.yml` 7 días (el código usa 8 h por defecto); el servicio de `render.yaml` se llama `fitloyalty-backend` y el real `fitloyalty-api` | `render.yaml` no describe el servicio real, y un token robado dura más de lo previsto | S | `render.yaml:3`, `render.yaml:22-23`, `docker-compose.yml:61`; matriz, fila RQF-02; comentario de Santiago en el issue #13 | Sí |
| M9 | **Fechas en UTC:** las columnas `DATE` se comparan con `CURRENT_DATE` de la base | De 19:00 a 24:00 de Colombia hay un día de desfase: el check-in puede negar la entrada el último día del plan, congelar toma el día siguiente, «vencen en 7 días» y la campana pueden contar un día de más | M | Matriz, filas RQF-04 y RQF-07; `rqnf-16-ley-2300.md`, «Límites y riesgos» | Sí |
| M10 | **Tres cálculos distintos de «en riesgo»** (dashboard, lista de miembros y job de abandono), con los días contados en UTC | El mismo miembro puede salir en riesgo en una pantalla y no en otra | M | `Documentación/requisitos/estado-de-requisitos.md:134`; `backend/src/routes/miembros.js:665`, `backend/src/routes/dashboard.js:203`, `backend/src/jobs/abandono.js` | Sí |
| M11 | **La campana de abandono muestra lo que dejó el job del día** y el job no corre al arrancar el servidor | Quien volvió o congeló hoy sigue «en riesgo» hasta mañana; si Render dormía a las 8:00, no hay alertas ese día | M | Matriz, fila RQF-08 (seguimiento pedido a Santiago) | Sí |
| M12 | **Textos legales sin revisión de un abogado,** con decisiones del equipo que la ley no fija (tope de 30 días para que «vencida» sea aviso) | Riesgo legal al usarlos con miembros reales | — (externo) | `rqnf-16-ley-2300.md`, `rqnf-17-datos-sensibles-menores.md`, `rqnf-18-contrato-consumidor.md` | Sí |
| M14 | **Las pruebas de la app Flutter no corren en el CI,** y el `pubspec.yaml` pide un Dart más nuevo que el instalado en el equipo de pruebas (`^3.13.2` frente a 3.12.2) | `flutter test` (23 de 23) se corrió en una copia con el SDK relajado | M | `.github/workflows/tests.yml` (sin job de Flutter); `rqnf-17-datos-sensibles-menores.md`, «Resto»; `rqnf-16-ley-2300.md` | Sí |
| M15 | **El borrado permanente de un miembro falla si tiene avisos o campañas.** La ruta borra antes `envio_mensaje`, pero `notificacion` y `campana_destinatario` también apuntan al miembro sin cascada. Sigue pasando (comprobado el 2026-11-25 en el código y en el esquema que dejan las migraciones) | 503 al borrar; desactivarlo sí funciona | S | `backend/src/routes/miembros.js:1194-1201`; `backend/migrations/014_notificacion_envio_como_produccion.sql:131` y `015_qr_dinamico_retos_campanas.sql:139`; matriz, fila RQF-09 («Límites») | Sí |
| M16 | **La app identifica al miembro solo por su teléfono,** entre todos los gimnasios, y el teléfono no es único ni se verifica | Si dos miembros tienen el mismo número, uno de los dos puede no entrar; el código o NIT que pide la app no se usa | M | `backend/src/routes/cliente.js` (login); matriz, fila RQF-15 («Límites») | Sí |
| M17 | **El token de la app dura 30 días** y no se vuelve a comprobar si el miembro sigue activo o con acceso | Un miembro dado de baja conserva su sesión, solo sobre sus propios datos | M | `backend/src/middleware/auth.js` (`requireClient`) | Sí |
| M18 | **Una sola sesión de WhatsApp para todos los gimnasios** cuando el módulo está activo (hoy no funciona en Render, que no tiene Chrome) | Los mensajes de todos saldrían del mismo teléfono | L | `backend/src/lib/whatsapp.js`; issues #12 y #13 | Sí |
| M19 | **La app no muestra lo que el miembro ya tiene** en dirección, contacto de emergencia, salud y objetivo al editar el perfil | Desde la app se pueden cambiar, pero no ver ni borrar (los datos de salud se borran en «Mis autorizaciones») | M | `fitloyalty_cliente/lib/cliente/screens/editar_perfil_screen.dart` | Sí |
| M20 | **El NIT y la dirección del gimnasio no se pueden escribir en ninguna pantalla.** El contrato que acepta el miembro los muestra solo si están en la base, y ni el registro ni Configuración los piden | En un gimnasio registrado por la aplicación, el contrato sale sin NIT ni dirección y nada avisa que faltan (`faltantesContrato` no los exige) | S | `backend/src/routes/config.js` y `frontend/src/pages/ConfigPage.jsx` (no los traen); `backend/src/routes/auth.js` (registro); `backend/src/lib/mensajes.js:293` (`faltantesContrato`); matriz, fila RQNF-18 | Sí |
| M21 | **Una invitación al equipo no se puede aceptar si el correo ya tiene cuenta en otro gimnasio:** sale «Error al aceptar la invitación. Intenta de nuevo» (503). El correo es único en todo el sistema, pero invitar y aceptar solo revisan dentro del mismo gimnasio, así que el `INSERT` choca con la restricción y el error se reporta como base caída | La persona invitada no puede entrar ni sabe por qué, y el administrador no recibe ningún aviso al invitar. Lo encontró Daniel el 2026-11-26; se resolvió invitando otro correo | S | `backend/src/routes/staff.js` (`POST /admin/staff/invite` y `POST /auth/accept-invite`); `backend/migrations/002_esquema_inicial.sql` (`email ... UNIQUE`) | Sí: el #142 da un 409 claro al aceptar; al invitar todavía no avisa |
| M22 | **El inicio de sesión de la app del miembro responde distinto** si el teléfono no es de ningún miembro (404), si el miembro no tiene contraseña (403) o si la contraseña está mal (401) | Con esas respuestas se puede saber qué teléfonos son de miembros. Lo normal es un solo mensaje para los tres casos | S | `backend/src/routes/cliente.js` (`POST /cliente/login`); lo señaló la revisión del #139 | Sí |

### Prioridad baja

| # | Descripción | Impacto | Esfuerzo | Dónde | ¿T7? |
|---|---|---|---|---|---|
| B2 | Migraciones con prefijos repetidos (dos 004 y dos 005) y un archivo que no se aplica; tablas que el código no usa difieren de producción, y una base creada solo con las migraciones no tiene 5 restricciones únicas que sí tiene producción (por ejemplo, `miembro (id_gimnasio, documento)` y `(id_gimnasio, email)`) | Confusión al mantener el esquema; en esas bases los duplicados los frena solo el código (#137) | M | `backend/migrations/`, `backend/src/db/migrations/001_invitacion_staff.sql`, `ConsultasDB/Query_Inicial_Crear_Tablas.sql`; matriz, fila RQNF-10 | Sí |
| B3 | `gimnasio.id_dueno` puede apuntar a un usuario de otro gimnasio (falta una FK compuesta); el PATCH del personal no escribe en `auditoria` | Integridad del dueño | S | Matriz, fila RQF-01 | Sí |
| B4 | El campo «Días de prueba» de Configuración no tiene efecto (la prueba usa `TRIAL_DAYS`) y dos comentarios dicen 7 días cuando son 14 | El administrador cambia un valor que no hace nada | S | `frontend/src/pages/ConfigPage.jsx:349`; `backend/src/routes/auth.js:104`; `backend/src/lib/trial.js:7` | Sí |
| B6 | La cuenta de desarrollo se ve como recepción: `seed_dev.js` no llena `usuario.rol` y el rol se lee antes que `id_rol` | Solo afecta el entorno de desarrollo | S | `backend/src/lib/auth-helpers.js:95`; `Documentación/requisitos/estado-de-requisitos.md:93` | Sí |
| B7 | Código muerto: `DashboardUsuario.jsx` no se importa en ninguna parte | Ruido al mantener | S | `frontend/src/pages/DashboardUsuario.jsx`; `Documentación/requisitos/estado-de-requisitos.md:336` | Sí |
| B8 | Gamificación: «Te faltan 1» sin decir si son días o visitas; con dos hitos a la vez solo se muestra el primero | Mensaje poco claro | S | Matriz, fila RQF-11 | Sí |
| B9 | En local, el límite de intentos del login se salta cambiando `X-Forwarded-For` (`trust proxy` en 1) | En Render el proxy agrega la IP real, pero no se comprobó en producción: comprobarlo exige forzar el límite en el sistema real | S | `backend/src/index.js:47`; observación del #84 | Sí: comprobarlo en un ambiente de pruebas en Render |
| B10 | La guarda de `medir-checkin.js` no revisa el parámetro `host` de la URL | Podría correr contra una base no local | S | `Documentación/requisitos/estado-de-requisitos.md:134` | Sí |
| B11 | `docker build` no está en el CI: la imagen se construyó y se probó a mano el 2026-11-26, pero solo para ese commit | Un cambio puede romper la imagen (RQNF-08) sin que nadie lo note | M | `Documentación/evidencias/rqnf-08-portabilidad.md`; matriz, fila RQNF-08 | Sí |
| B12 | `availability-monitor.yml` sigue programado aunque ya no aporta evidencia | Ruido en Actions | S | `Documentación/evidencias/rqnf-02-disponibilidad.md`, «Pendiente para completar D3», punto 5 | Sí |
| B13 | Detalles de la ficha del miembro que se vieron y no se cambiaron: «Guardando…» y «Congelando…» son un solo estado para todas las fichas, y la lista se recarga con la búsqueda vieja | Botón ocupado o lista que no coincide con el buscador hasta la siguiente búsqueda | S | `rqnf-16-ley-2300.md`, «Lo que se vio y no se cambió» | Sí |
| B14 | Entrega «al menos una vez»: si el proceso se cae entre el envío y su constancia, o la base no vuelve a tiempo para guardarla (#111), el reintento puede repetir el mensaje; el enlace de baja no vence y deja de servir si se rota la clave | Un mensaje repetido; enlaces viejos inválidos. Para evitar la repetición hace falta un estado «enviando» en `campana_destinatario` (una migración) | M | `rqnf-16-ley-2300.md`, «Entrega al menos una vez»; `backend/src/lib/campanas.js` (`constanciaDeEnvioRealizado`) | Sí |
| B15 | Un miembro adulto (CC) sin fecha de nacimiento que en realidad es menor no se detecta | Depende de que la recepción registre la fecha | S | `rqnf-17-datos-sensibles-menores.md`, «Límite que sigue» | Sí |
| B16 | Documentación vieja: `Documentación/pruebas/kanban-de-pruebas.md` sin ninguna casilla marcada y `Documentación/arquitectura-y-api/mapa-de-la-base-de-datos.md:62` dice que solo hay una migración (el tablero de Azure y los Excel del backlog se actualizaron el 2026-11-24) | Quien lea esos documentos se lleva una idea equivocada del estado | M | Archivos citados | Sí (lista T7, ítems 2 y 12) |
| B17 | El límite de intentos del código de recuperación es por IP, no por cuenta | Lo frenan el límite de 5 intentos cada 15 minutos y que solo sirve el último código | S | `backend/src/index.js` (limitadores) | Sí |
| B18 | El panel ofrece el rol «Entrenador», que la API rechaza (lo del correo que ya es usuario de otro gimnasio está en M21) | Mensaje confuso para el administrador | S | `backend/src/routes/staff.js`; `frontend/src/pages/StaffPage.jsx` | Sí |
| B19 | «En riesgo» del Dashboard cuenta a quien nunca ha venido, aunque se haya registrado hoy, y la lista de miembros carga hasta 100 | Cifras que confunden en gimnasios nuevos o grandes | S | `backend/src/routes/dashboard.js`, `frontend/src/pages/MiembrosPage.jsx` | Sí |
| B20 | La app del miembro (`PUT /api/cliente/me`) revisa el correo repetido por su cuenta, sin el candado del panel, y con la restricción única de producción responde 503 en vez de 409 | Dos cambios de correo a la vez podrían repetirlo en una base sin la restricción | S | `backend/src/routes/cliente.js` (`PUT /me`); revisión del #137 | Sí |
| B21 | **El personal no puede cambiar su contraseña desde el panel:** solo con «¿Olvidaste tu clave?», que manda un código al correo. Cambiarla tampoco cierra las sesiones abiertas (el token sigue vivo hasta que vence) | Para cambiarla hay que salir y depender del correo; una sesión abierta en otro equipo sigue entrando | S | `frontend/src/pages/ForgotPasswordPage.jsx`, `ResetPasswordPage.jsx` (no hay pantalla de «Cambiar contraseña» en `AdminLayout`); `backend/src/routes/auth.js` | Sí |
| B22 | **Dos pruebas del panel son inestables.** «should save the price, method, reference and dates when the person types them in the plan» (`MiembrosPage.ficha.test.jsx`) tardó 5,2 s con un límite de 5 s en la corrida de `develop` @ `30613eb` del 2026-11-28 (run 46177617366, evento push) y pasó en la otra corrida del mismo commit; al repetirla el 2026-11-29 pasó. «should show each KPI with the value of the API when the dashboard loads» (`DashboardPage.test.jsx:147`) falló el 2026-11-30 en el PR #145, que solo cambia documentos (run 46358707440): leyó «Miembros activos» antes de que llegaran los datos (0 en vez de 128); el mismo código había pasado en la corrida anterior | El CI puede ponerse en rojo sin que cambie el código, y eso enseña a ignorar el rojo | S | `frontend/tests/MiembrosPage.ficha.test.jsx`; `frontend/tests/DashboardPage.test.jsx`; runs 46177617366 y 46358707440 | Sí: darle más tiempo a la primera y, en la segunda, esperar a que el KPI tenga el valor antes de comprobarlo |
| B23 | Detalles del aviso de sesión sin comprobar (#141): el foco se pierde al deshabilitar «Reintentar», el enlace al inicio de sesión sigue activo mientras se comprueba, no hay margen lateral en el celular y falta la prueba E2E con `page.route` que proponía el #98 | Accesibilidad y un caso raro de respuesta vieja | S | `frontend/src/components/ProtectedRoute.jsx`; `frontend/src/context/AuthContext.jsx` | Sí |

### Deuda funcional (alcance que no se cubrió)

Las historias a medias o sin hacer están en `Documentación/cierre-t6/estado-historias.md`. Lo demás va detallado en `Documentación/cierre-t6/vision-cierre-t6-t7.md` (sección 4): WhatsApp automático y QR de vinculación en el panel (issues #12 y #13), otros horarios de contacto a pedido del miembro (Ley 2300, art. 3), etiquetas de miembros (HU-47 y HU-48) y notificaciones push.

## 3. Deuda que se pagó en T6

Para dar contexto de la tendencia; no cuenta en la tabla.

| Deuda | Cómo se pagó |
|---|---|
| Fuga de datos entre gimnasios en `vista.js` y `/api/asistencia` | #11 |
| CORS abierto y endpoints sensibles sin límite de intentos | #28 |
| Eliminar la cuenta siempre fallaba (RQF-22) | #15, #21 |
| El JWT del personal no vencía | #18 |
| `npm test` no corría en el CI y 2 pruebas fallaban | #33, #41; hoy son seis checks obligatorios (#78, #113) |
| `jest.config.js` no medía `src/jobs/` ni tenía umbral (`Documentación/requisitos/estado-de-requisitos.md:134`) | `backend/jest.config.js:18-23` y `:35-37` |
| El alta dejaba al miembro sin plan si fallaba el INSERT del plan (#95) | Transacción del #102; verificado por Daniel con una prueba de integración (PR #118) |
| El check-in podía guardar dos ingresos con dos peticiones casi simultáneas (#80) | Commit `67478b9` (#79), con prueba de integración determinista |
| El código de recuperación volvía en la respuesta si el correo no salía | #120 |
| La app aceptaba textos más largos que sus columnas (#89) | #129 |
| Mensajes de los hitos en inglés e id inválido con 503 (#88) | #127 |
| Sin linter de JavaScript | ESLint en el CI, 0 errores (#130) |
| El panel mostraba textos fijos y los ingresos de cualquier día | #131 |
| Los jobs manuales de vencimiento no usaban el gimnasio de quien los dispara | #132 |
| Códigos de recuperación anteriores que seguían sirviendo, e invitaciones de un exadministrador | #133 |
| La cuenta suprema tenía una contraseña por defecto en el código | #125, con correcciones en el #134 |
| Un mensaje de campaña enviado quedaba como FALLIDO si fallaba su constancia (#111) | #128, con correcciones en el #134; queda el límite de B14 |
| El servidor se caía al perder una conexión en uso con la base | #134 |
| Ciclo de #95 y #117 sin cerrar | Verificados y cerrados el 2026-11-23 (`Documentación/pruebas/defectos.md`, D-04 y D-10) |
| La API no tenía documentación | `Documentación/arquitectura-y-api/rutas-de-la-api.md` (#126, con correcciones en el #135) |
| Alta concurrente con el mismo documento (#87), y la edición no revisaba documento ni correo repetidos | #137: la búsqueda y el guardado en una transacción con candado, también al editar y al reactivar |
| Un corte de red al comprobar la sesión mandaba al login aunque el token siguiera vigente (#98, antes M3) | #141 (Daniel), verificado por Santiago el 2026-11-29 (#144). En producción desde la release 5 (#147, 2026-12-01) |
| Producción atrasada respecto a `develop`: RQNF-16 y lo fusionado después del release 3 no estaban en producción | Release 4 (#136), fusionada y desplegada en Render el 2026-11-29; queda el despliegue manual (A6) |
| Después de renovar un plan, el aviso de vencimiento no volvía a salir | #137 |
| Una base creada con las migraciones no tenía los índices de producción y se volvía lenta con muchos gimnasios | #138 (migración 021; `Documentación/evidencias/rqnf-05-escalabilidad.md`) |
| Variables que no estaban en `backend/.env.example` (antes M7): faltaban 18 que el código lee, entre ellas `BAJA_SECRET`, `QR_ENCRYPTION_KEY`, `QR_DINAMICO_SECRET` y `FRONTEND_URL`, y `MAIL_FROM` estaba dos veces. Además, `docker-compose.yml` y el README hablaban de `SUPPORT_TRIAL_DAYS`, que el código no lee (lee `TRIAL_DAYS`) | `backend/.env.example` con todas las variables y su valor por defecto, `TRIAL_DAYS` en el compose y el README, y la prueba `backend/tests/env-example.test.js`, que falla si el código lee una variable que la plantilla no nombra (2026-12-01). Lo de `FRONTEND_URL` en Render queda en el despliegue (A6) |

## 4. Reflexión comparativa de los 4 backends del programa

> **Orden:** el de las fechas de cada repositorio en GitHub (abril, mayo, julio y noviembre de 2026). Las listas de chequeo de ergrato-dev piden un backend nuevo por trimestre: T3 «primer backend REST», T4 «2.° backend REST» con React y Propuesta Técnica, T5 «3.er backend (Express)» con MongoDB y T6 «4.° backend».
>
> **Fuentes:** de los repositorios de los bootcamps se leyeron el README y el `package.json` o el `pyproject.toml` con `gh api` (solo lectura). `Luis140721/Luis_Sanchez_3228973A` no tiene README; de ese repositorio se leyeron además `src/app.js`, `src/db.js`, un controlador y `database/schema.sql`. Lo que no aparece en esas fuentes va marcado.

### 4.1 Los cuatro backends

| | 1. CDAutoAlert (abril de 2026) | 2. FitLoyalty API (desde mayo de 2026) | 3. Acuario, bootcamp bc-expressjs (julio a septiembre de 2026) | 4. AI Knowledge Assistant (noviembre de 2026) |
|---|---|---|---|---|
| **Repositorio** | `Luis140721/Luis_Sanchez_3228973A` (2026-04-09, 2 commits) | Este repositorio, `backend/` (primer commit 2026-05-31) | `Luis140721/bc-expressjs-acuario`, ramas `week-01` a `week-09` (2026-07-30 a 2026-09-24) | `Luis140721/ai-knowledge-assistant` (2026-11-05, 1 commit) |
| **Responsabilidad** | CRUD de CDA, usuarios del CDA y vehículos (con fechas de vencimiento del SOAT y la tecnomecánica) | API del CRM de gimnasios: personal, miembros, membresías, check-in, retención, campañas, retos, cumplimiento legal y jobs programados; la consumen el panel React y la app Flutter | API de una tienda de acuario: peces (recurso principal), usuarios con roles y venta con descuento de stock | API de chat que valida la pregunta y la responde con un modelo de lenguaje (Anthropic, MiniMax u OpenRouter) o con una respuesta local; base para RAG en módulos siguientes |
| **Lenguaje y framework** | JavaScript (módulos ES) + Express 4 | JavaScript + Express 4 | TypeScript 5.8 + Express 5 | Python 3.12 + FastAPI, con `async`/`await` y HTTPX asíncrono |
| **Base de datos y acceso** | PostgreSQL con `pg` y SQL a mano, sin ORM ni migraciones (`database/schema.sql` es solo referencia en comentarios). La descripción del repositorio dice «MySQL», pero el código usa PostgreSQL | PostgreSQL con `pg` y SQL a mano, sin ORM; 22 migraciones versionadas (`backend/migrations/`, 002 a 021) que se aplican al arrancar; transacciones y bloqueos donde hay concurrencia | Semana 5: PostgreSQL con Prisma; desde la semana 6: MongoDB con Mongoose y una capa de repositorios | Ninguna: el README dice que no incluye PostgreSQL, Redis ni bases vectoriales |
| **Validación** | `if` a mano en cada controlador (por ejemplo, `cda_id` obligatorio → 400) | zod (`zod ^3.25`), con reglas cruzadas (`superRefine`) y errores con código | Zod 4 en `src/validators/`; en la semana 9 los 422 pasan a decir qué campo falló | Pydantic v2 con `field_validator` (mínimo 3 caracteres reales; rangos de `temperature`, `top_p` y `max_tokens` → 422) |
| **Autenticación** | Solo el hash bcrypt de la contraseña al crear usuarios; no hay tokens ni rutas protegidas (no depende de `jsonwebtoken`) | JWT del personal (8 h por defecto) y del miembro (30 días), cierre por inactividad, roles por ruta, límites de intentos y CORS por lista | JWT de acceso (15 min) y de refresco (7 días) en cookies HttpOnly con rotación (semana 7); roles, Helmet, CORS con lista y límite de intentos (semana 8) | El README no describe autenticación de usuarios; la única credencial es la clave del proveedor de LLM en `.env` |
| **Pruebas** | Ninguna (no hay script `test`) | Jest + supertest; integración contra PostgreSQL 16 en el CI; E2E con Playwright; Postman; umbral de cobertura; seis checks obligatorios | Jest + Supertest + MongoDB en memoria: 65 pruebas, 98,14 % de sentencias y umbral 80/70/80/80 (semana 9) | pytest + pytest-asyncio: 37 pruebas que nunca llaman a un LLM real; casos de fallo del proveedor (tiempo de espera, 429) → 502 |
| **Despliegue** | No hay configuración de despliegue en el repositorio; la descripción menciona Railway, pero no quedó registro de que se desplegara | Render (API), Vercel (panel) y Neon (base); Dockerfile y `docker-compose.yml` para local | `docker compose` para la base local (semanas 5 y 8); no se ve despliegue en la nube ni quedó registro de uno | Local con `uvicorn`; el README pone el despliegue como parte de los módulos siguientes |

Aparte está el bootcamp de Java POO (`bc-POO-java-Luis-Sanchez-`, noviembre y diciembre de 2025), que no es un backend REST y no entra en la comparación.

### 4.2 Qué cambió de un backend al siguiente

Lo que sigue se ve en el código y los README. Lo que el equipo sintió o decidió en cada paso no quedó escrito; lo que dijo sobre las pruebas en T6 está en `Documentación/cierre-t6/retrospectivas.md`.

- **Validación:** de `if` sueltos en cada controlador (CDAutoAlert) a esquemas declarativos en los tres siguientes (zod, Zod 4, Pydantic). En FitLoyalty las validaciones que faltaban se notaron cuando la base rechazaba el dato y la API respondía 503 (#89, #99, #117): validar antes de llegar a la base es la lección que más se repite.
- **Acceso a datos:** CDAutoAlert y FitLoyalty usan SQL a mano con `pg`. FitLoyalty le sumó migraciones versionadas porque el esquema de producción y el del código se separaron (issue #24, migración 014). En el Acuario se probaron un ORM relacional (Prisma) y uno de documentos (Mongoose) con una capa de repositorios. El AI Knowledge Assistant no persiste nada.
- **Autenticación:** de solo el hash de la contraseña (CDAutoAlert) a JWT con vencimiento, roles y límites de intentos (FitLoyalty), y a tokens de acceso y refresco en cookies HttpOnly con rotación (Acuario). FitLoyalty guarda el token en `localStorage` (descripción del #79); el Acuario usa cookies HttpOnly.
- **Pruebas:** de ninguna (CDAutoAlert) a cuatro niveles con umbral en el CI (FitLoyalty). El Acuario reproduce el patrón de FitLoyalty (pruebas unitarias con dobles y pruebas de rutas con supertest contra una base real, aquí en memoria), y el AI Knowledge Assistant lo lleva a Python, simulando al proveedor externo como FitLoyalty simula el correo y WhatsApp. En el Acuario, las pruebas encontraron errores del código de partida (README, «Errores que los tests encontraron en el starter»), igual que en FitLoyalty (#51, #79, #91).
- **Errores:** de un 500 «Something goes wrong» en cada `catch` (CDAutoAlert) a un manejador central con códigos (`AppError` y `errorHandler` en FitLoyalty) y a 422 y 502 tipados en el AI Knowledge Assistant. En FitLoyalty todavía queda el 503 genérico (deuda M1).
- **Despliegue:** solo FitLoyalty tiene un despliegue en la nube documentado en el repositorio, y es donde aparecieron los problemas de operación (servicio que duerme, despliegue que no se aplicó, variables que faltaban: deudas A6, A7 y M7, esta última pagada el 2026-12-01).

### 4.3 Responsabilidad de cada uno dentro del programa

- **CDAutoAlert:** primer contacto con una API REST: rutas, controladores y SQL contra PostgreSQL. Fue el proyecto anterior del equipo; Daniel y Santiago tienen sus propias versiones (`CDAutoAlert` y `cda-vehicle-management`), que no se revisaron para esta comparación.
- **FitLoyalty:** el único que es el producto del proyecto formativo: lo consumen dos clientes (panel y app), corre en producción y concentra los requisitos legales y las pruebas del programa.
- **Acuario:** backend de práctica para un tema por semana (capas, validación, ORM, MongoDB, JWT, seguridad y pruebas) sobre un dominio fijo.
- **AI Knowledge Assistant:** integra un servicio externo (un modelo de lenguaje) detrás de un contrato HTTP estable, con el proveedor intercambiable. El `pyproject.toml` de la copia de Luis tiene como autor a Santiago Salamanca; no quedó registro de cómo se repartió el trabajo.

## 5. El ítem 3 de la lista T6: cada módulo con su responsabilidad

El ítem 3 pide: «**(FINAL)** 4.° backend arranca sin errores; responsabilidad diferenciada justificada frente a los backends anteriores».

**Qué pide:** el 2026-11-30 el equipo averiguó que el ítem se refiere a que **cada funcionalidad tenga su responsabilidad aparte y funcione de forma independiente dentro del backend**. Antes, esta sección lo leía como un cuarto servicio separado, y FitLoyalty no tiene uno: es un solo backend (`backend/`, Node.js + Express + PostgreSQL). Con lo que averiguó el equipo, el ítem se cumple así:

> Las rutas y las líneas de esta sección se comprobaron en `develop` @ `e06a962` (2026-11-30). Las pruebas de asistencia, vista, preferencias y billing llegan con el PR #154.

### 5.1 Cada funcionalidad es un módulo con su responsabilidad

El backend está dividido en 17 módulos. Cada uno es un archivo de rutas en `backend/src/routes/` y se encarga de una sola parte del negocio:

| Módulo (`backend/src/routes/`) | De qué se encarga | Prueba que lo levanta solo (`backend/tests/`) |
|---|---|---|
| `auth.js` | Registrar el gimnasio, iniciar sesión, recuperar la clave y borrar la cuenta | `auth-rutas.test.js` |
| `staff.js` | Invitar y administrar al personal (administradores y recepción) | `staff-personal.test.js` |
| `miembros.js` | Alta, edición, planes y pagos, congelación y QR del miembro | `miembros-rutas.test.js` |
| `checkin.js` | Registrar el ingreso del miembro, con su QR o a mano en la recepción | `qr-dinamico.test.js` y `integracion/checkin-concurrente.test.js` (con la base real) |
| `asistencia.js` | Consultar el historial de ingresos | `asistencia-rutas.test.js` |
| `dashboard.js` | Las cifras del tablero | `dashboard-rutas.test.js` |
| `config.js` | Precios, recordatorios y umbrales de alerta | `config-rutas.test.js` |
| `notificaciones.js` | Avisos de vencimiento y alertas de abandono | `ley2300-envios.test.js` |
| `jobs.js` | Lanzar a mano las tareas de vencimiento y abandono | `jobs-por-gimnasio.test.js` |
| `campanas.js` | Mensajes a grupos de miembros, con las reglas de la Ley 2300 | `campanas-rutas.test.js` |
| `retos.js` | Metas de asistencia para los miembros | `retos-rutas.test.js` |
| `preferencias.js` | Aceptar o cancelar los mensajes comerciales y el enlace de baja | `preferencias-rutas.test.js` |
| `cliente.js` | Todo lo que usa la app del miembro | `cliente-rutas.test.js` |
| `admin-contrato.js` | Enviar el contrato al miembro | `contrato.test.js` |
| `billing.js` | El estado de la prueba gratis del gimnasio | `billing-rutas.test.js` |
| `vista.js` | La lista de miembros activos, leída de una vista de la base | `vista-rutas.test.js` |
| `admin.js` | Tareas de mantenimiento protegidas con una clave aparte | `admin-seed-supremo.test.js` |

### 5.2 Cada módulo funciona de forma independiente

- **Se conecta por separado.** `backend/src/index.js` conecta cada módulo con su propia línea `app.use` (líneas 113 a 138).
- **Las pruebas lo levantan solo.** Los 17 módulos tienen al menos una prueba que arma un servidor de Express con ese módulo y nada más (a lo sumo, con el manejador de errores), y lo prueba sin los demás. Por ejemplo, `auth-rutas.test.js` monta únicamente `routes/auth.js`. Las de asistencia, vista, preferencias y billing se agregaron el 2026-11-30 (PR #154): antes, esos cuatro módulos solo se probaban junto con otros (`aislamiento.test.js`, `ley2300-preferencias.test.js`) o, billing, con la API completa (`contrato-front.test.js`).
- **Las tareas programadas van aparte.** Las de `backend/src/jobs/` (vencimientos, abandono y campañas) no dependen de las peticiones: arrancan después de que la API está escuchando, y si fallan al arrancar, la API sigue funcionando (`backend/src/index.js`, líneas 185 a 191).
- **Lo que comparten es lo común.** Todos los módulos usan la misma conexión a la base (`src/db/db.js`). Todos menos `admin.js`, que tiene su propia clave, usan la misma revisión del token y de los roles (`src/middleware/auth.js`), y los errores que no atienden ellos mismos llegan al mismo manejador (`src/middleware/errorHandler.js`). Las reglas que usan varios módulos, como las de la Ley 2300 o las de los planes, están en `src/lib/`. Entre los módulos de rutas hay una sola dependencia directa: `campanas.js` toma de `notificaciones.js` la función `canalDelGimnasio`, que dice por qué canal avisa cada gimnasio. Además, la tarea programada de campañas (`src/jobs/campanas.js`) usa las funciones de envío del módulo de campañas.

### 5.3 Arranca sin errores

- **En la integración continua:** en cada PR, el job `e2e` del workflow `tests` arranca la API con `node src/index.js` contra PostgreSQL, espera a que `/api/health` responda y le corre las pruebas de punta a punta.
- **En Docker, desde cero:** la imagen se construyó y arrancó desde cero el 2026-11-26 (`Documentación/evidencias/rqnf-08-portabilidad.md`).
- **En producción:** la release 4 corre en Render desde el 2026-11-29.

### 5.4 Frente a los backends anteriores

La sección 4 compara FitLoyalty con los otros tres backends que el equipo construyó en el programa: para qué sirve cada uno, con qué está hecho, cómo valida, cómo autentica, cómo se prueba y dónde corre.
