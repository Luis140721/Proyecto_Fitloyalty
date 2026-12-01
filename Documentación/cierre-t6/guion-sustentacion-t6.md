# Guion de la sustentación de T6

Martes 1 de diciembre de 2026. Sigue las 10 diapositivas de [`Presentación T6 FitLoyalty.pdf`](../Presentación%20T6%20FitLoyalty.pdf) y la [Lista de Chequeo T6](https://github.com/ergrato-dev/checklist-proyectos-adso/blob/main/listas-de-chequeo/listas-oferta-abierta/t6/6t-lista-de-chequeo-oa.md). El detalle de cada ítem está en el [Informe de Cierre](../Informe%20de%20Cierre%20T6%20FitLoyalty.pdf).

**Regla para todos:** decir solo cifras que estén en el informe o en este guion. Si el jurado pregunta algo que no sabemos de memoria, se responde «está en el informe, ítem N» y se abre.

## Reparto

| Quién | Diapositivas | Ítems | Tiempo |
|---|---|---|---|
| Luis | 1 a 4 | Presentación, producto, cifras, ítems 1 y 2 | 4 min |
| Santiago | 5 y 6 | Ítems 3, 4, 5 y 6 | 4 min |
| Daniel | 7 | Ítems 7 a 11 | 4 min |
| Daniel → Santiago → Luis | 8 | 12 y 13 (Daniel), 14 (Santiago), 15 (Luis) | 3 min |
| Luis | 9 | Prueba de humo y lo que pasa a T7 | 1 min |
| Santiago (panel) y Daniel (celular); Luis narra | Demo | Ítem 5 | 10 min |
| Luis | 10 | Cierre | 30 s |

Si el jurado da menos tiempo, la demo se recorta a los pasos 1, 3, 5, 7 y 12 del [guion de la demo](../arquitectura-y-api/arquitectura.md#4-guion-de-la-demo-de-principio-a-fin).

## Antes de empezar (10 minutos antes)

- [ ] Despertar la API: abrir https://fitloyalty-api.onrender.com/api/health y esperar `{"status":"ok"}`.
- [ ] Abrir el panel (https://fitloyalty-zeta.vercel.app) con la sesión del gimnasio de demostración, nunca con miembros reales.
- [ ] Celular con la app instalada, con internet, y el miembro de la demo con «Contraseña de la app».
- [ ] Pestañas abiertas: el informe de cierre en PDF, el último CI en verde de `develop` en GitHub Actions y los [issues con la etiqueta `bug`](https://github.com/Luis140721/Proyecto_Fitloyalty/issues?q=label%3Abug).
- [ ] Plan B si falla internet o Render: el video de la demo, o `docker compose up` en el equipo que tenga Docker.

## Diapositiva 1. Portada (Luis)

> Buenos días. Somos Luis, Santiago y Daniel, y presentamos FitLoyalty: un sistema para que los gimnasios de barrio lleven a sus miembros, sus pagos y sus ingresos, y no los pierdan. Vamos a seguir la Lista de Chequeo T6 en orden; todo lo que mostremos está en la carpeta Documentación del repositorio y en el informe de cierre.

## Diapositiva 2. Qué es y cómo está construido (Luis)

> El problema: el dueño de un gimnasio pequeño no sabe a tiempo quién dejó de venir o a quién se le vence el plan. FitLoyalty tiene tres partes: el panel web, para el dueño y la recepción; la app del celular, para el miembro; y la API, que guarda todo y aplica las reglas. La API es Node con Express y PostgreSQL, el panel es React y la app es Flutter. Está en producción: la API en Render, el panel en Vercel y la base en Neon. Cada cambio pasa por 6 revisiones automáticas antes de entrar.

## Diapositiva 3. Cifras (Luis)

> En números: de los 15 ítems de la lista entregamos 14; el 6 es la bonificación de IoT y no aplica, porque el proyecto no tiene componente IoT. Los 40 requisitos están implementados. En la re-ejecución del 23 de noviembre pasaron 2.512 pruebas. El check-in, que es el módulo crítico, tiene más de 97 % de cobertura, y la lista pide 50 %. La semana del 23 al 29 de noviembre la API estuvo disponible el 100 % del horario del gimnasio. Registramos 10 defectos y verificamos 9.

## Diapositiva 4. Gestión, ítems 1 y 2 (Luis)

> **Ítem 1.** La visión de cierre dice con honestidad qué quedó terminado y qué pasa a T7, con prioridad: P1 es lo que afecta datos, seguridad u operación; P2, lo que T7 pide como documento; P3, mejoras. Está en `cierre-t6/vision-cierre-t6-t7.md`.
>
> **Ítem 2.** Hicimos la retrospectiva de los Sprints 8 y 9, cada una con una sección de lo que aprendimos sobre las pruebas y la opinión de los tres. Por ejemplo, aprendimos que una prueba en verde puede no probar nada, y por eso cada prueba nueva la hicimos fallar al menos una vez con un cambio temporal antes de darla por buena.

*Si preguntan qué no se terminó:* las historias a medias (35 de 53 historias se pueden usar, el 66 %), WhatsApp automático desde el servidor y los documentos que pide T7 (manuales, implantación, capacitación).

## Diapositiva 5. Ítem 3: cada módulo con su responsabilidad (Santiago)

> **Ítem 3.** El backend arranca sin errores: lo arranca el CI en cada PR antes de las pruebas de punta a punta, lo arrancamos desde cero con Docker el 26 de noviembre y corre en producción. Está dividido en 17 módulos, uno por funcionalidad: autenticación, personal, miembros, check-in, campañas, retos, la app del miembro, etc. Cada uno tiene una prueba que lo monta solo, sin los demás; por ejemplo, `auth-rutas.test.js` levanta únicamente el de autenticación. Las tareas programadas corren aparte: si fallan al arrancar, la API sigue funcionando.
>
> Frente a los otros tres backends que hicimos en el programa (CDAutoAlert, el Acuario del bootcamp de Express y el AI Knowledge Assistant en Python), FitLoyalty es el único que es el producto del proyecto: lo usan dos clientes, el panel y la app, corre en producción y tiene los requisitos legales y las pruebas del programa.

*Si el jurado entiende el ítem 3 como «un cuarto backend aparte»:* decir con quién confirmamos el 30 de noviembre que el ítem pide la responsabilidad de cada módulo, y mostrar la tabla de la sección 4 de `cierre-t6/deuda-tecnica.md`, que compara los cuatro backends en validación, autenticación, pruebas y despliegue.

## Diapositiva 6. Ítems 4, 5 y 6 (Santiago)

> **Ítem 4.** La API revisa cada dato con zod: si algo está mal responde 400 y dice qué campo falló, en vez de guardar datos dañados. El personal y el miembro entran con JWT, con vencimiento y roles: administrador, recepción o miembro. Y se instala desde cero con los `.env.example`.
>
> Hoy corregimos un punto de este ítem: a la plantilla del backend le faltaban 18 variables que el código sí lee, como las claves del QR y del enlace de baja. Ahora están todas, cada una con su valor por defecto y para qué sirve, y agregamos una prueba que falla si alguien agrega una variable al código y no la pone en la plantilla. Así la instalación desde cero no depende de que alguien se acuerde.
>
> **Ítem 5.** El diagrama de arquitectura está en `arquitectura-y-api/arquitectura.md`, con el guion de la demo, que haremos al final. Además, 44 pruebas automáticas recorren el sistema de punta a punta en cada PR.
>
> **Ítem 6.** No aplica: no tenemos componente IoT.

## Diapositiva 7. Pruebas, ítems 7 a 11 (Daniel)

> **Ítem 7.** El plan de pruebas dice qué se prueba, en qué niveles (unitarias, integración, componentes, de punta a punta y API con Postman) y en qué ambiente: una base de PostgreSQL aparte, en el puerto 5433, que nunca es la de desarrollo ni la de producción.
>
> **Ítem 8.** La matriz tiene 29 casos, 10 positivos y 19 negativos, cada uno con datos, pasos, resultado esperado y resultado obtenido.
>
> **Ítem 9.** El módulo crítico, el check-in, tiene más de 97 % de cobertura. La colección de Postman automatiza los 29 casos y se corre con Newman.
>
> **Ítem 10.** El reporte de ejecución es del 22 de noviembre: falló un caso, el CP-12, lo registramos como defecto y al día siguiente pasaron los 29. Los defectos están en GitHub Issues con etiqueta de severidad y de estado.
>
> **Ítem 11.** Cerramos 7 ciclos completos de detectar, corregir y verificar. Un ejemplo: el D-06, el panel mandaba al login cuando se caía la red aunque la sesión siguiera vigente. Yo lo corregí y Santiago lo verificó: quien verifica no es quien corrige.

*Si preguntan por el defecto abierto:* el #99 (cualquier error de la base salía como «intenta de nuevo») está en corrección, con los PR #142 y #143 en revisión, y pasa a T7.

## Diapositiva 8. Documentación y calidad, ítems 12 a 15

**Daniel:**

> **Ítem 12.** El README tiene su sección de pruebas, con el comando de cada nivel. La API está documentada en `rutas-de-la-api.md` y en una especificación OpenAPI de las 94 rutas, y una prueba falla si el código y la especificación dejan de coincidir.
>
> **Ítem 13.** Los commits separan construir de corregir: `feat` para lo nuevo y `fix` para los defectos, y los arreglos de defectos dicen «cierra #N». Desde octubre, 546 de 551 commits siguen la convención; los otros 5 son «Revert» que crea git.

**Santiago:**

> **Ítem 14.** ESLint revisa el backend y el panel: los dos tienen 0 errores y el CI no deja fusionar un PR con errores. El ítem también pide que no haya regresiones respecto a T5. Como antes no teníamos linter, lo comprobamos con las pruebas: hoy tomamos las 251 pruebas del backend de octubre, sin tocarlas, y las corrimos contra el código de hoy. Pasan 228. Las 23 que fallan son de cambios que hicimos a propósito, cada uno con su commit: por ejemplo, el check-in ahora guarda dentro de una transacción para no repetir ingresos, y el contrato ya no se envía si le faltan datos. Además, la cobertura nunca puede bajar: el umbral de líneas del backend pasó de 41 % a 91 %.

**Luis:**

> **Ítem 15.** Comparamos los cuatro backends del programa y vimos cómo crecimos: de validar con `if` sueltos a esquemas con zod; de no tener pruebas a cuatro niveles en el CI. La deuda técnica está priorizada en alta, media y baja, con impacto, esfuerzo y dónde está cada una.

## Diapositiva 9. Prueba de humo y T7 (Luis)

> El 30 de noviembre hicimos una prueba de humo en producción: lo principal funcionó, y los arreglos del panel salieron con la release 5. Lo que exige cambiar el servidor o la app pasa a T7, priorizado. Lo más importante: el despliegue automático de Render, los pendientes de seguridad y las fechas que el servidor calcula en hora UTC.

## Demo (Santiago en el panel, Daniel en el celular, Luis narra)

Seguir el [guion de la demo](../arquitectura-y-api/arquitectura.md#4-guion-de-la-demo-de-principio-a-fin). Los pasos que más muestran: 1 (login), 3 (crear miembro con autorizaciones), 5 y 6 (app con QR dinámico, también sin internet), 7 (check-in con el QR), 9 (membresía congelada que no deja entrar) y 12 (campaña con la Ley 2300). La campaña solo envía de lunes a viernes de 7:00 a. m. a 7:00 p. m.

## Diapositiva 10. Cierre (Luis)

> En resumen: el sistema está construido, probado y en producción, y lo que falta está escrito y priorizado para T7. Gracias; quedamos atentos a sus preguntas.

## Preguntas probables del jurado

| Pregunta | Responde | Respuesta corta |
|---|---|---|
| ¿Cuál es el 4.° backend y en qué se diferencia de los anteriores? | Santiago | Diapositiva 5: los 17 módulos y la comparación con CDAutoAlert, el Acuario y el AI Knowledge Assistant (`deuda-tecnica.md`, secciones 4 y 5) |
| ¿Se puede instalar desde cero? | Santiago | Sí: Docker o sin Docker con el README, y `backend/.env.example` completo. Lo probamos desde cero el 26 de noviembre, y la prueba de la plantilla corre en cada PR |
| ¿Cómo saben que no hay regresiones si en T5 no había linter? | Santiago | Las pruebas de octubre contra el código de hoy: 228 de 251 pasan y las 23 restantes son cambios a propósito (`evidencias/t6-linter.md`) |
| ¿Cuál es el módulo crítico y cuánta cobertura tiene? | Daniel | El check-in: más de 97 % en el backend y en el panel |
| ¿El ambiente de pruebas está separado? | Daniel | Sí: base de pruebas en el puerto 5433, en memoria, y en el CI un PostgreSQL 16 propio |
| ¿Por qué hay un defecto abierto? | Daniel | El #99 está en corrección (PR #142 y #143 en revisión) y pasa a T7; lo dejamos abierto porque no está verificado |
| Muéstrennos un ciclo detectar → corregir → verificar | Daniel | `pruebas/defectos.md`, ciclo 1 (#80, check-in duplicado) o D-06 (#98) |
| ¿Por qué el despliegue de Render es manual? | Santiago | Render no recibe el aviso de GitHub; está en la deuda (A6) y es P1 para T7. Mientras tanto, cada release con cambios del backend se despliega a mano |
| ¿Qué pasa si la API se duerme? | Santiago | Render gratuito se duerme a los 15 minutos; UptimeRobot la revisa cada 5 minutos y la mantiene despierta. La semana medida tuvo 0 minutos caídos en el horario |
| ¿Qué queda para T7? | Luis | `vision-cierre-t6-t7.md`, sección 4: despliegue confiable, seguridad, fechas en UTC y los documentos de T7 |
| ¿Cómo se repartieron el trabajo? | Cada uno | Luis: panel, releases y requisitos. Daniel: pruebas y defectos. Santiago: despliegue (Render y Vercel), check-in y linter. Dueños de archivos en `gestion-del-proyecto/plan-de-trabajo.md` |

## Cifras de respaldo

Las de la presentación son las del reporte del 23 de noviembre. Si el jurado pide las de hoy, son las del CI de `develop` del 1 de diciembre:

| Nivel | 23 de noviembre (reporte) | 1 de diciembre (CI) |
|---|---|---|
| Unitarias del backend | 1.343 | 1.541 |
| Integración con base real | 272 | 298 |
| Componentes del panel | 895 | 1.005 |
| De punta a punta | 44 | 44 |
| Postman (matriz) | 29 de 29 | — (se corre a mano) |
