# D5: prueba de usabilidad del check-in manual

**Requisito:** RQNF-04

**Responsable:** Daniel (protocolo). Sesiones: Luis (P1), Santiago (P2) y
Daniel (P3).

**Rama del protocolo:** `docs/rqnf-04-usabilidad` (PR #53)

**Fecha de preparación:** 2026-10-26

**Fechas de las sesiones:** 2026-11-26 (P1 y P3) y 2026-11-29 (P2)

**Estado: completada.** Las tres personas registraron el ingreso en 2
interacciones, sin pedir ayuda, y el ingreso quedó como MANUAL. RQNF-04 pasa
a **Implementado** el 2026-11-29.

## Trabajo realizado

- Se revisó el criterio de RQNF-04 y D5 en la matriz de requisitos y en el
  plan de trabajo: tres personas sin formación técnica, check-in manual y
  máximo de dos interacciones.
- Se inspeccionó el flujo de la pantalla en
  `frontend/src/pages/CheckinPage.jsx`. La interfaz tiene una entrada de QR
  con botón «Registrar» y, debajo, una entrada separada «O por documento»
  (en `develop` @ `5119059`, `:394-401`; en octubre estaba en `:341-363`). El formulario envía el documento si no hay un código QR.
- Se preparó el guion neutral, el uso de datos sintéticos, la hoja anónima
  para P1–P3, el conteo de interacciones y tiempo, y la limpieza entre
  sesiones.
- Se definió no registrar nombres, contactos, imágenes, audio o video, y no
  realizar la prueba en producción. Lo que se hizo distinto está en
  «Diferencias con el protocolo».

## Ejecución de sesiones

**Preparación de octubre (no se usó).** El 2026-10-26 se dejó lista una base
local aislada (`fitloyalty_d5_test_20261026`, migraciones 002–014, una cuenta
administradora sintética y el miembro de prueba `79123456`), sin Docker porque
no estaba disponible en el equipo. Las sesiones no se hicieron entonces.

**Sesiones de noviembre.** Se hicieron en producción
(https://fitloyalty-zeta.vercel.app), en el gimnasio de prueba del equipo, con
tres miembros de prueba creados para esto: «Prueba Usabilidad P1», «P2» y
«P3», con los documentos sintéticos 1000000001, 1000000002 y 1000000003 y un
plan vigente. Desde el PR #109, producción registra como MANUAL un documento
escrito en el campo del QR.

| Sesión | Fecha y hora (Colombia) | Observador | Cómo se hizo |
|---|---|---|---|
| P1 | 2026-11-26, 20:01 | Luis | A distancia, por videollamada grabada con permiso. La persona usó su propio computador, en una ventana de incógnito, con la cuenta de administrador de Luis, y compartió solo la ventana del navegador |
| P2 | 2026-11-29, 17:06 (ingreso guardado a las 17:05:56) | Santiago | Con la hoja de sesiones; el reporte no dice si fue presencial o a distancia |
| P3 | 2026-11-26, 22:46 | Daniel | Con una cuenta de recepción creada para la prueba (entra directo a Check-in); el reporte no dice si fue presencial o a distancia |

Las tres personas dieron su permiso, no son de sistemas y no conocían
FitLoyalty.

## Preparación

1. Usar PostgreSQL en Docker local, aislado y nunca en producción, y una
   cuenta de administrador temporal. Deshabilitar scheduler y WhatsApp.
2. Dejar abierta la pantalla Check-in y preparar un miembro de prueba activo
   con un documento sintético. No usar información personal real.
3. Comprobar antes de cada sesión que no exista ya un check-in de prueba que
   pueda confundirse con el resultado, y limpiar el estado entre sesiones.
4. Invitar a tres personas que no hayan recibido formación técnica ni
   capacitación sobre FitLoyalty. Registrar solo códigos P1, P2 y P3; no
   guardar nombres, contactos, empleadores, audio ni video.
5. Explicar que se evalúa la interfaz, no a la persona, y pedir su
   consentimiento verbal antes de empezar. Puede detenerse en cualquier
   momento.

## Guion de cada sesión

1. Abrir la pantalla de Check-in en su estado inicial, sin seleccionar
   controles por la persona participante.
2. Leer exactamente esta tarea, sin explicar los pasos:

   > Una persona va a ingresar al gimnasio. Registra su ingreso usando el
   > documento de prueba **79123456**. Avísame cuando hayas terminado.

   En noviembre se usó el documento de cada miembro de prueba (1000000001,
   1000000002 o 1000000003) en vez de 79123456 (ver «Diferencias con el
   protocolo»).

3. Iniciar el cronómetro al terminar de leer la tarea. No ayudar ni señalar
   elementos. Si la persona pide ayuda, responder: «Haz lo que te parezca más
   natural»; anotar la solicitud.
4. Detener el cronómetro cuando se muestre la confirmación del check-in y
   verificar que el ingreso de prueba aparezca en la actividad reciente.
   Anotar también el método mostrado; la entrada debe quedar registrada como
   manual, no como QR.
5. Contar una interacción por cada acción necesaria para completar una tarea
   (por ejemplo, localizar y completar el campo de documento cuenta como una
   interacción; activar «Registrar» cuenta como otra). Anotar por separado
   clics, cambios de modo, intentos adicionales y solicitudes de ayuda para
   hacer explícito cualquier paso extra.
6. Eliminar el registro temporal antes de iniciar la siguiente sesión.

No pedir que compartan su pantalla ni tomar capturas con la persona o datos
identificables. Si se necesita evidencia visual, capturar únicamente el
estado de la aplicación con datos sintéticos.

## Resultados

| Código | Sin formación técnica (sí/no) | Completó (sí/no) | Interacciones | Tiempo (s) | Ayuda solicitada | Método registrado | Observaciones |
|---|---|---|---:|---:|---|---|---|
| P1 | Sí | Sí | 2 | 45,07 | No | MANUAL | Escribió el documento en el primer campo (el del QR) y activó «Registrar». Anotado aparte: 1 clic para poner el cursor en el campo (la ventana del navegador no era la activa por la videollamada) y 1 corrección dentro del campo (borró un cero sin querer y lo volvió a escribir) |
| P2 | Sí | Sí | 2 | 18 | No | MANUAL | Escribió el documento y activó «Registrar». Sin observaciones |
| P3 | Sí | Sí | 2 | 40 | No | MANUAL | Escribió el documento en «O por documento» y pulsó «Registrar»; le pareció fácil de entender. En la hoja de la sesión se anotó «Pasos: 5»; el detalle que dio el observador muestra 2 acciones de la persona, y lo demás era la respuesta del sistema |

### Cálculo y decisión

- Participantes que completaron: **3 de 3**.
- Interacciones por participante: **2, 2 y 2**. Ninguna pasó del máximo de 2.
- Tiempos: 45,07 s, 18 s y 40 s; **mediana de 40 s**. El de P1 lo tomó el
  observador con un cronómetro e incluye el retraso de la videollamada y el
  arranque y la parada a mano: en la grabación pasan unos 32 s entre el fin de
  la lectura de la tarea y la confirmación.
- Ayuda solicitada: ninguna.
- Método guardado como MANUAL en las tres sesiones: sí. P1 usó el campo del QR
  y P3 el de documento; los dos caminos quedan como MANUAL.
- Con la regla más estricta de la hoja de sesiones, que suma 1 por «borrar y
  volver a escribir», P1 serían 3 interacciones. Este protocolo cuenta
  «localizar y completar el campo» como una sola y anota aparte lo demás, así
  que son 2. Se deja anotado para que se vea la diferencia.

**Veredicto:** se cumple el criterio de RQNF-04. Tres personas sin formación
técnica registraron el ingreso por documento en un máximo de dos
interacciones, sin ayuda y con el método MANUAL. RQNF-04 pasa a
**Implementado** el 2026-11-29.

## Diferencias con el protocolo

1. **En producción, no en Docker local.** Docker no estaba disponible en todos
   los equipos, y producción ya tenía el #109. Se usó el gimnasio de prueba del
   equipo, con miembros y documentos sintéticos.
2. **P1 fue a distancia y grabada**, con el permiso de la persona, compartiendo
   solo la ventana del navegador. Al iniciar sesión con la cuenta de
   administrador, la persona vio unos segundos del Dashboard antes de que se
   abriera Check-in. El número se le dictó y lo anotó en un papel.
3. **Otro documento:** el protocolo decía 79123456, pero el campo «O por
   documento» muestra ese mismo número como ejemplo (`CheckinPage.jsx:400` en `develop` @ `5119059`,
   observación de Daniel). Se usaron 1000000001 a 1000000003.
4. **Los ingresos de prueba no se borraron** entre sesiones. Cada persona usó
   un miembro distinto, así que un ingreso no se podía confundir con otro.
5. **P3 entró con una cuenta de recepción** creada para la prueba, porque el
   correo de Daniel ya tenía cuenta en otro gimnasio (deuda M21 en
   `Documentación/cierre-t6/deuda-tecnica.md`).

## Privacidad

Las personas aparecen solo como P1, P2 y P3. La grabación de P1 y las
capturas con datos de la sesión las guarda Luis fuera del repositorio y no se
publican, porque muestran datos de la persona y de un tercero; se propone
borrarlas cuando salga la nota final. En el repositorio solo quedan los
resultados.

## Incidencias a observar

- El campo de documento y el campo de QR son entradas separadas; anotar si la
  persona encuentra el campo adecuado sin indicaciones. **Resultado:** P1
  escribió el documento en el campo del QR (donde arranca el cursor) y P3 en
  «O por documento»; las dos formas registraron el ingreso.
- Verificar que la actividad reciente registre el método MANUAL cuando se usa
  un documento. Si aparece QR, conservar la observación como defecto funcional
  y avisar al responsable del archivo antes de modificar código ajeno.
  **Resultado:** MANUAL en las tres sesiones.
- Si una persona supera dos interacciones, no alterar ni descartar el
  resultado: registrar el recorrido observado y dejar el criterio como no
  satisfecho. **Resultado:** ninguna superó dos interacciones con la regla de
  este protocolo.
