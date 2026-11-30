# Estado de las 53 historias de usuario en Azure

Verificación del 2026-11-24 contra `develop` @ `483654e`. El tablero de Azure DevOps se actualizó el mismo día con este resultado.

> **Criterio que cubre (lista T7, ítem 2):** backlog final con el porcentaje de historias completadas frente al SRS.

## 1. Resultado

| Estado en Azure | Qué significa | Historias | Porcentaje |
|---|---|---|---|
| **Done** | La función de la historia se puede usar en la aplicación | 35 | 66,0 % |
| **Doing** | La función está a medias | 9 | 17,0 % |
| **To Do** | La función no existe | 9 | 17,0 % |
| **Total** | | **53** | **100 %** |

- **Done:** HU-01, HU-02, HU-03, HU-05, HU-06, HU-07, HU-08, HU-09, HU-10, HU-11, HU-12, HU-13, HU-14, HU-15, HU-16, HU-17, HU-18, HU-19, HU-21, HU-22, HU-23, HU-24, HU-26, HU-27, HU-28, HU-29, HU-30, HU-31, HU-32, HU-39, HU-40, HU-41, HU-42, HU-45, HU-50.
- **Doing:** HU-04, HU-20, HU-25, HU-34, HU-36, HU-37, HU-46, HU-49, HU-52.
- **To Do:** HU-33, HU-35, HU-38, HU-43, HU-44, HU-47, HU-48, HU-51, HU-53.

**Criterios de aceptación.** Las 53 tarjetas tienen 5 criterios cada una (265). Se cumplen 104, 63 están a medias, 96 no se cumplen y 2 no se pueden comprobar leyendo el código (piden un tiempo de respuesta que no se midió). Solo la HU-11 cumple los 5. **Por eso «Done» no quiere decir que se cumplan los 5 criterios**: quiere decir que la función se puede usar. Los que faltan están en la sección 4 y en un comentario de cada tarjeta.

## 2. Cómo se hizo

1. Se leyeron las 53 tarjetas del tablero con sus criterios (los de la tarjeta; no siempre coinciden con los de `Documentación/Plantilla historias de usuario.xlsx`).
2. Tres revisiones independientes compararon cada criterio con el código de `develop` (API, panel y app), citando archivo y línea. Después se comprobaron por aparte los hallazgos principales. Fue lectura de código: no se ejecutó la aplicación.
3. Luis aprobó la lista y la regla de estados, y se actualizó el tablero: 42 cambios de estado y un comentario en las 53 tarjetas. Al terminar se releyeron las 53: 35 Done, 9 Doing y 9 To Do.

**Límites:**

- Azure guarda como fecha de cierre el día del cambio (2026-11-24), no el día en que se hizo el trabajo. Las fechas reales están en los PR.
- El estado es el de `develop` el 2026-11-24. Producción estaba en `main` (release 3); desde el 2026-11-29 tiene la release 4 (#136). Después de esta foto, el #137 (2026-11-25) hizo que al editar un miembro también se rechacen documentos y correos repetidos (HU-07 y HU-09); el tablero de Azure no se volvió a actualizar.
- Antes de esta verificación, el tablero tenía 4 historias en Done (HU-01, HU-05, HU-06 y HU-53) y 49 en To Do. La HU-53 bajó a To Do: la tarjeta pide que el administrador genere una contraseña temporal, y eso no existe.
- Los casos más discutibles son HU-19 y HU-30: la función se puede usar, pero cumplen 0 y 1 de los 5 criterios.
- Las HU-54 a HU-66 de la plantilla no están en Azure y no entran en el porcentaje.

**Historias y requisitos se miden aparte.** Los 40 requisitos se evalúan con su texto en `Documentación/requisitos/matriz-de-requisitos.md`; las historias, con sus criterios. Por ejemplo, el texto de RQF-04 pide controlar el estado de la membresía y calcular el vencimiento, no un catálogo de planes (HU-35 a HU-38).

## 3. Las 53 historias

Los números son los de los criterios de la tarjeta.

| HU | ID Azure | Historia | Estado | Completos | A medias | No cumple | Resumen |
|---|---|---|---|---|---|---|---|
| HU-01 | 35 | Crear cuenta de usuario del sistema | Done | 2, 5 (2 de 5) | 1, 3, 4 | — | El admin crea el acceso del personal con rol por invitación de correo; la persona pone su clave y entra. |
| HU-02 | 36 | Consultar cuentas de personal registradas | Done | 1, 3, 4 (3 de 5) | 5 | 2 | La página Equipo (solo admin) lista todas las cuentas con rol y estado; faltan filtros. |
| HU-03 | 37 | Editar cuenta de personal existente | Done | 2, 3, 5 (3 de 5) | 1 | 4 | El admin edita nombre y rol desde Equipo; la contraseña no se puede cambiar desde ahí. |
| HU-04 | 38 | Eliminar cuenta de personal | Doing | 2, 3, 5 (3 de 5) | 1 | 4 | No existe eliminar: solo desactivar. El efecto buscado (que ya no entre) sí se logra. |
| HU-05 | 39 | Iniciar sesión en el sistema | Done | 1, 2, 5 (3 de 5) | — | 3, 4 | El inicio de sesión con correo y contraseña funciona y lleva a cada rol a su pantalla. |
| HU-06 | 40 | Cerrar sesión (manual y automático por inactividad) | Done | 1, 4 (2 de 5) | 2 | 3, 5 | Se cierra a mano desde cualquier pantalla y solo por inactividad, pero a los 30 minutos y sin invalidar el token. |
| HU-07 | 41 | Registrar nuevo perfil de miembro | Done | 3, 4, 5 (3 de 5) | 1, 2 | — | Admin y recepción registran miembros con un formulario de 5 pasos, con QR y plan. |
| HU-08 | 42 | Consultar perfil de miembro | Done | 2, 4 (2 de 5) | 1 | 3 | Se busca al miembro y se abre su ficha con datos y plan; falta el historial de asistencia y en el celular la ficha no se abre. |
| HU-09 | 43 | Editar perfil de miembro | Done | 1, 5 (2 de 5) | 3 | 2, 4 | La ficha permite editar los datos del miembro y se guardan. |
| HU-10 | 44 | Desactivar perfil de miembro | Done | 1, 3, 4 (3 de 5) | 2 | 5 | Se desactiva y reactiva al miembro y deja de poder entrar; no se guarda fecha ni motivo. |
| HU-11 | 49 | Registrar membresía y calcular fecha de vencimiento | Done | 1, 2, 3, 4, 5 (5 de 5) | — | — | El plan se registra en el alta o en la ficha y el vencimiento se calcula solo. |
| HU-12 | 50 | Consultar estado de membresía | Done | 2, 3, 4, 5 (4 de 5) | 1 | — | La lista dice al día, vencido o congelado con color, y la ficha muestra plan y fechas. |
| HU-13 | 51 | Actualizar estado de membresía automáticamente | Done | 2, 3 (2 de 5) | 1, 5 | 4 | Las vencidas se ven y se bloquean solas porque el estado se calcula en cada consulta; no hay proceso que las marque. |
| HU-14 | 52 | Registrar entrada por código QR o de barras | Done | 3, 4 (2 de 5) | 1, 2, 5 | — | La recepción escanea el QR (cámara o lector) en Check-in y la entrada queda registrada; falta el sonido y el código de barras es a medias. |
| HU-15 | 53 | Validar membresía en el momento del check-in | Done | 1, 2, 3, 4 (4 de 5) | 5 | — | El check-in valida solo la membresía y niega el paso a vencidos, sin plan, congelados y desactivados. |
| HU-16 | 59 | Consultar métricas del día en el dashboard | Done | 1, 5 (2 de 5) | 2 | 3 | El Dashboard muestra ingresos del día, miembros activos y los que vencen en 7 días, y se actualiza cada minuto. |
| HU-17 | 60 | Detectar y clasificar miembros inactivos | Done | 1, 3 (2 de 5) | 2, 4 | 5 | Un proceso diario detecta inactivos según el umbral y los clasifica; el admin los ve en la campana, aunque solo en 2 niveles y máximo 5. |
| HU-18 | 61 | Configurar umbrales de inactividad | Done | 2, 3 (2 de 5) | 1 | 4, 5 | En Configuración el admin cambia los días de la alerta amarilla y la roja y el motor los usa; son dos umbrales, no tres. |
| HU-19 | 68 | Enviar mensaje de retención a miembro inactivo | Done | — (0 de 5) | 1, 2, 3, 4, 5 | — | Desde Miembros (filtro En riesgo), la campana de avisos o una campaña a Inactivos se le escribe al inactivo; por WhatsApp es a mano (wa.me) y exige que haya aceptado mensajes comerciales. |
| HU-20 | 69 | Consultar historial de mensajes de retención enviados | Doing | — (0 de 5) | 1, 5 | 2, 3, 4 | No hay pantalla de historial: los mensajes individuales se guardan en envio_mensaje pero nadie los muestra; solo se ven los destinatarios de cada campaña ya enviada. |
| HU-21 | 70 | Crear campaña de mensajes segmentada | Done | 2, 4 (2 de 5) | 1, 3, 5 | — | El admin crea campañas a Todos, Inactivos (con días), Nuevos o Próximos a vencer, por WhatsApp o correo, para lanzar a mano o programadas. |
| HU-22 | 71 | Consultar campañas programadas y ejecutadas | Done | 3, 5 (2 de 5) | 1, 2 | 4 | La pantalla Campañas lista las pendientes, enviadas y canceladas con sus conteos. |
| HU-23 | 72 | Editar campaña programada | Done | 1, 2, 5 (3 de 5) | — | 3, 4 | El botón Editar de una campaña no enviada permite cambiar mensaje, segmento, canal y fecha. |
| HU-24 | 73 | Crear plantilla de mensaje reutilizable | Done | 1, 2 (2 de 5) | 3, 4, 5 | — | El admin crea plantillas con variables y las usa en campañas. |
| HU-25 | 78 | Calcular racha de asistencia del miembro | Doing | 1, 2 (2 de 5) | — | 3, 4, 5 | La racha solo se ve unos 5 segundos en la pantalla de check-in de recepción al ingresar; ni la app del miembro ni la ficha la muestran. |
| HU-26 | 79 | Mostrar mensaje motivacional al alcanzar un hito | Done | 1, 2, 4 (3 de 5) | 5 | 3 | Al registrar el ingreso que cumple un hito, la pantalla de check-in muestra el hito y su mensaje (a la app no le llega mensaje, solo queda en Mis logros). |
| HU-27 | 80 | Configurar hitos de asistencia y mensajes motivacionales | Done | 1, 2, 4, 5 (4 de 5) | 3 | — | En Configuración el admin crea hitos de racha o de total de asistencias con su mensaje y los activa o desactiva. |
| HU-28 | 81 | Crear reto de asistencia | Done | 1, 3, 4, 5 (4 de 5) | — | 2 | El admin crea retos desde la pantalla Retos y los miembros se unen desde la app. |
| HU-29 | 82 | Consultar progreso de miembros en un reto | Done | 1, 2, 3 (3 de 5) | 5 | 4 | El botón Participantes muestra cada inscrito con su avance, porcentaje y estado. |
| HU-30 | 83 | Editar reto de asistencia | Done | 2 (1 de 5) | 1, 5 | 3, 4 | El botón Editar de un reto activo o programado cambia nombre, descripción, meta, fechas, recompensa y segmento. |
| HU-31 | 84 | Notificar al completar un reto | Done | 1, 2, 4, 5 (4 de 5) | 3 | — | Al completar, el check-in lo muestra y al miembro le queda un mensaje en la bandeja de la app. |
| HU-32 | 54 | Registrar check-in manual por el administrador | Done | 2, 3, 4 (3 de 5) | 1 | 5 | Se puede registrar la entrada a mano escribiendo el documento; no se puede buscar por nombre y también lo puede hacer recepción. |
| HU-33 | 55 | Consultar historial de asistencia de un miembro | To Do | — (0 de 5) | — | 1, 2, 3, 4, 5 | No hay ninguna pantalla ni endpoint para que el administrador vea la asistencia de un miembro; solo el propio miembro la ve en su app. |
| HU-34 | 56 | Consultar listado global de asistencia del día | Doing | — (0 de 5) | 1, 2, 4 | 3, 5 | Check-in muestra «Ingresos de hoy», pero en realidad son los últimos 20 ingresos de cualquier día, sin hora, estado, filtros, total ni exportación. |
| HU-35 | 45 | Crear plan de membresía | To Do | — (0 de 5) | — | 1, 2, 3, 4, 5 | No hay catálogo de planes: son 7 tipos fijos en el código y Configuración solo cambia el precio sugerido de 6 de ellos. |
| HU-36 | 46 | Consultar catálogo de planes de membresía | Doing | — (0 de 5) | 1 | 2, 3, 4, 5 | El admin ve los precios de 6 planes fijos en Configuración; no hay catálogo y recepción no puede consultar los precios. |
| HU-37 | 47 | Editar plan de membresía | Doing | 2 (1 de 5) | 1, 4, 5 | 3 | Solo se puede editar el precio sugerido de 6 planes fijos; nombre, duración y descripción no. |
| HU-38 | 48 | Desactivar plan de membresía | To Do | — (0 de 5) | — | 1, 2, 3, 4, 5 | No existe desactivar ni reactivar planes; los tipos de plan están fijos en el código. |
| HU-39 | 57 | Congelar membresía de un miembro | Done | 1, 3, 4, 5 (4 de 5) | — | 2 | El admin congela y descongela desde la ficha y el vencimiento se corre solo; no hay fecha de fin programada. |
| HU-40 | 58 | Renovar membresía vencida de un miembro | Done | 1, 3, 4 (3 de 5) | 2 | 5 | Se renueva cambiando el plan y las fechas en la ficha; no hay botón de renovar ni aviso al miembro. |
| HU-41 | 62 | Visualizar gráfica de horas pico en el dashboard | Done | 3, 4, 5 (3 de 5) | 1, 2 | — | El Dashboard tiene la gráfica de horas pico con datos reales; muestra totales por hora, no promedios. |
| HU-42 | 63 | Visualizar listado de membresías próximas a vencer en el dashboard | Done | 3, 5 (2 de 5) | — | 1, 2, 4 | El Dashboard lista las membresías próximas a vencer, aunque con 30 días fijos, máximo 8 filas y sin abrir la ficha. |
| HU-43 | 64 | Generar reporte de asistencia por período | To Do | — (0 de 5) | — | 1, 2, 3, 4, 5 | No existe ningún reporte de asistencia por período, ni en la API ni en pantalla. |
| HU-44 | 65 | Ejecutar detección de inactividad de forma manual | To Do | — (0 de 5) | 2, 4, 5 | 1, 3 | Existe el endpoint POST /api/jobs/abandono/run, pero ninguna pantalla lo llama: el administrador no puede ejecutarlo desde la aplicación. |
| HU-45 | 74 | Cancelar campaña programada | Done | 1, 2, 3, 5 (4 de 5) | — | 4 | El botón Cancelar de una campaña no enviada pide confirmación, la pasa a CANCELADA y ya no se ejecuta. |
| HU-46 | 75 | Eliminar plantilla de mensaje | Doing | — (0 de 5) | — | 1, 2, 3, 4, 5 | No se puede eliminar: solo Desactivar (deja de ofrecerse en campañas, sigue en la lista y se puede reactivar). |
| HU-47 | 76 | Asignar etiqueta de comportamiento al miembro | To Do | — (0 de 5) | — | 1, 2, 3, 4, 5 | No hay API ni pantalla de etiquetas; las tablas existen pero el sistema solo las borra al eliminar la cuenta. |
| HU-48 | 77 | Consultar listado de miembros por etiqueta de comportamiento | To Do | — (0 de 5) | — | 1, 2, 3, 4, 5 | No hay etiquetas, así que no hay filtro ni listado por etiqueta. |
| HU-49 | 85 | Inscribir miembro a un reto de asistencia | Doing | 2, 5 (2 de 5) | 1 | 3, 4 | Solo el admin, y solo inscribiendo a todos los elegibles de una vez: no se puede escoger a un miembro y el recepcionista no tiene acceso. |
| HU-50 | 86 | Cancelar reto de asistencia activo | Done | 1, 3, 5 (3 de 5) | 2 | 4 | El botón Cancelar detiene el reto, avisa en la app a quienes iban en curso y conserva su avance. |
| HU-51 | 66 | Configurar datos generales del gimnasio | To Do | — (0 de 5) | 3 | 1, 2, 4, 5 | No hay pantalla ni endpoint para editar nombre, dirección, teléfono o logo; nombre y teléfono solo se escriben al registrar el gimnasio. |
| HU-52 | 67 | Configurar canal de comunicación para mensajes de retención | Doing | — (0 de 5) | 1, 5 | 2, 3, 4 | El admin elige WhatsApp o correo campaña por campaña; no hay configuración del canal, ni SMS, ni credenciales, ni prueba de envío. |
| HU-53 | 87 | Restablecer contraseña de cuenta de personal | To Do | — (0 de 5) | — | 1, 2, 3, 4, 5 | El admin no puede restablecer la clave de nadie; solo existe «Olvidé mi contraseña», que hace la propia persona. |

HU-08 (criterio 5) y HU-16 (criterio 4) tienen un criterio de tiempo que no se puede comprobar leyendo el código.

## 4. Criterios que faltan

### HU-01: Crear cuenta de usuario del sistema (Done)

- **1. El sistema valida que el nombre de usuario no exista previamente.** A medias: El usuario es el correo. Se valida que no exista, pero solo en el mismo gimnasio; si existe en otro, la invitación se envía y al aceptarla el UNIQUE global la tumba con un 503 genérico. (`backend/src/routes/staff.js:157-164; backend/src/routes/staff.js:548-556; backend/migrations/002_esquema_inicial.sql:45`)
- **3. La cuenta queda activa y disponible para inicio de sesión inmediatamente.** A medias: Lo que crea el admin es una invitación de 7 días; la cuenta solo existe y queda activa cuando la persona la acepta (ahí sí es inmediato). (`backend/src/routes/staff.js:178-190; backend/src/routes/staff.js:512-592`)
- **4. Se registra la fecha y hora de creación en el log del sistema.** A medias: La fecha y hora quedan en usuario.fecha_creacion e invitacion_staff.fecha_creacion (valor por defecto de la BD); no hay log del sistema: nadie inserta en auditoria. (`backend/migrations/002_esquema_inicial.sql:53; backend/migrations/003_invitacion_staff.sql:8; backend/migrations/009_auditoria_y_gamificacion.sql:27`)

### HU-02: Consultar cuentas de personal registradas (Done)

- **2. Se puede filtrar por nombre o por rol.** No cumple: No hay filtro ni búsqueda por nombre o rol, ni en la pantalla ni en la API. (`frontend/src/pages/StaffPage.jsx:354-376; backend/src/routes/staff.js:365`)
- **5. El listado se actualiza en tiempo real ante cualquier cambio.** A medias: Se refresca con los cambios propios; lo que haga otro admin o alguien que acepte la invitación no se ve hasta recargar (no hay sondeo ni tiempo real). (`frontend/src/pages/StaffPage.jsx:76; frontend/src/pages/StaffPage.jsx:137-141`)

### HU-03: Editar cuenta de personal existente (Done)

- **1. El administrador puede modificar nombre, rol y contraseña del usuario.** A medias: Se cambian nombre y rol; la contraseña no: el esquema es estricto y no la acepta, y el modal no la tiene. (`backend/src/routes/staff.js:42-49; frontend/src/pages/StaffPage.jsx:586-625`)
- **4. Se registra la fecha y el usuario que realizó la modificación.** No cumple: El UPDATE no guarda quién ni cuándo; usuario no tiene esas columnas y auditoria no la escribe nadie. (`backend/src/routes/staff.js:440-460; backend/migrations/002_esquema_inicial.sql:41-54`)

### HU-04: Eliminar cuenta de personal (Doing)

- **1. El administrador puede eliminar cualquier cuenta excepto la propia.** A medias: No hay DELETE de personal: se desactiva. Excluye la propia cuenta, pero también la del dueño (otro admin no puede). (`backend/src/routes/staff.js:401-449; frontend/src/pages/StaffPage.jsx:414-438`)
- **4. Se registra la eliminación en el log del sistema.** No cumple: No queda registro de la desactivación: ni log, ni fecha, ni quién. (`backend/src/routes/staff.js:452-471`)

### HU-05: Iniciar sesión en el sistema (Done)

- **3. El sistema bloquea la cuenta tras 5 intentos fallidos consecutivos.** No cumple: Solo hay un límite de 5 peticiones por minuto por IP; no cuenta fallos por cuenta ni la bloquea. (`backend/src/index.js:69-73; backend/src/index.js:106; backend/src/routes/auth.js:257`)
- **4. Se registra la fecha y hora de cada inicio de sesión.** No cumple: usuario.ultimo_acceso y la tabla sesion existen, pero nadie las escribe; solo hay un console.log del intento, antes de validar. (`backend/src/routes/auth.js:226; backend/src/routes/auth.js:265-284; backend/migrations/002_esquema_inicial.sql:50`)

### HU-06: Cerrar sesión (manual y automático por inactividad) (Done)

- **2. El sistema cierra la sesión automáticamente tras 15 minutos de inactividad.** A medias: El cierre automático existe, pero por defecto a los 30 minutos, no 15 (se cambia al compilar con VITE_INACTIVIDAD_MIN). Solo vive en el navegador. (`frontend/src/context/AuthContext.jsx:23-27; frontend/src/context/AuthContext.jsx:147-157; README.md:148`)
- **3. Al cerrar sesión se invalida el token activo.** No cumple: El logout del servidor no hace nada: el token sigue válido hasta 8 h; solo se borra del navegador. (`backend/src/routes/auth.js:322-326; frontend/src/context/AuthContext.jsx:223-226`)
- **5. Se registra la fecha y hora del cierre de sesión.** No cumple: No se guarda la fecha y hora del cierre en ninguna parte. (`backend/src/routes/auth.js:322-326`)

### HU-07: Registrar nuevo perfil de miembro (Done)

- **1. El formulario requiere nombre, apellido, documento de identidad y teléfono.** A medias: Exige nombre, documento y teléfono; el apellido no: es un solo campo «Nombre completo» que acepta solo el nombre. (`frontend/src/pages/MiembrosPage.jsx:410-417; frontend/src/pages/MiembrosPage.jsx:1377-1386; backend/src/routes/miembros.js:131-140`)
- **2. El sistema valida que el documento de identidad no esté registrado previamente.** A medias: Rechaza el documento de un miembro activo; el de un desactivado solo lo frena el UNIQUE del esquema original, que las migraciones no crean. (`backend/src/routes/miembros.js:743-747; backend/src/routes/miembros.js:872-874; ConsultasDB/Query_Inicial_Crear_Tablas.sql:71`)

### HU-08: Consultar perfil de miembro (Done)

- **1. Se puede buscar por nombre, documento o código QR.** A medias: Nombre y documento sí. Por QR solo sirve el texto cifrado del panel: el código FL-… que llega por correo y el QR de la app no encuentran a nadie. (`backend/src/routes/miembros.js:632-637; backend/src/routes/miembros.js:828; frontend/src/pages/MiembrosPage.jsx:1883-1894`)
- **3. Se muestra el historial de asistencia reciente.** No cumple: La ficha no muestra asistencias y la API del detalle no las devuelve (ultimo_ingreso va en la lista, pero no se pinta). (`frontend/src/pages/MiembrosPage.jsx:2072-2628; backend/src/routes/miembros.js:997-1052`)
- **5. Los resultados se muestran en menos de 2 segundos.** No se comprueba leyendo el código: No hay medición de esta búsqueda; leer el código no lo prueba. (`backend/src/routes/miembros.js:653-687`)

### HU-09: Editar perfil de miembro (Done)

- **2. El documento de identidad no puede ser modificado una vez registrado.** No cumple: El documento sí se puede cambiar en la ficha y en la API, y sin revisar si ya lo tiene otro miembro. (`backend/src/routes/miembros.js:257; frontend/src/pages/MiembrosPage.jsx:1122; frontend/src/pages/MiembrosPage.jsx:2362-2371`)
- **3. El sistema valida el formato de los datos antes de guardar.** A medias: Valida correo, largos y fecha de nacimiento; el teléfono solo exige 7 caracteres (acepta letras) y la ficha no repite la validación de 10 dígitos del alta. (`backend/src/routes/miembros.js:255-264; backend/src/routes/miembros.js:473; frontend/src/pages/MiembrosPage.jsx:1097-1111`)
- **4. Se registra quién y cuándo realizó la modificación.** No cumple: El UPDATE de miembro no guarda quién ni cuándo; solo los cambios de autorizaciones dejan constancia. (`backend/src/routes/miembros.js:594-600; backend/src/routes/miembros.js:1128-1135`)

### HU-10: Desactivar perfil de miembro (Done)

- **2. El sistema solicita confirmación antes de desactivar.** A medias: El botón Desactivar pide confirmación; desmarcar «Miembro activo» en la ficha y guardar desactiva sin preguntar. (`frontend/src/pages/MiembrosPage.jsx:2630-2664; frontend/src/pages/MiembrosPage.jsx:2619-2626`)
- **5. Se registra la fecha y motivo de la desactivación.** No cumple: Solo cambia activo = FALSE; no se pide motivo ni se guarda fecha. (`backend/src/routes/miembros.js:1158-1163`)

### HU-12: Consultar estado de membresía (Done)

- **1. Se puede buscar por nombre, documento o código QR del miembro.** A medias: Nombre y documento sí; por QR solo el texto cifrado del panel, no el FL-… del correo ni el QR de la app. (`backend/src/routes/miembros.js:632-637; backend/src/routes/miembros.js:828; frontend/src/pages/MiembrosPage.jsx:1883-1894`)

### HU-13: Actualizar estado de membresía automáticamente (Done)

- **1. El sistema ejecuta la verificación de vencimientos diariamente.** A medias: Hay una tarea diaria (9:00 y 14:00), pero solo busca planes por vencer para avisar por WhatsApp; no revisa los vencidos y en domingos y festivos no hace nada. (`backend/src/jobs/scheduler.js:55-71; backend/src/jobs/expiracion.js:58-83; backend/src/jobs/expiracion.js:157-165`)
- **4. Se registra en el log cada cambio de estado realizado automáticamente.** No cumple: No se registra ningún cambio de estado; solo quedan los avisos de WhatsApp enviados. (`backend/src/jobs/expiracion.js:143-286; backend/src/jobs/scheduler.js:59-64`)
- **5. El administrador puede ejecutar la verificación manualmente si lo requiere.** A medias: Existe POST /api/jobs/expiracion/run (solo admin), pero ninguna pantalla lo usa y lo que corre son avisos, no el marcado de vencidas. (`backend/src/routes/jobs.js:32-41; backend/src/index.js:137`)

### HU-14: Registrar entrada por código QR o de barras (Done)

- **1. El sistema acepta lectura de código QR y código de barras.** A medias: El QR funciona por cámara y por lector. El código de barras solo sirve con lector tipo teclado y el documento (o el código FL) codificado, eligiendo el método a mano; la cámara lo manda como QR y un documento leído así da «no encontrado». El sistema no genera códigos de barras para los miembros. (`frontend/src/pages/CheckinPage.jsx:92-113, 156, 330; frontend/src/lib/checkin.js:38-49; backend/src/routes/checkin.js:51`)
- **2. El registro se completa en menos de 2 segundos tras el escaneo.** A medias: Solo está medido el backend en local (p95 13 ms, máximo 15 ms con 200 miembros); no hay medición de punta a punta (lector + navegador + Render/Neon). (`Documentación/evidencias/rqnf-01-checkin.md:5, 53-57; backend/scripts/medir-checkin.js:4-11`)
- **5. El sistema emite una alerta visual y sonora si la membresía no está activa.** A medias: Hay alerta visual (y vibración en celular), pero ningún sonido: no existe Audio/AudioContext/play en frontend/src. (`frontend/src/pages/CheckinPage.jsx:161-169, 230-238, 304-309`)

### HU-15: Validar membresía en el momento del check-in (Done)

- **5. El resultado de la validación queda registrado junto con la entrada.** A medias: La entrada permitida guarda valido=TRUE fijo. Los intentos negados no quedan en checkin: van como aviso en notificacion (máximo uno cada 10 min) y el del desactivado no queda en ninguna parte. (`backend/src/routes/checkin.js:94-99; backend/src/lib/accesos.js:34-57`)

### HU-16: Consultar métricas del día en el dashboard (Done)

- **2. Las métricas se actualizan en tiempo real.** A medias: Se recarga sola cada 60 s con la pestaña visible; no es tiempo real. (`frontend/src/pages/DashboardPage.jsx:50, 246-259`)
- **3. Se puede ver comparativa con el día anterior.** No cumple: No hay comparación con ayer. Además «+12 este mes», «Por encima del promedio» y «100% operativos» son textos fijos que no salen de los datos. (`frontend/src/pages/DashboardPage.jsx:406, 416, 452, 481; backend/src/routes/dashboard.js:308-323`)
- **4. El dashboard carga en menos de 3 segundos.** No se comprueba leyendo el código: No hay ninguna medición de carga del dashboard en el repositorio. (`backend/src/routes/dashboard.js:161-323`)

### HU-17: Detectar y clasificar miembros inactivos (Done)

- **2. Los miembros se clasifican en niveles: riesgo bajo, medio y alto.** A medias: Solo hay dos niveles (AMARILLA y ROJA), no tres (bajo, medio y alto). (`backend/src/jobs/abandono.js:35-39; backend/migrations/002_esquema_inicial.sql:231-232`)
- **4. Cada miembro inactivo muestra días desde su última visita.** A medias: Los días se ven en la campana (máximo 5) y en el Dashboard (máximo 4); la lista completa (Miembros, filtro «En riesgo») no los muestra. (`backend/src/routes/notificaciones.js:51, 183-192, 253-262; frontend/src/pages/DashboardPage.jsx:540-554; frontend/src/pages/MiembrosPage.jsx:1939-1980`)
- **5. El listado puede filtrarse por nivel de riesgo.** No cumple: Hay un filtro «En riesgo» general, pero no por nivel; la campana tampoco filtra. (`frontend/src/pages/MiembrosPage.jsx:271-279, 1239-1250`)

### HU-18: Configurar umbrales de inactividad (Done)

- **1. El administrador puede definir los días para riesgo bajo, medio y alto.** A medias: Solo dos umbrales (amarilla y roja); falta el tercero. (`frontend/src/pages/ConfigPage.jsx:316-339; backend/src/routes/config.js:37-38`)
- **4. Los valores anteriores quedan registrados con fecha de modificación.** No cumple: Se sobrescriben; solo queda la fecha y el usuario del último cambio, no los valores anteriores. (`backend/src/routes/config.js:86-92`)
- **5. Se establece un valor por defecto: 7, 14 y 21 días.** No cumple: Los valores por defecto son 7 y 15, no 7, 14 y 21. (`backend/src/routes/config.js:44; backend/src/jobs/abandono.js:29; backend/migrations/012_alerta_abandono_como_produccion.sql:74-75`)

### HU-19: Enviar mensaje de retención a miembro inactivo (Done)

- **1. El administrador selecciona uno o varios miembros del listado de inactivos.** A medias: Solo de a uno por fila (botón Avisar); no hay casillas para escoger varios. Varios a la vez solo con una campaña a todo el segmento Inactivos. (`frontend/src/pages/MiembrosPage.jsx:1246; frontend/src/pages/MiembrosPage.jsx:1978; frontend/src/components/MenuNotificaciones.jsx:193-204`)
- **2. Puede elegir una plantilla existente o escribir un mensaje personalizado.** A medias: El mensaje individual es un texto fijo del servidor (se puede retocar ya dentro de WhatsApp); plantilla o texto propio solo en campañas. (`backend/src/lib/mensajes.js:45; frontend/src/pages/MiembrosPage.jsx:976-981; frontend/src/pages/CampanasPage.jsx:361-386`)
- **3. El mensaje se envía por el canal configurado (WhatsApp, SMS, correo).** A medias: WhatsApp (a mano, o solo si el módulo del servidor está activo) y correo (solo en campañas); SMS no existe y no hay canal configurable por el gimnasio. (`backend/src/routes/notificaciones.js:370; backend/src/routes/campanas.js:86; frontend/src/pages/MiembrosPage.jsx:978`)
- **4. El sistema confirma el envío exitoso y registra la fecha.** A medias: La fecha sí se guarda en envio_mensaje, pero «Enviado» solo significa que se abrió WhatsApp: el propio código dice que no puede confirmar la entrega. (`backend/src/lib/contacto-miembro.js:163-173; backend/src/routes/notificaciones.js:564-573; frontend/src/pages/MiembrosPage.jsx:985-986`)
- **5. El miembro contactado queda marcado como notificado.** A medias: En el envío individual la marca vive solo en la pantalla y se pierde al recargar (la alerta no cambia de estado); solo en campañas queda ENVIADO en la base. (`frontend/src/pages/MiembrosPage.jsx:315; frontend/src/components/MenuNotificaciones.jsx:32; backend/src/routes/notificaciones.js:570-580; backend/src/lib/campanas.js:221`)

### HU-20: Consultar historial de mensajes de retención enviados (Doing)

- **1. El historial muestra destinatario, mensaje, fecha y canal de envío.** A medias: Solo campaña por campaña: nombre, estado y un mensaje recalculado con los datos de hoy (no el enviado), sin la fecha por destinatario. Los individuales no se ven en ningún lado. (`frontend/src/pages/CampanasPage.jsx:508-543; backend/src/routes/campanas.js:457-480; backend/src/lib/contacto-miembro.js:96-105`)
- **2. Se puede filtrar por fecha, miembro o canal.** No cumple: Ni la API ni la pantalla filtran por fecha, miembro o canal. (`backend/src/routes/campanas.js:295-311; frontend/src/pages/CampanasPage.jsx:409-465`)
- **3. Se indica si el miembro regresó al gimnasio tras el mensaje.** No cumple: Ninguna vista dice si el miembro volvió después del mensaje; la alerta se cierra como GESTIONADA por dentro y no se muestra. (`backend/src/routes/campanas.js:467-479; backend/src/jobs/abandono.js:142-145`)
- **4. El historial puede exportarse en formato Excel.** No cumple: La única exportación del sistema es un CSV de miembros y planes en el Dashboard; no exporta mensajes ni es Excel. (`backend/src/routes/dashboard.js:383-428`)
- **5. Solo accesible para el rol Administrador.** A medias: Lo que existe (campañas y destinatarios) es solo para admin, pero el historial de mensajes individuales no existe. (`backend/src/routes/campanas.js:121; frontend/src/App.jsx:97`)

### HU-21: Crear campaña de mensajes segmentada (Done)

- **1. Se puede segmentar por nivel de inactividad, plan de membresía o etiqueta.** A medias: Por días de inactividad sí; por plan de membresía y por etiqueta no. (`backend/src/lib/segmentos.js:23; backend/src/lib/segmentos.js:6-7; frontend/src/pages/CampanasPage.jsx:337-351`)
- **3. Se puede previsualizar la lista de destinatarios antes de crear la campaña.** A medias: La API devuelve una muestra de hasta 10 nombres, pero la pantalla solo muestra cantidades; nunca se ve la lista antes de crear. (`backend/src/routes/campanas.js:339; frontend/src/pages/CampanasPage.jsx:325-327`)
- **5. La campaña puede guardarse como borrador antes de programarla.** A medias: No hay estado borrador; «Cuando yo lo lance» la guarda sin enviar y luego se puede programar, pero queda como PROGRAMADA («Por enviar»). (`backend/src/routes/campanas.js:351; backend/migrations/015_qr_dinamico_retos_campanas.sql:128; frontend/src/pages/CampanasPage.jsx:371`)

### HU-22: Consultar campañas programadas y ejecutadas (Done)

- **1. Se muestran campañas en estado: borrador, programada y ejecutada.** A medias: Programada y enviada sí (y cancelada); el estado borrador no existe. (`frontend/src/pages/CampanasPage.jsx:36-40; backend/migrations/015_qr_dinamico_retos_campanas.sql:128`)
- **2. Cada campaña muestra nombre, fecha, destinatarios y canal.** A medias: Nombre y canal siempre; el número de destinatarios solo en las enviadas (en las demás, el segmento) y las manuales sin enviar no muestran fecha. (`frontend/src/pages/CampanasPage.jsx:425-433`)
- **4. Se puede filtrar por estado o rango de fechas.** No cumple: No hay filtro por estado ni por fechas, ni en la API ni en la pantalla. (`backend/src/routes/campanas.js:295-311; frontend/src/pages/CampanasPage.jsx:409-419`)

### HU-23: Editar campaña programada (Done)

- **3. El sistema muestra una advertencia si la ejecución está próxima (menos de 1 hora).** No cumple: No hay ninguna advertencia cuando falta menos de 1 hora. (`frontend/src/pages/CampanasPage.jsx:166-179; backend/src/routes/campanas.js:360-383`)
- **4. Los cambios quedan registrados con fecha y usuario que los realizó.** No cumple: El UPDATE no guarda quién ni cuándo editó; no hay columnas ni se escribe en auditoria. (`backend/src/routes/campanas.js:373-381; backend/migrations/015_qr_dinamico_retos_campanas.sql:109-130`)

### HU-24: Crear plantilla de mensaje reutilizable (Done)

- **3. Las plantillas pueden usarse en mensajes individuales y campañas.** A medias: Solo en campañas; los mensajes individuales usan un texto fijo. (`frontend/src/pages/CampanasPage.jsx:361-367; backend/src/lib/mensajes.js:29-46`)
- **4. Se puede previsualizar la plantilla con datos de ejemplo.** A medias: La vista previa con datos de ejemplo sale al elegirla en el formulario de campaña, no donde se crea la plantilla. (`frontend/src/pages/CampanasPage.jsx:42-52; frontend/src/pages/CampanasPage.jsx:390-394; frontend/src/pages/CampanasPage.jsx:490-505`)
- **5. Las plantillas pueden ser editadas o eliminadas en cualquier momento.** A medias: La API edita y «elimina» (solo desactiva), pero la pantalla solo deja Activar/Desactivar. (`backend/src/routes/campanas.js:144-175; frontend/src/pages/CampanasPage.jsx:483-485`)

### HU-25: Calcular racha de asistencia del miembro (Doing)

- **3. La racha se muestra en el perfil del miembro.** No cumple: La API de la app no devuelve la racha y ni el perfil ni el inicio la muestran. (`backend/src/routes/cliente.js:389-397; fitloyalty_cliente/lib/cliente/screens/perfil_screen.dart:68-90; fitloyalty_cliente/lib/cliente/screens/dashboard_tab.dart:130-158`)
- **4. El administrador también puede consultar la racha de cualquier miembro.** No cumple: Solo aparece al registrar un ingreso; la ficha y la lista del miembro no la traen. (`frontend/src/pages/CheckinPage.jsx:442-444; backend/src/routes/miembros.js:1010-1046`)
- **5. Se registra la racha máxima histórica del miembro.** No cumple: No hay columna ni cálculo de racha máxima; la racha ni siquiera se guarda. (`backend/src/lib/gamificacion.js:109-115`)

### HU-26: Mostrar mensaje motivacional al alcanzar un hito (Done)

- **3. El mensaje puede enviarse también por el canal de comunicación configurado.** No cumple: El hito no genera envío por WhatsApp o correo ni mensaje en la bandeja de la app. (`backend/src/lib/gamificacion.js:89-101; backend/src/routes/cliente.js:523-524`)
- **5. Los hitos y mensajes son configurables por el administrador.** A medias: Se define al crear y se activa/desactiva; la pantalla no deja cambiar el mensaje y recrear el mismo tipo y valor da 409 aunque esté desactivado. (`frontend/src/components/HitosConfig.jsx:31-54; backend/src/routes/config.js:323-358; ConsultasDB/Query_Inicial_Crear_Tablas.sql:325`)

### HU-27: Configurar hitos de asistencia y mensajes motivacionales (Done)

- **3. Se pueden crear, editar y eliminar hitos en cualquier momento.** A medias: Crear sí; editar solo por API; eliminar es desactivar (y la pantalla ni llama al DELETE). (`frontend/src/components/HitosConfig.jsx:46-84; backend/src/routes/config.js:323-358; backend/src/routes/config.js:360-380`)

### HU-28: Crear reto de asistencia (Done)

- **2. Se puede definir si el reto es individual o grupal.** No cumple: No existe individual/grupal: todos los retos son individuales. (`backend/src/routes/retos.js:40-48; ConsultasDB/Query_Inicial_Crear_Tablas.sql:375-395`)

### HU-29: Consultar progreso de miembros en un reto (Done)

- **4. Se puede filtrar por miembros que cumplieron o no la meta.** No cumple: Solo salen ordenados con su estado; no hay filtro de cumplieron / no cumplieron. (`frontend/src/pages/RetosPage.jsx:310-333; backend/src/routes/retos.js:217-226`)
- **5. El ranking del reto es visible para el administrador.** A medias: La lista va ordenada por avance, pero sin puesto; los que completan empatan en 100 % y salen por nombre, no por quién llegó primero. (`backend/src/routes/retos.js:224; frontend/src/pages/RetosPage.jsx:313-331`)

### HU-30: Editar reto de asistencia (Done)

- **1. Solo se pueden editar retos en estado activo o no iniciado.** A medias: La pantalla lo respeta, pero la API solo bloquea los cancelados: acepta editar uno terminado. (`frontend/src/pages/RetosPage.jsx:252; frontend/src/pages/RetosPage.jsx:272-276; backend/src/routes/retos.js:154`)
- **3. El sistema notifica a los inscritos si hay cambios relevantes.** No cumple: Al editar no se avisa a los inscritos; solo se avisa a quien con el cambio completa el reto. (`backend/src/routes/retos.js:170-181`)
- **4. Los cambios quedan registrados con fecha y usuario.** No cumple: No se guarda quién ni cuándo editó. (`backend/src/routes/retos.js:161-167; ConsultasDB/Query_Inicial_Crear_Tablas.sql:375-395`)
- **5. No se pueden editar retos ya finalizados.** A medias: La pantalla oculta Editar, pero la API lo permite y con una fecha de fin nueva el reto vuelve a ACTIVO. (`frontend/src/pages/RetosPage.jsx:252; backend/src/routes/retos.js:154; backend/src/lib/retos.js:57-70`)

### HU-31: Notificar al completar un reto (Done)

- **3. La notificación se envía por el canal de comunicación configurado.** A medias: Siempre a la bandeja de la app, sin canal configurable; por WhatsApp solo si el admin lo envía a mano desde la campana de avisos. (`backend/src/lib/retos.js:145-150; frontend/src/components/MenuNotificaciones.jsx:104-119`)

### HU-32: Registrar check-in manual por el administrador (Done)

- **1. El administrador puede buscar al miembro por nombre o documento.** A medias: Solo por documento exacto. En Check-in no hay búsqueda por nombre (la hay en Miembros, pero allí no se puede registrar el ingreso). (`frontend/src/pages/CheckinPage.jsx:396-407; backend/src/routes/checkin.js:196-203`)
- **5. El proceso está disponible únicamente para el rol Administrador.** No cumple: La recepcionista también puede hacer el check-in manual. (`backend/src/routes/checkin.js:116; frontend/src/App.jsx:73; frontend/src/components/Sidebar.jsx:9`)

### HU-33: Consultar historial de asistencia de un miembro (To Do)

- **1. Se puede filtrar por rango de fechas.** No cumple: Ningún endpoint de asistencia del panel recibe miembro ni rango de fechas. (`backend/src/routes/checkin.js:320-345; backend/src/routes/asistencia.js:27-61`)
- **2. El historial muestra fecha, hora y tipo de registro (QR, manual).** No cumple: La ficha del miembro no muestra asistencia. DashboardUsuario.jsx (tabla con fecha, hora y método) es código muerto: no está en ninguna ruta y lista todo el gimnasio. (`frontend/src/App.jsx:54-109; frontend/src/pages/DashboardUsuario.jsx:25-33`)
- **3. Se indica el total de visitas en el período consultado.** No cumple: Solo hay un total global del gimnasio y ninguna pantalla activa lo consume. El resumen por miembro es de la app móvil del propio miembro. (`backend/src/routes/asistencia.js:43-56; backend/src/routes/cliente.js:315-340`)
- **4. El historial puede exportarse en formato PDF o Excel.** No cumple: La única exportación del sistema es un CSV de miembros y planes; no hay PDF ni Excel (tampoco librerías en package.json). (`backend/src/routes/dashboard.js:383-435`)
- **5. La consulta está disponible únicamente para el rol Administrador.** No cumple: La consulta no existe; lo más parecido (/api/asistencia, sin pantalla) permite admin y recepción. (`backend/src/routes/asistencia.js:22`)

### HU-34: Consultar listado global de asistencia del día (Doing)

- **1. El listado se actualiza en tiempo real con cada nuevo check-in.** A medias: Se refresca al registrar desde esa pantalla y cada 15 s (consulta periódica, no tiempo real), y la consulta no filtra por el día de hoy. (`frontend/src/pages/CheckinPage.jsx:66-88, 188, 259, 464-465; backend/src/routes/checkin.js:327-339`)
- **2. Muestra nombre, hora de entrada y estado de membresía de cada asistente.** A medias: Muestra nombre, método y documento; no muestra la hora de entrada (aunque la API la manda) ni el estado de la membresía. (`frontend/src/pages/CheckinPage.jsx:474-484`)
- **3. Se puede filtrar por hora o por estado de membresía.** No cumple: No hay filtro por hora ni por estado. (`frontend/src/pages/CheckinPage.jsx:461-487; backend/src/routes/checkin.js:325-339`)
- **4. Muestra el total acumulado de ingresos del día.** A medias: El total del día está en el Dashboard, solo para el administrador; el listado no lo muestra y recepción no lo ve. (`frontend/src/pages/DashboardPage.jsx:408-417; backend/src/routes/dashboard.js:170-174`)
- **5. El listado puede exportarse al cierre del día.** No cumple: No se puede exportar la asistencia; el CSV es de miembros y planes. (`backend/src/routes/dashboard.js:383-435`)

### HU-35: Crear plan de membresía (To Do)

- **1. El formulario requiere nombre del plan, duración en días y precio.** No cumple: No hay formulario para crear un plan; los nombres y las duraciones están fijos en el código. (`frontend/src/pages/ConfigPage.jsx:138-236; backend/src/routes/miembros.js:149; frontend/src/pages/MiembrosPage.jsx:141-146, 266`)
- **2. El sistema valida que no exista otro plan activo con el mismo nombre.** No cumple: La tabla plan_membresia existe pero nadie la escribe; no hay validación de nombre repetido. (`backend/src/lib/planes.js:4-7; backend/migrations/002_esquema_inicial.sql:57-66`)
- **3. El plan queda disponible para ser asignado a miembros inmediatamente.** No cumple: Al miembro solo se le asigna uno de los 7 tipos fijos (hay CHECK en la base). (`frontend/src/pages/MiembrosPage.jsx:266, 1587-1595; backend/migrations/004_extender_miembro_cobros.sql:82`)
- **4. Se puede agregar una descripción opcional al plan.** No cumple: La configuración no tiene descripción del plan. (`backend/src/routes/config.js:21-42`)
- **5. Se registra la fecha de creación del plan.** No cumple: La columna existe en plan_membresia, pero ninguna parte del código inserta planes. (`backend/migrations/002_esquema_inicial.sql:65`)

### HU-36: Consultar catálogo de planes de membresía (Doing)

- **1. El sistema muestra todos los planes activos con nombre, duración y precio.** A medias: Solo nombre y precio de 6 tipos fijos, sin duración ni estado. (`frontend/src/pages/ConfigPage.jsx:130-236`)
- **2. Se pueden filtrar planes por estado (activo/inactivo).** No cumple: Los planes no tienen estado activo/inactivo ni filtro. (`backend/src/routes/config.js:21-42; backend/migrations/004_extender_miembro_cobros.sql:28-51`)
- **3. La consulta está disponible para ambos roles.** No cumple: Solo admin: a recepción la API le responde 403 y en el alta ni siquiera le llega el precio sugerido. (`backend/src/routes/config.js:105-108; frontend/src/App.jsx:102-109; frontend/src/pages/MiembrosPage.jsx:531-538`)
- **4. Los planes se muestran ordenados por precio ascendente por defecto.** No cumple: Orden fijo en el código, no por precio. (`frontend/src/pages/ConfigPage.jsx:139-236`)
- **5. El catálogo se actualiza en tiempo real.** No cumple: Se carga una sola vez al abrir la página. (`frontend/src/pages/ConfigPage.jsx:65; frontend/src/pages/MiembrosPage.jsx:540`)

### HU-37: Editar plan de membresía (Doing)

- **1. Se pueden modificar nombre, duración, precio y descripción.** A medias: Solo el precio. Y el de «Clases sueltas» nunca se sugiere: se guarda como plan_clases_suelta_valor y el alta busca plan_clases_sueltas_valor. (`frontend/src/pages/ConfigPage.jsx:139-236; backend/src/routes/config.js:24-29, 242-248; frontend/src/lib/formularioMiembro.js:28; frontend/src/pages/MiembrosPage.jsx:905`)
- **3. El sistema solicita confirmación si hay miembros activos con ese plan.** No cumple: Guarda directo, sin revisar miembros activos ni pedir confirmación. (`frontend/src/pages/ConfigPage.jsx:67-90`)
- **4. Se registra quién y cuándo realizó la modificación.** A medias: Solo queda la fecha del último guardado de toda la configuración; no queda quién ni qué plan cambió. (`backend/src/routes/config.js:243-245; backend/migrations/004_extender_miembro_cobros.sql:48`)
- **5. Los cambios se reflejan inmediatamente en el catálogo.** A medias: No hay catálogo; el precio nuevo se ve en Configuración y como sugerencia en el alta (solo al admin y al recargar). (`frontend/src/pages/ConfigPage.jsx:79-82; frontend/src/pages/MiembrosPage.jsx:531-540`)

### HU-38: Desactivar plan de membresía (To Do)

- **1. El administrador puede desactivar cualquier plan activo.** No cumple: No hay estado del plan ni endpoint para desactivarlo. (`backend/src/routes/config.js:21-42; backend/src/routes/miembros.js:149`)
- **2. El sistema advierte si hay miembros activos con ese plan.** No cumple: No hay desactivación, así que no hay advertencia. (`frontend/src/pages/ConfigPage.jsx:67-90`)
- **3. Las membresías vigentes no se ven afectadas por la desactivación.** No cumple: No hay desactivación de planes que evaluar. (`backend/src/lib/planes.js:4-7`)
- **4. El plan desactivado no aparece en el catálogo de asignación.** No cumple: La lista para asignar siempre trae los 7 tipos. (`frontend/src/pages/MiembrosPage.jsx:266, 1592-1594, 2202`)
- **5. El plan puede ser reactivado en cualquier momento.** No cumple: No existe la reactivación de planes. (`backend/src/routes/config.js:139-257`)

### HU-39: Congelar membresía de un miembro (Done)

- **2. El administrador debe ingresar la fecha de inicio y fin del congelamiento.** No cumple: La pantalla solo pide el motivo y congela desde hoy. La API acepta fecha de inicio opcional; la de fin no existe. (`backend/src/routes/miembros.js:1283-1286; frontend/src/pages/MiembrosPage.jsx:868-871; frontend/src/pages/MiembrosPage.jsx:2310-2325`)

### HU-40: Renovar membresía vencida de un miembro (Done)

- **2. La nueva fecha de vencimiento se calcula desde el día de la renovación.** A medias: Calcula desde el campo «Inicio», que viene con la fecha vieja; solo sale bien si la persona escribe la fecha de hoy a mano. (`frontend/src/pages/MiembrosPage.jsx:826-829; frontend/src/pages/MiembrosPage.jsx:896-902`)
- **5. Se notifica al miembro de la renovación exitosa.** No cumple: Guardar el plan no envía nada al miembro (ni WhatsApp, ni correo, ni mensaje en la app). (`backend/src/routes/miembros.js:1485-1492`)

### HU-41: Visualizar gráfica de horas pico en el dashboard (Done)

- **1. La gráfica muestra el promedio de ingresos por hora del día.** A medias: Muestra el total de ingresos por hora del periodo, no el promedio. (`backend/src/routes/dashboard.js:355-370; frontend/src/pages/DashboardPage.jsx:141-183, 486-513`)
- **2. Se puede filtrar por día de la semana o rango de fechas.** A medias: Solo tres periodos fijos (hoy, 7 y 30 días); no se puede por día de la semana ni con fechas a elección. (`frontend/src/pages/DashboardPage.jsx:53-57, 497-509; backend/src/routes/dashboard.js:337-341`)

### HU-42: Visualizar listado de membresías próximas a vencer en el dashboard (Done)

- **1. Muestra miembros cuya membresía vence en los próximos 7 días por defecto.** No cumple: El listado es de 30 días fijos (LIMIT 8); los 7 días solo existen como un número en la tarjeta «Vencen en 7 días». (`backend/src/routes/dashboard.js:181-189, 248-259; frontend/src/pages/DashboardPage.jsx:573-575`)
- **2. El período puede configurarse entre 3 y 30 días.** No cumple: Los 7 y 30 días están escritos en el código; la configuración de días no afecta al dashboard. (`backend/src/routes/dashboard.js:186, 255`)
- **4. Se puede acceder directamente al perfil del miembro desde el listado.** No cumple: El botón va a /admin/miembros?doc=..., pero Miembros solo lee ?q=: cae en la lista completa sin abrir la ficha. Igual «Ver todos» con ?vencio=1. (`frontend/src/pages/DashboardPage.jsx:305-310, 619-628; frontend/src/pages/MiembrosPage.jsx:524-528`)

### HU-43: Generar reporte de asistencia por período (To Do)

- **1. Se puede definir un rango de fechas personalizado.** No cumple: No hay pantalla de reportes; los únicos periodos son los fijos de horas pico. (`backend/src/routes/dashboard.js:337-341; frontend/src/App.jsx:54-109`)
- **2. El reporte incluye total de visitas, miembros únicos y promedio diario.** No cumple: Nadie calcula visitas, miembros únicos y promedio diario de un período. (`backend/src/routes/asistencia.js:43-56`)
- **3. El reporte puede exportarse en PDF y Excel.** No cumple: Solo hay un CSV de miembros; no hay generación de PDF ni Excel en backend ni frontend. (`backend/src/routes/dashboard.js:383-435`)
- **4. Se puede filtrar por plan de membresía o grupo de miembros.** No cumple: Sin filtro por plan ni por grupo. (`backend/src/routes/asistencia.js:27-41`)
- **5. El reporte se genera en menos de 5 segundos.** No cumple: No hay reporte que medir. (`backend/src/routes/dashboard.js:383-435`)

### HU-44: Ejecutar detección de inactividad de forma manual (To Do)

- **1. Existe un botón para ejecutar la detección manual en el dashboard.** No cumple: No hay botón; en frontend/src no aparece ninguna llamada a /jobs. (`frontend/src/pages/DashboardPage.jsx:341-355; backend/src/routes/jobs.js:45-54`)
- **2. El sistema actualiza el listado de inactivos inmediatamente.** A medias: La API sí recalcula las alertas del gimnasio al instante, pero la pantalla no permite dispararla. (`backend/src/routes/jobs.js:45-54; backend/src/jobs/abandono.js:97-185`)
- **3. Se registra la fecha y hora de cada ejecución manual.** No cumple: Solo devuelve un resumen; no guarda fecha ni hora de la ejecución. (`backend/src/routes/jobs.js:49-53; backend/src/jobs/abandono.js:184`)
- **4. El proceso no interrumpe otras operaciones del sistema.** A medias: Consultas asíncronas y sin bloqueos de tabla, pero solo por API y sin ninguna medición. (`backend/src/jobs/abandono.js:108, 135-174`)
- **5. Solo accesible para el rol Administrador.** A medias: El endpoint exige rol admin, pero no hay pantalla. (`backend/src/routes/jobs.js:46-48`)

### HU-45: Cancelar campaña programada (Done)

- **4. Se registra quién y cuándo realizó la cancelación.** No cumple: Solo cambia estado y activa; no guarda quién ni cuándo canceló. (`backend/src/routes/campanas.js:445-449; backend/migrations/015_qr_dinamico_retos_campanas.sql:109-130`)

### HU-46: Eliminar plantilla de mensaje (Doing)

- **1. El sistema advierte si la plantilla está siendo usada en una campaña programada.** No cumple: No revisa si alguna campaña programada la usa. (`backend/src/routes/campanas.js:166-175; frontend/src/pages/CampanasPage.jsx:278-285`)
- **2. No se pueden eliminar plantillas vinculadas a campañas activas.** No cumple: No existe esa regla: se desactiva aunque esté en una campaña por enviar. (`backend/src/routes/campanas.js:166-175`)
- **3. El sistema solicita confirmación antes de eliminar.** No cumple: Desactivar se aplica al primer clic, sin confirmación. (`frontend/src/pages/CampanasPage.jsx:278-285; frontend/src/pages/CampanasPage.jsx:483`)
- **4. La eliminación es permanente y no puede revertirse.** No cumple: Es un activa = FALSE reversible con «Activar»; no hay borrado. (`backend/src/routes/campanas.js:169; frontend/src/pages/CampanasPage.jsx:484`)
- **5. Se registra la fecha y el usuario que realizó la eliminación.** No cumple: No se guarda fecha ni usuario de la desactivación. (`backend/src/routes/campanas.js:168-172; backend/migrations/015_qr_dinamico_retos_campanas.sql:96-107`)

### HU-47: Asignar etiqueta de comportamiento al miembro (To Do)

- **1. Las etiquetas disponibles son: Frecuente, Irregular, En riesgo, Recuperado.** No cumple: Solo existe la tabla; ninguna ruta crea ni lista el catálogo Frecuente/Irregular/En riesgo/Recuperado (solo hay filas de ejemplo en ConsultasDB/Poblar_Tablas.sql). (`backend/migrations/002_esquema_inicial.sql:260-268; backend/src/lib/segmentos.js:6-7`)
- **2. Se puede asignar más de una etiqueta por miembro.** No cumple: Nadie escribe miembro_etiqueta; el único uso es borrarla con la cuenta. (`backend/migrations/002_esquema_inicial.sql:270-276; backend/src/routes/auth.js:544-545`)
- **3. Las etiquetas se muestran visualmente en el perfil del miembro.** No cumple: La ficha no muestra etiquetas; los estados (Al día, En riesgo...) son calculados del plan y la asistencia, no etiquetas asignadas. (`frontend/src/pages/MiembrosPage.jsx:2072-2110; frontend/src/pages/MiembrosPage.jsx:271-279`)
- **4. La asignación puede hacerse de forma individual o masiva.** No cumple: No hay asignación individual ni masiva. (`backend/src/routes/auth.js:544-545`)
- **5. Se registra la fecha de asignación de cada etiqueta.** No cumple: La columna fecha_asignacion existe, pero nadie inserta filas. (`backend/migrations/002_esquema_inicial.sql:274`)

### HU-48: Consultar listado de miembros por etiqueta de comportamiento (To Do)

- **1. Se puede filtrar por una o varias etiquetas simultáneamente.** No cumple: Los filtros son de estado (uno a la vez) y la API solo busca por texto; nada por etiqueta. (`frontend/src/pages/MiembrosPage.jsx:271-279; backend/src/routes/miembros.js:627-637`)
- **2. El listado muestra nombre, etiquetas asignadas y última visita.** No cumple: La lista no muestra etiquetas ni última visita (la API la manda, pero la pantalla no la usa). (`frontend/src/pages/MiembrosPage.jsx:1918-1927; backend/src/routes/miembros.js:666`)
- **3. Desde el listado se puede acceder al perfil del miembro.** No cumple: El listado por etiqueta no existe; en la lista general sí se abre la ficha con un clic. (`frontend/src/pages/MiembrosPage.jsx:1943-1947`)
- **4. Los resultados pueden exportarse en Excel.** No cumple: Solo hay un CSV general desde el Dashboard, sin etiquetas. (`backend/src/routes/dashboard.js:383-428`)
- **5. El filtro funciona en tiempo real sin necesidad de recargar la página.** No cumple: No hay filtro por etiqueta; los chips de estado sí filtran sin recargar. (`frontend/src/pages/MiembrosPage.jsx:1239-1250`)

### HU-49: Inscribir miembro a un reto de asistencia (Doing)

- **1. Solo se puede inscribir en retos activos y dentro de su período.** A medias: Bloquea cancelados y terminados, pero deja inscribir en retos PROGRAMADO (que aún no empiezan). (`backend/src/routes/retos.js:254-255; frontend/src/pages/RetosPage.jsx:128; backend/src/routes/cliente.js:474-480`)
- **3. Al inscribirse, su contador de visitas para el reto comienza desde cero.** No cumple: Al revés: cuentan los ingresos que ya hizo dentro de las fechas del reto, y puede quedar completado al inscribirlo. (`backend/src/routes/retos.js:274-278; backend/src/lib/retos.js:82-89`)
- **4. El miembro inscrito recibe una notificación de confirmación.** No cumple: Al inscribirlo desde el panel no le llega nada (solo si con eso completa); en la app solo hay un aviso momentáneo cuando él mismo se une. (`backend/src/routes/retos.js:264-280`)

### HU-50: Cancelar reto de asistencia activo (Done)

- **2. Se notifica a todos los inscritos sobre la cancelación.** A medias: Mensaje en la app solo a los que iban EN_CURSO; a los que ya lo habían completado no se les avisa. (`backend/src/lib/retos.js:183-197; backend/src/routes/retos.js:198-200`)
- **4. Se registra el motivo y la fecha de cancelación.** No cumple: No se pide motivo ni se guarda la fecha de cancelación. (`backend/src/routes/retos.js:194-197; frontend/src/pages/RetosPage.jsx:111-116`)

### HU-51: Configurar datos generales del gimnasio (To Do)

- **1. Se pueden configurar nombre, dirección, teléfono y logo del gimnasio.** No cumple: Los únicos UPDATE de gimnasio desde Configuración son los días de aviso y el QR dinámico; direccion y logo_url nunca se escriben. (`backend/src/routes/config.js:21-42, 199, 206; backend/src/routes/auth.js:136; frontend/src/pages/ConfigPage.jsx:107-381`)
- **2. El logo acepta formatos JPG y PNG con tamaño máximo de 2MB.** No cumple: La columna logo_url se lee, pero no hay subida de logo ni validación de JPG/PNG o 2 MB. (`backend/migrations/002_esquema_inicial.sql:19; backend/src/routes/auth.js:232, 280`)
- **3. Los datos se reflejan automáticamente en reportes y mensajes.** A medias: El nombre y el teléfono del registro salen en mensajes y contrato; no hay reportes, y la dirección y el logo no se pueden llenar. (`backend/src/routes/notificaciones.js:115-119, 222; backend/src/lib/mensajes.js:328-334; backend/src/lib/contrato.js:28-29`)
- **4. Solo el rol Administrador puede modificar esta configuración.** No cumple: Configuración es solo de admin, pero ahí no se editan los datos del gimnasio: no existe lo que habría que restringir. (`backend/src/routes/config.js:141-145`)
- **5. Se registra la fecha del último cambio realizado.** No cumple: gimnasio no tiene fecha de actualización y nadie registra cambios de estos datos. (`backend/migrations/002_esquema_inicial.sql:12-24`)

### HU-52: Configurar canal de comunicación para mensajes de retención (Doing)

- **1. El administrador puede seleccionar el canal: WhatsApp, SMS o correo electrónico.** A medias: Se elige WhatsApp o correo en cada campaña; SMS no existe. La columna canal_principal de configuracion_gimnasio no la usa nadie. (`frontend/src/pages/CampanasPage.jsx:353-360; backend/src/routes/campanas.js:86; backend/src/routes/notificaciones.js:343-344`)
- **2. Se puede configurar más de un canal simultáneamente.** No cumple: Cada campaña admite un solo canal y no hay configuración general. (`backend/src/routes/campanas.js:86; frontend/src/pages/CampanasPage.jsx:356-359`)
- **3. El sistema valida las credenciales del canal antes de guardar.** No cumple: canal_comunicacion se crea sola y sin credenciales; las de correo y WhatsApp son variables del servidor, no se configuran ni validan. (`backend/src/routes/notificaciones.js:396-420`)
- **4. Se puede hacer una prueba de envío desde la configuración.** No cumple: No hay botón de prueba de envío. (`frontend/src/pages/ConfigPage.jsx:107-381; frontend/src/pages/CampanasPage.jsx:331-406`)
- **5. Solo el rol Administrador puede modificar esta configuración.** A medias: El canal de la campaña solo lo cambia el admin, pero la configuración del canal no existe. (`backend/src/routes/campanas.js:121, 343, 360; frontend/src/App.jsx:94-101`)

### HU-53: Restablecer contraseña de cuenta de personal (To Do)

- **1. El administrador puede restablecer la contraseña desde el listado de cuentas.** No cumple: El listado solo tiene editar y desactivar/reactivar; no hay endpoint de restablecer. (`frontend/src/pages/StaffPage.jsx:403-440; backend/src/routes/staff.js:1-13`)
- **2. El sistema genera una contraseña temporal que el usuario debe cambiar en el primer inicio.** No cumple: No se genera clave temporal; debe_cambiar_clave solo se escribe en FALSE y nadie la lee. (`backend/src/routes/staff.js:565-566; backend/migrations/002_esquema_inicial.sql:51`)
- **3. Se notifica al usuario por correo o WhatsApp con la nueva contraseña temporal.** No cumple: No hay envío de clave temporal; lo único es el código de 6 dígitos que pide la propia persona. (`backend/src/routes/auth.js:331-361`)
- **4. Se registra la fecha del restablecimiento.** No cumple: No hay restablecimiento por el admin que registrar (y el propio tampoco guarda la fecha del cambio). (`backend/src/routes/auth.js:477-488`)
- **5. Solo el rol Administrador puede realizar esta acción.** No cumple: La acción no existe para ningún rol. (`backend/src/routes/staff.js:401-411`)
