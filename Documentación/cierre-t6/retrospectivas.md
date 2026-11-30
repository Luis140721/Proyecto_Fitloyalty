# Retrospectivas de dos sprints, con reflexión sobre las pruebas

Documento de cierre de T6 — 2026-11-23, actualizado el 2026-11-29

> **Criterio que cubre (lista T6, ítem 2, D1):** «≥2 sprints con retrospectiva que incluya reflexión explícita sobre el proceso de pruebas.»
>
> **Fuentes:** capturas del tablero de Azure (`Documentación/gestion-del-proyecto/historias-de-usuario/Capturas_Azure/sprint8.png` y `sprint9.png`), historia de `develop` y de la rama de pruebas `chore/test-semana-01`, PR e issues de GitHub, `Documentación/pruebas/matriz-de-rotacion-de-capas.md`, `Documentación/requisitos/estado-de-requisitos.md`, las evidencias de `Documentación/evidencias/` y el PR #118 de Daniel. Las opiniones del equipo las dio cada uno (Luis el 2026-11-24, Santiago el 2026-11-26 y Daniel el 2026-11-29) y se transcriben como las dieron, solo ordenadas en las preguntas.

## Qué sprints se eligieron y por qué

| Sprint de Azure | Fechas (Azure) | Por qué se eligió |
|---|---|---|
| **Sprint 8** | 2026-10-26 a 2026-11-06 (10 días laborables) | Arranca el bootcamp de pruebas (semanas 1 a 4 de Santiago y semana 1 de Luis) y se descubre que el monitor de disponibilidad no medía |
| **Sprint 9** | 2026-11-09 a 2026-11-20 (10 días laborables), más el cierre del fin de semana 2026-11-21 y 22 | Se cierran las semanas 2 a 8 del bootcamp, el CI queda con integración y E2E obligatorios, se completan dos ciclos detectar → corregir → verificar (#80 y #24) y se prueban los requisitos legales |

Son los dos sprints con más trabajo de pruebas del proyecto. El Sprint 10 (2026-11-23 a 2026-12-04) sigue en curso; lo que se cumplió hasta el 2026-11-29 se anota en sus acciones (B1 a B7).

**El tablero de Azure no reflejaba este trabajo hasta el 2026-11-24.** Las capturas muestran las historias planeadas al inicio del proyecto y casi todas en «Hacer»:

- Sprint 8: HU-32 (registro manual), HU-29 (progreso de un reto), HU-30 (editar reto) y HU-31 (notificar al completar un reto). La HU-32 corresponde al #56, que sí se fusionó en este sprint; las HU-29 a 31 llegaron con el #100 y el #104 el 2026-11-21.
- Sprint 9: HU-35 (crear plan), HU-36 (catálogo de planes), HU-33 (historial de asistencia) y HU-34 (asistencia del día). Ninguna se tocó en este sprint. En la verificación del 2026-11-24, HU-33 y HU-35 no existen, y HU-34 y HU-36 están a medias. Los requisitos con los que se relacionan (RQF-04, RQF-05 y RQF-07) están implementados: se miden con su propio texto, que no pide esas funciones.
- El trabajo del bootcamp de pruebas no tiene historias en Azure.

Por eso estas retrospectivas usan las fechas de los sprints de Azure y toman lo entregado de los PR. El 2026-11-24 se verificaron las 53 historias contra el código y, con la aprobación de Luis, se actualizó el tablero: 35 Done, 9 Doing y 9 To Do (`Documentación/cierre-t6/estado-historias.md`).

**Reuniones (Luis, 2026-11-24):** nos reuníamos en clase, dentro de la semana, para dividir tareas; en teoría, dailys de 15 minutos. No hay actas ni fechas registradas. Este documento se armó con la evidencia del repositorio y con las respuestas de Luis, no con actas.

---

## Retrospectiva 1: Sprint 8 de Azure (2026-10-26 a 2026-11-06)

### Objetivo

El objetivo se fue dando con el bootcamp (Luis, 2026-11-24); no quedó uno escrito al empezar. Según el repositorio, el sprint tenía cuatro frentes:

1. Ponerse al día con el bootcamp de pruebas, que iba tres semanas atrasado (`Documentación/pruebas/plan-pruebas-bootcamp.md`, «Situación»): semanas 1 a 4.
2. Aprobar el release 1 (#45, abierto el 2026-10-25).
3. Medir la disponibilidad (RQNF-02) con el monitor de GitHub, activo desde el 2026-10-25 (#42).
4. Tareas de Daniel del plan del 23 de octubre: D4 (navegadores), D5 (usabilidad) y D6 (prueba de humo del release 1).

### Qué se entregó

| PR | Qué | Hacia | Fecha |
|---|---|---|---|
| #38 | Semana 1 (Luis): E2E del registro de gimnasio contra el backend real | `chore/test-semana-01` | 2026-10-27 |
| #49 | Semana 2 (Santiago, API): reglas de login y recuperación de clave | `chore/test-semana-01` | 2026-10-28 |
| #50 | Semana 3 (Santiago, Front): `LoginPage` con user-event | `chore/test-semana-01` | 2026-10-28 |
| #51 | Semana 4 (Santiago, E2E del API): seguridad y contrato de errores, con 3 hallazgos corregidos | `chore/test-semana-01` | 2026-10-28 |
| #55 | La fecha de nacimiento vacía al editar un miembro se guarda como NULL (antes 503), con prueba de regresión | `develop` | 2026-10-27 |
| #56 | El ingreso por documento se guarda como MANUAL y Enter lo registra (RQNF-04, HU-32) | `develop` | 2026-10-27 |
| #70 | Datos reales de RQNF-02: el monitor de GitHub no sirve como evidencia | `develop` | 2026-11-06 |

Abiertos en el sprint y **no fusionados en él**: los PR de la semana 2 a la 6 de Luis (#57, #59 a #62 y #64 a #69, abiertos el 2026-10-28 y fusionados el 2026-11-19), los arreglos #58 y #63, el #48 (configuración de la semana 1, abierto el 2026-10-26 y fusionado en `develop` el 2026-11-21), el release 1 (#45) y los de Daniel: #52 (D4, cerrado sin fusionar), #53 (D5, borrador) y #54 (D6), que siguen abiertos.

### Qué salió bien

- **Las pruebas de contrato del #51 encontraron tres defectos reales** y los corrigieron en el mismo PR: con la base caída, `requireActiveTrial` respondía 500 sin código; el 403 de `authorize` mostraba los nombres internos de los roles («Rol requerido: admin o receptionist»); y fuera de `/api` Express devolvía su página HTML de error. Sin las correcciones fallaban 24 de las 34 pruebas. El PR documenta dos mutantes que sus pruebas detectan (quitar el chequeo de rol y no reconocer el JSON mal formado).
- **El #55 llegó con su prueba de regresión** (`backend/tests/miembros-update.test.js`), que siguió en uso: se ajustó cuando RQNF-17 cambió el camino de la fecha vacía (`Documentación/evidencias/rqnf-17-datos-sensibles-menores.md`).
- **RQNF-02 no se marcó con datos que no lo respaldaban.** El 2026-11-06 se contaron las corridas día por día y se dejó sin efecto el calendario que lo habría puesto en Parcial el 26 de octubre (#70, `Documentación/requisitos/estado-de-requisitos.md:99`).
- **La línea base de cobertura se tomó del CI y no de Windows.** Con el mismo código, Windows (archivos con CRLF) daba 1,09 % de líneas en el frontend y el CI 0,89 % (`Documentación/pruebas/matriz-de-rotacion-de-capas.md`, «Cobertura semanal»; #61).

### Qué salió mal

- **El monitor de disponibilidad corría pero no medía.** GitHub hizo 43 de las 2.244 mediciones programadas del 2026-10-26 al 2026-11-05 (1,9 %), y las 34 fallidas eran tiempos de espera de 30 s porque Render se dormía entre corrida y corrida, no caídas (`Documentación/evidencias/rqnf-02-disponibilidad.md`, «Reporte del período»).
- **Los PR se quedaron sin revisar.** Los once PR del bootcamp que Luis abrió el 2026-10-28 se fusionaron el 2026-11-19, 22 días después; el release 1 estuvo abierto del 2026-10-25 al 2026-11-20 y, mientras tanto, producción siguió con la rama `santiago` de septiembre (`Documentación/requisitos/estado-de-requisitos.md:92`, `:105`). Según Luis (2026-11-24), se consideró que había tiempo.
- **Daniel no entregó sus partes.** D4 se cerró sin fusionar (#52), D5 y D6 siguen abiertos (#53 y #54), y en el bootcamp solo tiene el E2E de la semana 1; de la semana 2 a la 8 figura «No entregó» (`Documentación/pruebas/matriz-de-rotacion-de-capas.md`).
- **El E2E del alta de la semana 1 no probaba el alta.** Simulaba todo el API con `page.route('**/api/**')`, que respondía `{}` a todo, incluido el login, así que un alta rota en el backend seguía en verde (descripción del #91).

### Qué aprendimos sobre las pruebas

1. **Que algo corra en verde no quiere decir que mida.** El monitor de GitHub tenía cron, historial y reporte, pero hizo el 1,9 % de lo programado. Antes de usar una herramienta como evidencia hay que comprobar cuántas mediciones hace de verdad.
2. **Las pruebas del API completo encuentran lo que las unitarias no ven.** Los tres hallazgos del #51 (uno de seguridad) salieron de llamar a la app real con supertest y revisar código, `Content-Type` y cuerpo de cada error.
3. **Una prueba que simula todo no prueba nada del backend.** El E2E del alta pasaba con un backend roto. Un E2E tiene que ir contra el backend y la base reales, o simular solo lo que no se puede provocar.
4. **La cobertura se mide en un solo lugar.** Windows y Linux dan cifras distintas con el mismo código; el umbral se fija con la del CI.
5. **Los mutantes muestran si una prueba sirve.** El #51 los documentó; desde entonces cada PR del bootcamp anota sus mutantes.

### Opiniones del equipo

**Luis** (respondió el 2026-11-24; texto editado con su aprobación, sin cambiar la idea):

- **¿Qué salió bien?** Implementar las pruebas nos ayuda a entregar un producto de calidad y reduce mucho los errores que llegan a producción. Se vio en este sprint: las pruebas que llaman al sistema de verdad encontraron tres errores que nadie había notado y que se corrigieron con su prueba (ver «Qué salió bien»). Que el sistema avise cuando algo falla nos da confianza para seguir cambiándolo.
- **¿Qué salió mal o fue difícil?** A mí me costó tenerlo presente, porque era un trabajo asignado además de lo demás y, al final, es bastante trabajo.
- **¿Qué aprendieron sobre hacer pruebas?** Que nos dan bases sólidas para cuando el sistema esté en producción y, sobre todo, que lo que hacemos queda aterrizado: se comprueba con resultados y no solo en el papel.
- **¿Qué cambiarían?** Idear formas de trabajo que eviten reprocesos. Por ejemplo, revisar los PR apenas se abren y probar contra la base de datos real desde el principio (acciones A2 y A3).
- **¿Se reunieron?** Sí, de forma presencial y virtual: en clase, dentro de la semana, para dividir tareas (en teoría, dailys de 15 minutos). No quedó registro de esas reuniones.

**Santiago** respondió una sola vez para los sprints 8 y 9; su respuesta está en «Opiniones del equipo» del Sprint 9.

**Daniel** también respondió una sola vez para los sprints 8 y 9 (el 2026-11-29); su respuesta está en «Opiniones del equipo» del Sprint 9.

### Acciones para el Sprint 9, y si se cumplieron

| # | Acción | ¿Se cumplió? | Evidencia |
|---|---|---|---|
| A1 | Monitor externo cada 5 minutos para RQNF-02 | Sí, pero tarde: el 2026-11-22 a las 23:30, después de cerrar el Sprint 9 | #119, `rqnf-02-disponibilidad.md`, «Monitor externo (UptimeRobot)» |
| A2 | Revisar y fusionar los PR pendientes y el release 1 antes de abrir trabajo nuevo | Sí: los PR del bootcamp el 2026-11-19 y el release 1 el 2026-11-20 | #45 y los PR del bootcamp |
| A3 | E2E contra el backend real con una base de pruebas aparte de la de desarrollo | Sí | #68 (BD de pruebas en `127.0.0.1:5433`), #79, #84, #91 |
| A4 | Que el CI corra integración y E2E, y que un test saltado lo haga fallar | Sí | #78 |
| A5 | Cubrir las partes de Daniel para que el grupo cumpla la rotación | Sí, las cubrió Luis; Daniel no recibe crédito por ellas | #91, #93, #96 |

Según Luis (2026-11-24), estas acciones **salieron sobre la marcha**: no se acordaron en una reunión de cierre, sino que cada problema se fue resolviendo cuando apareció. Aquí se reconstruyen desde lo que pasó.

---

## Retrospectiva 2: Sprint 9 de Azure (2026-11-09 a 2026-11-20) y su cierre del 21 y 22 de noviembre

### Objetivo

El objetivo se fue dando con el bootcamp (Luis, 2026-11-24); no quedó uno escrito al empezar. Según el repositorio:

1. Cerrar RQF-09 (issue #24) y RQNF-06 para pasar del 90 % (#74: 90,5 %).
2. Cerrar las semanas 2 a 8 del bootcamp con umbral de cobertura de 80 % o más, CI con integración y E2E, y los defectos de tiempos de la semana 7.
3. Hacer el release 1.
4. Implementar los tres requisitos legales que Luis agregó el 2026-11-17 (RQNF-16, 17 y 18).

### Qué se entregó

**Dentro del sprint (2026-11-09 a 2026-11-20):**

| PR | Qué |
|---|---|
| #73 | RQF-09: el registro de envíos funciona con el esquema real (cierra #24) |
| #71, #72 | RQNF-06: prueba en Chrome, Edge y Firefox, y el defecto del foco del modal que encontró |
| #74 | Avance al 90,5 % |
| #45 | Release 1 a `main` |
| #47, #58, #63 | Arreglos: nombre del gimnasio en el registro, escape de HTML en los correos, fecha «Vence» en hora de Colombia |
| #57, #59 a #62, #64 a #69, #76 a #79, #81, #86, #90 a #94, #97 | Semanas 2 a 8 del bootcamp en `chore/test-semana-01`, incluido el CI con umbral y pnpm (#61) y el CI completo (#78) |
| #102 | RQNF-17 y RQNF-18 (datos sensibles, menores y contrato) |
| Issues #80, #87, #88, #89, #95, #98, #99 | Defectos registrados el 2026-11-19 y el 2026-11-20, con severidad |

**En el cierre del fin de semana (2026-11-21 y 22):**

| PR | Qué |
|---|---|
| #82, #84, #85, #105, #106, #110 | Últimos PR del bootcamp y umbral de cierre de las semanas 5 a 8 |
| #48 | El bootcamp completo entra a `develop` (2026-11-21) |
| #100, #104 | RQF-10 (campañas) y RQF-12 (retos) |
| #109 | El documento escrito en el campo del QR registra el ingreso |
| #112 | Release 2 a `main` (2026-11-22) |
| #113 | PR de prueba: un test roto por capa queda bloqueado por los checks obligatorios (cerrado sin fusionar) |
| #108, #116 | RQNF-16 y las autorizaciones que se arrastraban: se probaron y revisaron el 21 y el 22, y se fusionaron el 2026-11-23 (primer día del Sprint 10) |

### Qué salió bien

- **Un ciclo completo detectar → corregir → verificar en RQF-09.** Santiago detectó el defecto contra una copia del esquema real (#24, 2026-10-19), el #73 lo corrigió (18 de 18 en el esquema de ConsultasDB y en el de las migraciones) y Daniel lo volvió a verificar el 2026-11-22: 5 de 7 pruebas fallan antes del arreglo y 7 de 7 pasan después (`Documentación/pruebas/defectos.md`, PR #118).
- **La prueba de navegadores encontró un defecto que estaba en `main` desde agosto:** en «Editar miembro» solo se podía escribir un carácter seguido porque el foco saltaba al botón de cerrar (#71; `Documentación/requisitos/estado-de-requisitos.md:89`).
- **La semana 7 (E2E, defectos de tiempos) encontró y corrigió defectos reales:**
  - #79: tres defectos de tiempos en `CheckinPage.jsx`, entre ellos el doble Enter que guardaba dos ingresos y «Registrar» que esperaba el historial (commit `383ee85`), y la carrera del backend del #80, corregida con una transacción y un bloqueo por miembro, con una prueba de integración determinista (un trigger retrasa el INSERT 1 s).
  - #91: cinco defectos en el alta de miembro (por ejemplo, un clic en «Siguiente →» del paso 4 creaba el miembro) y el #87, registrado con un `test.fail()` que falla siempre.
  - #84: en el login no apareció ningún defecto de tiempos; los cuatro tests quedan como red de seguridad.
- **El CI quedó como red obligatoria.** Desde el 2026-11-22, `main` y `develop` exigen seis checks; el #113 rompió a propósito un test por capa y GitHub bloqueó la fusión. El job `integracion` falla si queda un solo test saltado (#78).
- **La cobertura subió de forma sostenida:** backend de 18,08 % de líneas (línea base del 2026-10-20) a 91,66 %, y frontend de 1,11 % a 85,73 % (`Documentación/pruebas/matriz-de-rotacion-de-capas.md`, fila S8).
- **Las pruebas del bootcamp protegieron la integración de la Ley 2300.** Al fusionar `develop` en la rama de RQNF-16, 41 pruebas del bootcamp fallaron (25 en el backend y 16 en el panel). Se adaptaron sin quitar casos y destaparon 6 errores, entre ellos que el envío a mano de una campaña armaba el texto sin la fecha de vencimiento (`Documentación/evidencias/rqnf-16-ley-2300.md`, «Errores que destaparon esas pruebas»).

### Qué salió mal

- **El cierre fue en bloque.** Las semanas 2 a 4 del bootcamp se cerraron juntas con el #77 (2026-11-19) y las 5 a 8 con el #106 (2026-11-21). Solo el 2026-11-20 se fusionaron 15 PR y el release 1. Luis (2026-11-24): a veces se sintió que el equipo iba sobre el tiempo.
- **Se registraron defectos que no se corrigieron en el sprint:** #87 (severidad alta), #89, #98, #99, #111 y #88 quedaron abiertos al cierre. En el Sprint 10 se corrigieron y verificaron todos menos el #99, que sigue en corrección (`Documentación/pruebas/defectos.md`, `Documentación/cierre-t6/deuda-tecnica.md`).
- **Hubo pruebas que no detectaban fallos:**
  - el test de componentes de la guarda de la cámara «no probaba nada» y se reescribió en el #79;
  - en el #84, quitar la normalización del correo en `LoginPage.jsx` no hizo fallar ningún test (el mutante M2 sobrevivió), porque el backend también normaliza;
  - en RQNF-16, cinco mutaciones de SQL sobrevivieron a las pruebas sin base; solo las mató la base real;
  - las ramas nuevas de `routes/campanas.js` solo las cubrían las suites contra base real, que el job `backend` salta: la cobertura de ramas quedó en 84,13 % contra un umbral de 84 y hubo que escribir pruebas sin base (`rqnf-16-pruebas-bootcamp.md`);
  - dos suites contra base real (`retos-campanas-real` y `bandeja-mensajes-real`) siguen con `TEST_DATABASE_URL` y el CI las salta.
- **Una prueba falló por su propia fecha, no por el código:** la del plan de Eva en `ley2300-real` calculaba las fechas de Colombia en JavaScript y falló con la base adelantada a `Pacific/Kiritimati`; se cambió a `CURRENT_DATE` (`rqnf-16-ley-2300.md`, «Cómo se probó»).
- **Render no desplegó el release 2:** después de fusionarlo, la API seguía con el código anterior (#115).
- **Daniel siguió sin entregar** sus partes del bootcamp; Luis las cubrió (#91, #93, #96).

### Qué aprendimos sobre las pruebas

1. **Una prueba que falla al integrar es información, no estorbo.** Las 41 pruebas del bootcamp que fallaron con RQNF-16 obligaron a decidir caso por caso qué cambiaba por la ley y qué era un error; de ahí salieron seis arreglos.
2. **El SQL se prueba contra la base.** Las mutaciones de SQL sobreviven con la base simulada; por eso la integración corre contra PostgreSQL 16 en el CI y falla si algo se salta.
3. **Las carreras se reproducen, no se repiten.** El #80 fallaba 1 de cada 25 veces; un `test.fail()` así habría vuelto inestable la suite. La prueba útil fue la determinista, con un trigger o con `pg_blocking_pids` (#79, #87).
4. **Una prueba en verde puede no probar nada.** La guarda de la cámara y el mutante M2 lo mostraron; cada prueba nueva se hizo fallar al menos una vez con un cambio temporal (en RQNF-16, 40 cambios en el backend y 115 en el panel).
5. **La revisión independiente encuentra lo que el autor no busca.** La quinta y la sexta revisión del #108 corrieron 17 y 30 cambios temporales propios y encontraron, entre otros, que «Guardar plan» podía guardar el plan en el miembro equivocado, un defecto anterior al PR (`rqnf-16-ley-2300.md`, arreglos 7 a 14).
6. **Los relojes se fijan en las pruebas.** El reloj de la ley va inyectado (`lib/contacto-legal.js`) y las suites pasan con el reloj del sistema en distintos días y zonas horarias.

### Opiniones del equipo

**Luis** (respondió el 2026-11-24; texto editado con su aprobación, sin cambiar la idea):

- **¿Qué salió bien?** Cuando el sistema ya no deja fusionar con una prueba en rojo, al principio se siente la frustración: a veces no se entiende qué está mal y toca tomarse el tiempo de revisar. Cuesta, pero después de cada avance se siente gratificante entender que vamos avanzando. Queda mucho por aprender, pero vamos por buen camino.
- **¿Qué salió mal o fue difícil?** Estamos corriendo: a veces se siente que vamos sobre el tiempo. Aun así, el trabajo en equipo permite avances grandes.
- **¿Qué aprendieron sobre hacer pruebas?** Las pruebas nos permiten entender de verdad qué orientación tiene el trabajo y cuál es su alcance real.
- **¿Qué cambiarían?** Estar más atentos a los pequeños detalles.
- **¿Se reunieron?** Sí, de forma presencial: en clase, dentro de la semana, para dividir tareas. No quedó registro de esas reuniones.

**Santiago** (respondió el 2026-11-26, una sola vez para los sprints 8 y 9; es su texto, solo ordenado en las preguntas):

- **¿Qué salió bien?** Entregué retos, campañas y el QR dinámico (#100) con pruebas; en la última semana corregí 3 defectos, dejé ESLint en el CI y documenté la arquitectura y la API; y probé cada migración en una copia de Neon antes de producción, sin fallas.
- **¿Qué salió mal o fue difícil?** Producción iba muy atrás de develop y Render no se desplegaba solo, así que tocó hacerlo a mano; además se juntaron muchos PR al final y la revisión pidió varias pasadas.
- **¿Qué aprendieron sobre hacer pruebas?** Que una prueba sirve si falla cuando el código se rompe (lo comprobé con el rojo provocado, #85), y que probar contra la base real encuentra errores que los datos simulados esconden (textos más largos que la columna).
- **¿Qué cambiarían?** PR más pequeños y más temprano, y desplegar en cada release sin acumular.
- No respondió si se reunieron.

Nota de fechas: los tres defectos de «la última semana» (#127, #128 y #129, que cierran #88, #111 y #89), ESLint en el CI (#130) y la arquitectura y la API (#126) se fusionaron el 2026-11-25, ya dentro del Sprint 10. Los «textos más largos que la columna» son el #89.

**Daniel** (respondió el 2026-11-29, una sola vez para los sprints 8 y 9; es su texto, solo ordenado en las preguntas):

- **¿Qué salió bien?** Armamos toda la parte de pruebas: plan, matriz de 29 casos, colección de Postman con Newman y registro de defectos en GitHub con severidad y estado. Cada arreglo se verificó con evidencia de antes y después, y de 10 defectos quedaron 9 verificados y cerrados.
- **¿Qué salió mal o fue difícil?** Dejé la sesión de usabilidad para el último día y se me pasó la hora. No anoté cada paso mientras la persona los hacía, solo los conté, y eso me hizo dudar del total. Además, no probamos antes el flujo de invitación con un correo que ya tenía cuenta en otro gimnasio, y ese error apareció justo cuando lo necesitaba. También me pasó que la configuración de git del repo tenía otro autor y varios commits no salieron a mi nombre.
- **¿Qué aprendieron sobre hacer pruebas?** Me sirvió que otra persona verificara lo que yo corregía, como Santiago con el #98. El CI también ayudó mucho: nada entraba a develop sin pasar las pruebas.
- **¿Qué cambiarían?** Hacer las pruebas con usuarios con días de margen, escribir cada paso en el momento, probar los flujos de cuenta con casos reales antes de las sesiones y revisar el autor de git al empezar.
- No respondió si se reunieron.

Nota de fechas: el plan, la matriz, la colección de Postman y el registro de defectos son del cierre del Sprint 9 (2026-11-22, #118). Lo demás que menciona ya es del Sprint 10: la sesión de usabilidad P3 (2026-11-26), la invitación con un correo de otro gimnasio (deuda M21, 2026-11-26), la verificación del #98 por Santiago y el cambio del autor de git (2026-11-29), y el total de 9 de 10 defectos verificados (2026-11-29).

### Acciones para el Sprint 10 (2026-11-23 a 2026-12-04)

| # | Acción | Responsable | Cómo se sabe que se cumplió |
|---|---|---|---|
| B1 | Corregir #87 (alta concurrente con el mismo documento) con transacción y bloqueo o con un índice único | Luis (dueño de `miembros.js`, `Documentación/gestion-del-proyecto/plan-de-trabajo.md`) | El `test.fail()` del #91 pasa a «expected to fail, but passed» y se le quita la marca |
| B2 | Pasar `retos-campanas-real` y `bandeja-mensajes-real` a la BD de pruebas y a `test:integracion` | Santiago (dueño de las pruebas del backend, `Documentación/gestion-del-proyecto/plan-de-trabajo.md`) | El job `integracion` las corre y no salta ninguna |
| B3 | Volver a correr la colección Postman en `develop` (el #83 ya se fusionó) y cerrar #117 y #95 | Daniel | CP-12 responde 400 en `develop` |
| B4 | Release 4 con RQNF-16, probando antes la 017 y la 018 en una copia de producción, y comprobar que Render sirve el código nuevo | Santiago (Render y Vercel) | Una ruta nueva responde 401 y no 404, como se hizo en el #115 |
| B5 | Corregir #99 con un ayudante que responda 503 solo cuando la base no responde (el issue trae la propuesta) | Por definir en equipo (sin dueño en `Documentación/gestion-del-proyecto/plan-de-trabajo.md`) | Pruebas de los dos lados, como las del #96 |
| B6 | Seguir documentando los mutantes y los cambios temporales en cada PR | Todos | Sección «Mutantes» en la descripción |
| B7 | Acordar con Daniel qué entrega antes del cierre | Luis | Se acordó por el grupo de WhatsApp y Daniel lo entregó el 2026-11-29: la sesión P3 con su detalle, la verificación y el cierre de #88, #89 y #111 (#140), el arreglo del #98 (#141, verificado por Santiago), D-06 en el registro (#144) y su opinión para esta retrospectiva |
