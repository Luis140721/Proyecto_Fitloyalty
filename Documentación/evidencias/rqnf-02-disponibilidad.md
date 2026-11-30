# Evidencia RQNF-02: disponibilidad del backend

**Responsable:** Daniel

**Rama:** `docs/rqnf-02-disponibilidad`

**Servicio:** FitLoyalty API en Render

**URL monitoreada:** https://fitloyalty-api.onrender.com/api/healthz

**Frecuencia:** cada 5 minutos dentro del horario operativo (de 5:02 a 21:57,
hora de Colombia), más una corrida de calentamiento a las 4:50 que no cuenta

**Estado al 2026-11-06:** este monitor no sirve como evidencia, porque GitHub
casi no lo corre. Ver «Reporte del período».

**Desde el 2026-11-22 a las 23:30 (Colombia) mide un monitor externo,
UptimeRobot, cada 5 minutos.** Ver «Monitor externo (UptimeRobot)». La
evidencia de RQNF-02 sale de ese monitor.

**Estado al 2026-11-23 a las 22:00: Parcial.** El primer día operativo
completo, el lunes 23, UptimeRobot no registró caídas de 5:00 a 22:00 (100 %). Ver «Reporte
con UptimeRobot». El 2026-11-24 se revisó en la cuenta de UptimeRobot: confirma
el registro sin caídas ni pausas, pero UptimeRobot no muestra cada
comprobación, ni en la página pública ni en la cuenta (ver «Revisión en la
cuenta de UptimeRobot»).

**Estado al 2026-11-29 a las 22:00: Implementado.** La semana completa, del
lunes 23 al domingo 29, cerró sin ninguna caída en el horario operativo: 0
minutos caídos de 7.140 (100 %; el máximo permitido era 71 minutos y 24
segundos). Ver «Reporte de la semana del 23 al 29 de noviembre».

## Requisito

Texto de RQNF-02 en la matriz y en el documento de requisitos:

> El sistema debe garantizar una disponibilidad mínima del 99% durante el
> horario operativo del gimnasio (lunes a domingo, 5:00 a.m. – 10:00 p.m.).

La meta es, por tanto, **99 % o más** y solo se mide **de lunes a domingo, de
5:00 a 22:00 de Colombia** (UTC-5, sin horario de verano).

## Criterio de disponibilidad

**Desde el 2026-11-24, la semana se mide por minutos caídos** según el registro
de eventos de UptimeRobot (decisión de Luis; ver «Criterio para la semana con
UptimeRobot»). La fórmula de mediciones de esta sección era la del workflow de
GitHub y se conserva como historia; la definición de comprobación exitosa
sigue valiendo.

Una comprobación cuenta como exitosa si el monitor recibe HTTP `200` y
el cuerpo contiene `"status":"ok"`. Los errores HTTP, tiempos de espera y
respuestas sin ese estado cuentan como fallos.

El porcentaje del período se calcula **solo con las mediciones programadas que
caen dentro del horario operativo**. En el workflow de GitHub son las corridas
tituladas «Medición de disponibilidad»:

```text
mediciones exitosas / mediciones totales * 100
```

- **No cuentan** las corridas manuales («Comprobación manual (no cuenta)») ni
  el calentamiento de las 4:50 («Calentamiento (no cuenta)»).
- **Corridas descartadas:** GitHub puede retrasar o descartar corridas
  programadas cuando tiene mucha carga. Una corrida que no ocurrió achica la
  muestra, pero no cuenta como fallo ni como éxito. El número nominal es de
  204 mediciones por día (12 por hora durante 17 horas), unas 1.428 por semana;
  el reporte debe dar el número real de corridas.

El endpoint `/api/healthz` verifica que la API responda; no comprueba la
conexión a PostgreSQL. Por ello, este porcentaje representa disponibilidad de
la API, no disponibilidad de todos sus servicios dependientes.

## Monitor programado

El workflow [availability-monitor.yml](../../.github/workflows/availability-monitor.yml)
tiene dos horarios, en UTC:

| Cron (UTC) | Hora de Colombia | Corrida | ¿Cuenta? |
|---|---|---|---|
| `2-59/5 10-23,0-2 * * *` | 5:02, 5:07, …, 21:57, todos los días | «Medición de disponibilidad» (job «Comprobar API») | Sí |
| `50 9 * * *` | 4:50, todos los días | «Calentamiento (no cuenta)» | No |

- **Medición:** `GET` al endpoint con un tiempo máximo de 30 s. Pasa solo con
  HTTP `200` y `"status":"ok"`; los timeouts, errores HTTP y respuestas sin ese
  estado hacen fallar la corrida y quedan en el historial de GitHub Actions.
  El cron evita el minuto 0, que es cuando GitHub retrasa o descarta más
  corridas programadas.
- **Calentamiento:** está pensado para despertar el servicio gratuito de Render
  antes de la primera medición, porque el arranque en frío tarda alrededor de un minuto,
  más que el tiempo máximo de la medición. Reintenta hasta 6 veces (60 s por
  intento y 20 s de espera) y siempre termina en verde: si la API no responde,
  deja un aviso en el log. En la práctica GitHub lo corre horas tarde; ver
  «Reporte del período».
- **Manual:** se conserva la ejecución manual (`workflow_dispatch`) para
  probar el monitor; su corrida se titula «Comprobación manual (no cuenta)».
- No requiere secretos ni permisos (`permissions: {}`) y no usa acciones de
  terceros.

**Cómo contar.** La pestaña Actions sirve para mirar las corridas «Medición de
disponibilidad», pero el conteo se hace con la CLI de GitHub y **día por día**:

- **No sirve una sola consulta con `--event schedule` y un `--limit` grande.**
  Cuando la consulta lleva un filtro (`--event`, `--created`, `--branch`…), la
  API de GitHub devuelve como máximo 1.000 corridas por búsqueda y corta el
  resto sin avisar: una semana tiene unas 1.435 corridas programadas y 30 días,
  unas 6.150.
- **Se consulta cada fecha UTC por separado** con `--created AAAA-MM-DD`: cada
  fecha debería traer 205 corridas programadas (204 mediciones y el
  calentamiento), más las manuales, muy por debajo del tope. En la práctica trae
  muchas menos; ver «Reporte del período». Si una consulta devolviera 1.000
  corridas, estaría cortada.
- **Un día operativo de Colombia ocupa dos fechas UTC.** Las mediciones de 5:02
  a 18:57 caen en la misma fecha UTC (10:02 a 23:57) y las de 19:02 a 21:57, en
  la fecha UTC siguiente (0:02 a 2:57). Por eso cada medición se cuenta en su
  fecha de Colombia (`createdAt` menos 5 horas), y una semana de lunes a domingo
  se consulta desde el lunes hasta el lunes siguiente (8 fechas UTC). Para un
  solo día, como el lunes 26 de octubre, bastan las fechas UTC 2026-10-26 y
  2026-10-27.

Con Git Bash, para la semana del lunes 26 de octubre al domingo 1 de noviembre:

```bash
for d in 2026-10-26 2026-10-27 2026-10-28 2026-10-29 2026-10-30 2026-10-31 2026-11-01 2026-11-02; do
  gh run list -R Luis140721/Proyecto_Fitloyalty --workflow availability-monitor.yml \
    --created "$d" --limit 1000 \
    --json databaseId,event,displayTitle,conclusion,attempt,createdAt \
    --jq '.[] | select(.event == "schedule" and .displayTitle == "Medición de disponibilidad")
      | "\((.createdAt | fromdate) - 18000 | strftime("%Y-%m-%d")) \(.conclusion) intento-\(.attempt) \(.databaseId)"'
done > mediciones.txt
cut -d' ' -f1-3 mediciones.txt | sort | uniq -c
```

El archivo `mediciones.txt` tiene una línea por medición (fecha de Colombia,
conclusión, intento e id de la corrida) y el último comando cuenta, por fecha
de Colombia, cuántas terminaron con cada conclusión. Reglas:

1. **Solo cuentan las mediciones programadas:** `event` igual a `schedule` y
   `displayTitle` igual a «Medición de disponibilidad» (es el filtro del
   `--jq`). Quedan fuera el calentamiento y las comprobaciones manuales.
2. **Cuenta la fecha de Colombia, no la UTC.** Las líneas con fechas fuera del
   período no se cuentan: en el ejemplo, el domingo 25 (lo trae la consulta del
   26) y el lunes 2 de noviembre (lo trae la del 2).
3. **Contar solo el primer intento.** Volver a ejecutar una medición que
   falló («Re-run jobs») conserva su evento y su título, y `gh run list`
   devuelve la conclusión del último intento, así que un fallo podría pasar
   por éxito. Las líneas con `intento-1` se cuentan tal cual; para las que
   digan `intento-2` o más se toma la conclusión del intento 1 con el id de la
   corrida
   (`gh api repos/Luis140721/Proyecto_Fitloyalty/actions/runs/<databaseId>/attempts/1 --jq .conclusion`).
   Lo mejor es no volver a ejecutar las mediciones.
4. **Toda conclusión distinta de `success` cuenta como fallo** (`failure`,
   `cancelled`, `timed_out` y las demás). Una línea sin conclusión es una
   corrida que sigue en curso: hay que esperar a que termine.
5. **La semana se arma sumando los días.** Primero se cuentan las mediciones
   totales y las exitosas de cada día de Colombia, de lunes a domingo; después
   se suman los siete días y el porcentaje sale de esas sumas (exitosas de la
   semana / totales de la semana × 100), no del promedio de los porcentajes
   diarios.

**Estado:** integrado en `develop` el 2026-10-25 (PR #42), que es la rama
predeterminada del repositorio, así que el sondeo programado empezó ese día.
GitHub casi no lo corre; ver «Reporte del período».

**Consumo de horas de Render.** El plan gratuito da 750 horas de instancia al
mes por workspace y suspende el servicio tras 15 minutos sin tráfico. Si GitHub
corriera todas las mediciones, el servicio quedaría despierto desde el
calentamiento de las 4:50 hasta unos 15 minutos después de la última medición
de las 21:57, es decir, hasta unas 22:12: algo más de 17 horas al día, unas 530
horas al mes (entre 520 y 540, según el mes). En la práctica no ocurre; ver
«Reporte del período». Un sondeo 24/7 lo dejaría despierto unas 744 horas, casi
todo el cupo; si hubiera otro servicio gratuito en el mismo workspace, se
agotaría.

## Comprobación manual inicial

| Fecha y hora (Colombia, UTC-5) | Resultado | Respuesta |
|---|---|---|
| 2026-10-22, aproximadamente 20:57 | Exitosa, HTTP `200` | `{"status":"ok","uptime":47.553987914}` |

Esta fue una solicitud manual puntual. **No es un sondeo periódico ni permite
calcular un porcentaje de disponibilidad.**

### Sondeo manual posterior

El 2026-10-22, una solicitud de comprobación recibió HTTP `503`. Una solicitud
posterior al mismo endpoint respondió HTTP `200`:
`{"status":"ok","uptime":455.581668157}`. La hora exacta de cada solicitud no
quedó registrada.

Estas solicitudes fueron puntuales, no son comprobaciones programadas. El
`503` se conserva como una respuesta observada, pero sin datos horarios del
proveedor no se puede determinar la duración del incidente ni calcular la
disponibilidad del período.

## Diagnóstico y comprobación posterior

El 2026-10-22 a las 23:20 (hora Colombia), las dos comprobaciones siguientes
respondieron correctamente:

| Endpoint | Resultado | Respuesta |
|---|---|---|
| `/api/healthz` | HTTP `200` | `{"status":"ok","uptime":54.910691458}` |
| `/api/health` | HTTP `200` | PostgreSQL conectado |

El estado público de Render indicó “All Systems Operational” y no mostró
incidentes sin resolver durante esta revisión.

**Causa probable del `503`:** el comportamiento es compatible con una
reactivación en frío de un web service gratuito de Render. La documentación
actual de Render indica que los servicios web gratuitos se suspenden tras 15
minutos sin tráfico y pueden tardar alrededor de un minuto en volver a estar
disponibles. El proceso respondió con uptime de aproximadamente 55 segundos
en la verificación posterior, lo que confirma que acababa de iniciar; por sí
solo, este dato no demuestra la causa. No se tuvo acceso al panel de Render
para verificar el plan de cómputo o los eventos del servicio.

La API y PostgreSQL estaban sanos al momento de la comprobación posterior.
No se identificó un defecto que corregir en el handler de salud.

### Mitigación

El diseño buscaba que el sondeo periódico generara tráfico regular durante el
horario operativo y que el calentamiento de las 4:50 despertara el servicio
antes de la primera medición. En la práctica no ocurre: GitHub hace muy pocas
corridas y Render se duerme entre ellas (ver «Reporte del período»). Un monitor
externo cada 5 minutos sí generaría ese tráfico. El
workflow registra los `503`, otros errores HTTP y timeouts como ejecuciones
fallidas, pero no garantiza disponibilidad durante despliegues, reinicios o
incidentes. GitHub Actions no ofrece por sí mismo notificaciones externas
configuradas por este workflow.

## Reporte del período

Conteo del 2026-11-06 con la receta de «Cómo contar», en días completos de
Colombia. Se esperaban 204 mediciones por día.

| Día (Colombia) | Mediciones | Exitosas | Fallidas |
|---|---:|---:|---:|
| 2026-10-26 | 4 | 2 | 2 |
| 2026-10-27 | 4 | 0 | 4 |
| 2026-10-28 | 4 | 2 | 2 |
| 2026-10-29 | 4 | 0 | 4 |
| 2026-10-30 | 4 | 1 | 3 |
| 2026-10-31 | 5 | 2 | 3 |
| 2026-11-01 | 4 | 2 | 2 |
| 2026-11-02 | 3 | 0 | 3 |
| 2026-11-03 | 4 | 0 | 4 |
| 2026-11-04 | 4 | 0 | 4 |
| 2026-11-05 | 3 | 0 | 3 |
| **Total (se esperaban 2.244)** | **43** | **9** | **34** |

La tabla sigue la receta de «Cómo contar», que no filtra por hora. Doce de las
43 mediciones cayeron fuera del horario operativo porque GitHub las corrió tarde;
dentro del horario quedan 31 (6 exitosas), el 1,4 % de las esperadas.

**No se calcula la disponibilidad con estos datos.** GitHub hizo el 1,9 % de las
mediciones programadas y ningún día tuvo el horario operativo completo, así que
la muestra no cubre el período. Tampoco mide caídas reales:

- **GitHub no garantiza los cron.** El calentamiento de las 4:50 (9:50 UTC)
  corrió a las 13:57 UTC el 25 de octubre, a las 16:19 UTC el 26 y a las
  16:57 UTC el 6 de noviembre.
- **Render se duerme entre corridas.** Las 34 fallidas terminaron con
  `curl: (28)` a los 30 s; por ejemplo, las corridas 40361819058, 40402545776 y
  40605432263.
- **La API responde cuando se le da tiempo.** El 27 de octubre a las 22:27 de
  Colombia, una consulta manual hecha desde el equipo de Luis tardó 31,7 s en
  despertar el servicio y la siguiente, 0,8 s.

Por eso el calendario anterior (Parcial el 26 de octubre e Implementado el 1 de
noviembre) queda sin efecto y RQNF-02 sigue Pendiente (al 2026-11-06).

## Monitor externo (UptimeRobot)

| Dato | Valor |
|---|---|
| Proveedor | UptimeRobot, plan gratuito, en la cuenta de Luis |
| Monitor | «FitLoyalty API (Render) - healthz», tipo HTTP(S) |
| URL | https://fitloyalty-api.onrender.com/api/healthz |
| Intervalo | 5 minutos, las 24 horas |
| Activo desde | **2026-11-22 a las 23:30 de Colombia** (2026-11-23 04:30 UTC) |
| Página pública de estado | https://stats.uptimerobot.com/zqKSy3C8RT («FitLoyalty - Estado del servicio») |
| Alertas | Correo a la cuenta de Luis |

**Qué cuenta como arriba.** UptimeRobot da por arriba una respuesta HTTP 2xx o
3xx dentro de su tiempo de espera. `/api/healthz` solo responde `200` con
`{"status":"ok", …}` (`backend/src/index.js`, `app.get('/api/healthz', …)`), así
que «arriba» coincide con el criterio de esta evidencia: HTTP `200` con
`"status":"ok"`. UptimeRobot consulta con `HEAD`; Express responde un `HEAD`
por la misma ruta `GET`, con el mismo código y sin el cuerpo.

**Primera comprobación.** Falló: Render tenía el servicio hibernando y
respondió `503` con `x-render-routing: hibernate-wake-error` mientras
despertaba (incidente del 2026-11-22, de 23:31:30 a 23:36:34 de Colombia,
5 min 4 s). Desde la revisión de las 23:36 responde `200`. Esa caída queda
fuera del horario operativo (después de las 22:00) y antes de la primera
semana completa, así que no cuenta en el reporte. Es el mismo arranque en frío
que hacía fallar a diario al monitor de GitHub.

**También mantiene despierto a Render.** Con una consulta cada 5 minutos el
servicio gratuito no llega a dormirse (se duerme tras 15 minutos sin tráfico),
así que deja de pagar el arranque en frío (de 30 segundos a un minuto) que hacía fallar
al monitor de GitHub. Un servicio gratuito despierto todo el mes gasta casi las
750 horas gratuitas del workspace de Render: si el workspace de Santiago tiene
otro servicio gratuito, entre los dos podrían agotarlas antes de fin de mes.

**Cómo se arma el reporte.** UptimeRobot mide las 24 horas; el requisito solo
pide el horario operativo (5:00 a 22:00 de Colombia). Al cierre del período:

1. Del registro de eventos del monitor, anotar cada caída con su inicio y su
   duración, en hora de Colombia.
2. Por cada día, contar los minutos caídos que quedan dentro de 5:00 a 22:00
   (1.020 minutos por día) y calcular `(1020 - minutos caídos) / 1020 * 100`.
3. La semana es la suma de los siete días: `(7140 - minutos caídos) / 7140 * 100`.
4. Anotar también el porcentaje de 24 horas que muestra UptimeRobot, aparte.

**Criterio para la semana con UptimeRobot (lo decidió Luis el 2026-11-24, antes
del cierre de la semana).** UptimeRobot no muestra cada comprobación (ver
«Revisión en la cuenta de UptimeRobot»), así que la semana no se mide contando
comprobaciones sino por **minutos caídos** según el registro de eventos, con la
receta de arriba:

- **Período:** del lunes 2026-11-23 al domingo 2026-11-29, solo de 5:00 a
  22:00 de Colombia: 7 días × 1.020 minutos = **7.140 minutos**.
- **Minutos caídos:** la duración de cada caída del registro, desde que el
  monitor la marca hasta que vuelve a estar arriba, contando solo la parte que
  cae dentro de 5:00 a 22:00.
- **Pausas:** si el monitor se pausa dentro del horario, ese tiempo cuenta como
  caído, porque no hay medición que lo respalde.
- **Disponibilidad de la semana:** `(7140 - minutos caídos) / 7140 * 100`.
- **Implementado** con 99 % o más: como máximo **71 minutos y 24 segundos**
  caídos en el horario de la semana. Con más, RQNF-02 queda en Parcial.
- La regla se fijó el martes 24, con el lunes ya medido y antes del cierre de
  la semana, y no se cambia después.

**Calendario.**

| Fecha | Qué se puede decir |
|---|---|
| Lunes 2026-11-23 a las 22:00 | **Hecho.** El primer día operativo completo dio 100 % y RQNF-02 pasa a **Parcial** (ver «Reporte con UptimeRobot») |
| Viernes 2026-11-27 (entrega) | «En medición desde el 22 de noviembre», con los días completos que lleve (lunes a jueves) |
| Domingo 2026-11-29 a las 22:00 | **Hecho.** Cerró la primera semana completa (lunes 23 a domingo 29) con 0 minutos caídos en el horario (100 %): **Implementado** (ver «Reporte de la semana del 23 al 29 de noviembre») |
| Lunes 2026-11-30 | **Hecho** el 2026-11-29 en la noche: el reporte con los siete días está en «Reporte de la semana del 23 al 29 de noviembre» |

## Reporte con UptimeRobot

Datos de la página pública de estado (https://stats.uptimerobot.com/zqKSy3C8RT),
consultados el 2026-11-23 a las 23:55 de Colombia (2026-11-24 04:55 UTC).
Extracto de lo que devolvió, con los campos que usa este reporte y sus cifras
sin cambios: `Documentación/evidencias/rqnf-02-uptimerobot-2026-11-23.json`.

**Registro de eventos.** Desde que se activó, el monitor registra una sola
caída:

| Inicio (Colombia) | Fin (Colombia) | Duración | Motivo | ¿En el horario operativo? |
|---|---|---|---|---|
| 2026-11-22 23:31:30 | 2026-11-22 23:36:34 | 5 min 4 s | HTTP 503 en la primera comprobación, mientras Render despertaba | No: domingo, después de las 22:00 |

Después no hay ningún otro evento: la API siguió arriba.

**Reporte por día** (horario operativo de 5:00 a 22:00 = 1.020 minutos por día):

| Día (Colombia) | Minutos caídos en el horario | Disponibilidad en el horario | Estado |
|---|---:|---:|---|
| Lunes 2026-11-23 | 0 | **100 %** (0 minutos caídos registrados de 1.020) | Medido |
| Martes 2026-11-24 a domingo 2026-11-29 | — | — | Ver «Reporte de la semana del 23 al 29 de noviembre» |

Con este día, RQNF-02 pasa a **Parcial** (ver el criterio de abajo).

**Lo que muestra UptimeRobot.** Al consultarla marcaba 100 % en las últimas
24 horas y 99,654 % en los últimos 7 días. La cifra de 7 días cubre solo el
tiempo que lleva el monitor (unas 24 horas y 25 minutos al consultarla) e
incluye la caída del domingo a las 23:31; con 7 días completos, esa misma caída
daría 99,95 %. La barra del 23 de noviembre en la página pública marca 99,648 %
porque UptimeRobot arma las barras por días UTC: esa barra va del domingo 22 a
las 19:00 al lunes 23 a las 19:00 de Colombia, así que también incluye la caída
del domingo. El requisito solo cuenta el horario operativo; por eso el reporte
se arma con el registro de eventos, como dice «Cómo se arma el reporte».

**Cada cuánto midió.** El monitor está configurado para comprobar cada 5
minutos («Checked every 5 minutes») y el registro no tiene pausas: solo el
inicio, la caída del domingo y la vuelta. La página pública no muestra cada
comprobación. De las 204 que tocaban el lunes de 5:00 a 22:00, la muestra trae
95 (entre 37 y 225 ms, con un promedio de 80 ms). Las otras 109 caen en huecos:
de 5:00 a 5:25, de 8:30 a 11:05, de 12:30 a 13:50, a las 14:20, de 16:30 a
18:20 y de 19:30 a 21:55. Con los datos públicos no se puede probar que esas
109 se hicieron.

**Revisión en la cuenta de UptimeRobot (2026-11-24, hacia las 8:25 de
Colombia).** Con la sesión de Luis abierta, se revisó el detalle del monitor en
su cuenta sin cambiar nada. La página se vio con la traducción automática del
navegador: por eso mezcla inglés y español, el nombre del monitor sale como
«API FitLoyalty (Render) - healthz» y las frases citadas abajo son la
traducción.

- «Se revisa cada 5 m.» y «Actualmente activo desde hace 1 día, 8 horas y 49
  minutos»: sigue arriba, sin pausas, desde la vuelta del domingo a las 23:36.
- Últimas 24 horas (del lunes 23 a las 8:25 al martes 24 a las 8:25): 100 %,
  0 incidentes, 0 minutos caídos.
- Últimos 7 días: 99,744 %, 1 incidente, 5 min 4 s de caída. Esta cifra cubre
  también el lunes de 5:00 a 8:25, que queda fuera de la ventana de 24 horas,
  y su único incidente es la caída del domingo.
- Últimos incidentes: solo el 503 del domingo 22 a las 23:31:30, de 5 min 4 s.
  La lista termina ahí («¡Eso es todo, amigos!»).
- Capturas, recortadas sin los datos de la cuenta:
  `Documentación/evidencias/capturas/rqnf-02/uptimerobot-cuenta-resumen-2026-11-24.jpg`
  y `Documentación/evidencias/capturas/rqnf-02/uptimerobot-cuenta-incidentes-2026-11-24.jpg`.
  Lo que se leyó, con los bloques del gráfico:
  `Documentación/evidencias/rqnf-02-uptimerobot-cuenta-2026-11-24.txt`.

**UptimeRobot no muestra cada comprobación, ni en la página pública ni en la
cuenta.** El gráfico de la cuenta (últimas 24 horas) trae un promedio por
bloque de 30 minutos y, a las 8:25, tenía los mismos huecos que la página
pública: el lunes no había bloques entre las 8:25 y las 11:10, entre las 12:10
y las 13:55, entre las 16:25 y las 18:25 ni entre las 19:25 y las 22:40. Lo que
muestra cambia de una consulta a otra: a las 8:25 el gráfico no tenía bloques
entre las 4:00 y las 7:25 del martes, y a las 8:44 la página pública ya traía
comprobaciones de 5:55 a 7:25 (18 puntos; falta el de las 6:50). Cada consulta a la página
pública trae unos 150 puntos (150 el 23 y 154 el 24), lo que parece un límite
de lo que muestra. Por eso, **con lo que muestra UptimeRobot no se puede contar
ni probar que se hicieron las 204 comprobaciones del lunes**. Lo que respalda
el 100 % es el registro de eventos: el monitor estuvo activo, sin pausas y sin
caídas.

Hay indicios de que las comprobaciones de los huecos sí se hicieron:

- Comprobaciones que no se veían a las 8:25 aparecieron en la consulta de las
  8:44: las del martes de 5:55 a 7:25.
- Render, en el plan gratis, suspende el servicio después de 15 minutos sin
  tráfico y tarda alrededor de un minuto en volver (ver «Causa probable del
  `503`»). Después de cada hueco del lunes, el primer bloque promedió entre 61
  y 85 ms. Si la API se hubiera dormido durante un hueco, la primera
  comprobación después de él habría tardado cerca de un minuto o habría
  fallado: el promedio de ese bloque habría subido a varios segundos o el
  registro tendría una caída.
- El workflow de GitHub corrió el lunes dos veces dentro del hueco de la tarde
  de la página pública (16:30 a 18:20). A las 16:43 corrió el calentamiento,
  que no cuenta como medición; según su log, recibió HTTP 200 en el primer
  intento. A las 16:59 corrió una medición, que salió bien (HTTP 200 y
  `status=ok`).

Con esto, RQNF-02 sigue en **Parcial**. La condición de Parcial pide un día
operativo completo «de mediciones cada 5 minutos». Aquí se da por cumplida con
la configuración del monitor (cada 5 minutos) y con el registro de eventos sin
pausas ni caídas, no con un conteo de comprobaciones, porque UptimeRobot no las
muestra todas. Por el mismo motivo, la semana se mide por minutos caídos (ver
«Criterio para la semana con UptimeRobot»).

## Reporte de la semana del 23 al 29 de noviembre

Datos de la página pública de estado (https://stats.uptimerobot.com/zqKSy3C8RT),
consultados el 2026-11-29 a las 23:45 de Colombia (2026-11-30 04:45 UTC),
después del cierre de la semana. Extracto con los campos que usa este reporte y
sus cifras sin cambios: `Documentación/evidencias/rqnf-02-uptimerobot-2026-11-29.json`.

**Registro de eventos.** Sigue teniendo solo tres eventos, los mismos del
reporte del lunes 23: el inicio del monitor (domingo 22 a las 23:30), la caída
de la primera comprobación (de 23:31:30 a 23:36:34, HTTP 503 mientras Render
despertaba) y la vuelta. Del lunes 23 a las 5:00 al domingo 29 a las 22:00 no
hay ningún evento: ni caídas ni pausas. El monitor sigue configurado para
comprobar cada 5 minutos («Checked every 5 minutes»).

**Reporte por día** (horario operativo de 5:00 a 22:00 = 1.020 minutos por día):

| Día (Colombia) | Minutos caídos en el horario | Disponibilidad en el horario |
|---|---:|---:|
| Lunes 2026-11-23 | 0 | 100 % |
| Martes 2026-11-24 | 0 | 100 % |
| Miércoles 2026-11-25 | 0 | 100 % |
| Jueves 2026-11-26 | 0 | 100 % |
| Viernes 2026-11-27 | 0 | 100 % |
| Sábado 2026-11-28 | 0 | 100 % |
| Domingo 2026-11-29 | 0 | 100 % |

**Cuenta de la semana** (criterio de «Criterio para la semana con UptimeRobot»):

| Concepto | Valor |
|---|---:|
| Horario operativo de la semana (7 días × 1.020 minutos) | 7.140 minutos |
| Minutos caídos registrados dentro del horario | 0 |
| Disponibilidad en el horario | **100 %** |
| Máximo permitido para el 99 % | 71 minutos y 24 segundos |

**Lo que muestra UptimeRobot.** Al consultarla marcaba 100 % en los últimos 7
días y 99,950 % en los últimos 30 (esta cifra incluye la caída del domingo 22).
Las barras por día van por días UTC (en Colombia, de 19:00 a 19:00): la del 23
marca 99,648 % porque incluye la caída del domingo 22 a las 23:31; las del 24
al 29 marcan 100 %.

**Despliegue de la release 4.** El domingo 29 en la noche, después de las
22:00, se desplegó la release 4 en Render. El monitor no registró ninguna caída
por ese despliegue, y de todos modos quedó fuera del horario y de la semana.

**Límite, igual que en el reporte del lunes 23:** UptimeRobot no muestra cada
comprobación, así que el 100 % sale del registro de eventos (sin caídas ni
pausas) y no de contar comprobaciones (ver «Revisión en la cuenta de
UptimeRobot»). Lo ideal son 30 días medidos; queda para T7.

Con esta semana, RQNF-02 pasa a **Implementado**.

## Criterio de estado de RQNF-02

| Estado | Condición |
|---|---|
| Pendiente | Mientras no haya un día operativo completo medido. Un monitor sin datos no demuestra disponibilidad |
| Parcial | Al menos un día operativo completo (5:00 a 22:00) de mediciones cada 5 minutos, con el reporte lleno. También si la medición de 7 días da menos de 99 %. Estado del 2026-11-23 al 2026-11-29 |
| Implementado | 7 días seguidos (una semana completa de lunes a domingo) con 99 % o más del horario operativo sin caídas, según el registro de eventos de UptimeRobot: como máximo 71 minutos y 24 segundos caídos de los 7.140 de la semana (ver «Criterio para la semana con UptimeRobot»; antes del 2026-11-24 decía «unas 1.428 mediciones nominales con 99 % o más de mediciones exitosas»). Lo ideal son 30 días. **Estado actual, desde el 2026-11-29** |

## Pendiente para completar D3

1. ~~Activar un monitor externo que mida cada 5 minutos.~~ Hecho: UptimeRobot,
   desde el 2026-11-22 a las 23:30 de Colombia.
2. ~~Anotar aquí el proveedor y la fecha y hora en que quedó activo.~~ Hecho:
   ver «Monitor externo (UptimeRobot)».
3. Confirmar con Santiago que el workspace de Render no tenga otro servicio
   gratuito que consuma las 750 horas del mes.
4. ~~Al cierre del período, llenar el reporte con los datos del monitor
   externo, con una fila por día de Colombia y una fila con la suma de la
   semana.~~ Hecho el 2026-11-29: ver «Reporte de la semana del 23 al 29 de
   noviembre».
5. Decidir si se apaga `availability-monitor.yml`, que ya no aporta evidencia.
6. ~~Unificar cómo se mide antes del reporte de la semana.~~ Hecho el
   2026-11-24: Luis decidió medir la semana por minutos caídos según el
   registro de eventos de UptimeRobot, porque UptimeRobot no muestra cada
   comprobación. Ver «Criterio para la semana con UptimeRobot».
