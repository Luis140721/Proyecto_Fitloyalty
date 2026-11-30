# Prueba de humo en producción — 2026-11-30

Una prueba de humo es un recorrido rápido por el sistema publicado para comprobar que lo principal funciona después de subir una versión.

| Campo | Valor |
|---|---|
| Versión probada | Release 4: `main` @ `eb39adb` (#136), desplegada en Render el 2026-11-29 hacia las 23:30 |
| Dónde | Producción: panel https://fitloyalty-zeta.vercel.app, API https://fitloyalty-api.onrender.com y la app Android del miembro |
| Datos | Gimnasio de prueba del equipo, con miembros y documentos inventados |
| Quién | Luis hizo el recorrido en el panel y en la app (8:40 a 9:30). Luego se revisaron las 7 secciones del panel en computador (1242 px) y en celular (390 px), y el código de `main`, con apoyo de un asistente de IA (9:39 a 10:15) |

## Antes de empezar (8:38)

- `GET /api/healthz` → 200 y `GET /api/health` → 200, con la base conectada.
- `GET /api/baja/x` → 404 `ENLACE_INVALIDO`. Esa ruta solo existe desde la release 4.
- El panel responde 200.

## Lo que funcionó

| Qué | Cómo se comprobó |
|---|---|
| Inicio de sesión del administrador | Se entró al panel |
| Alta de miembros con su QR | Se creó un miembro de prueba y salió su QR |
| Inicio de sesión en la app del miembro | Entró con un miembro de celular inventado |
| Check-in con QR y por documento | «Ingresos de hoy» muestra dos ingresos con QR y uno MANUAL |
| Membresía congelada | El check-in se bloqueó y la campana avisó que el miembro intentó ingresar y fue bloqueado por membresía congelada |
| Retos | El reto «3 asistencias» quedó con 1 inscrito y un avance de 33,3 % (un día con ingresos de tres) |
| Campañas con la Ley 2300 | La campaña a todos los miembros activos dejó a cada destinatario como OMITIDO con su motivo: «No aceptó mensajes comerciales» o «Ya se le contactó (hoy, u otro canal esta semana)» |
| Clave del QR dinámico en Render | En Configuración, «Exigir QR dinámico» ya no sale deshabilitado |
| API | En el recorrido por las 7 secciones, todas las llamadas respondieron 200 y no hubo errores de JavaScript. Con datos inválidos, la API responde 400 o 404 con un mensaje claro |

**No se hicieron:** el código de «¿Olvidaste tu clave?» por correo ni la entrada con una cuenta de recepción.

## Lo que se encontró

### Corregido el mismo día en el panel web (#146)

| Hallazgo | Archivo |
|---|---|
| La página de inicio prometía cobro automático por PSE, Nequi o DaviPlata (no hay pasarela de pagos), «+12 gimnasios», «98 %» y un testimonio que no eran reales | `frontend/src/pages/LandingPage.jsx` |
| «Enviar QR por WhatsApp» del alta armaba el enlace sin el 57, y WhatsApp decía que el número no existía | `frontend/src/pages/MiembrosPage.jsx` |
| La ficha del miembro dejaba guardar el celular con +57, y entonces la app del miembro no lo encontraba al iniciar sesión | `frontend/src/pages/MiembrosPage.jsx` |
| Equipo: los textos de «Actividad reciente» se salían de la tarjeta, la fecha mostrada era la de vencimiento de la invitación y se ofrecía el rol Entrenador, que la API rechaza | `frontend/src/pages/StaffPage.jsx`, `frontend/src/styles/admin.css` |
| Dashboard: «Actividad reciente» no tenía estilos (salía «Esmeralda LopezQR») y las tablas partían números y fechas en dos líneas | `frontend/src/pages/DashboardPage.jsx`, `frontend/src/styles/admin.css` |
| El encabezado decía «Panel» en Retos y Campañas; faltaban tildes en textos del panel | `frontend/src/components/AdminLayout.jsx` y otros |

### Pasa a T7 (servidor y app del miembro)

No se corrigieron antes de la sustentación porque exigen cambiar el servidor o la app del celular.

| Hallazgo | Dónde |
|---|---|
| Fechas calculadas en hora UTC: de 7 p. m. a medianoche el servidor toma el día siguiente, por ejemplo un plan que vence ese día sale vencido | `backend/src/routes/checkin.js`, y `CURRENT_DATE` en miembros, dashboard, notificaciones, cliente y asistencia |
| El token del miembro dura 30 días y no se vuelve a revisar contra la base: un miembro desactivado sigue viendo la app | `backend/src/middleware/auth.js` |
| Si un celular está en varios miembros, la app entra con el más antiguo | `backend/src/routes/cliente.js` (`POST /login`) |
| «En riesgo» cuenta miembros recién creados y congelados; «Asistencia hoy» cuenta entradas, no personas | `backend/src/routes/dashboard.js` |
| App del miembro: la hora de los ingresos sale con 5 horas de diferencia, el nombre del gimnasio no aparece, el perfil muestra «—» en datos guardados, una membresía congelada se ve al día, el campo «Código o NIT del gimnasio» no se usa y hay textos sin tilde | `fitloyalty_cliente/lib/cliente/` |
| «Activar plan»: el pago en línea del plan del gimnasio no está construido | `frontend/src/pages/DashboardPage.jsx` |
| Campañas: una campaña sin envíos queda como «ENVIADA»; Configuración: «Días de prueba» no se usa (la prueba gratis es de 14 días); recepción ve botones que la API no le deja usar | `frontend/src/pages/CampanasPage.jsx`, `ConfigPage.jsx`, `MiembrosPage.jsx` |
| Cabeceras de seguridad: el panel se puede mostrar dentro de otra página (no envía `X-Frame-Options` ni CSP) y la API anuncia `x-powered-by: Express` | `frontend/vercel.json`, `backend/src/index.js` |

La lista priorizada está en [`docs/cierre/vision-cierre-t6-t7.md`](../cierre/vision-cierre-t6-t7.md), sección 4.
