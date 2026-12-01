# Linter del backend y del frontend (T6, ítem 14)

| Dato | Valor |
|---|---|
| Ítem de la lista T6 | 14: «Linter (PEP8/ESLint u otro) sin errores críticos; sin regresiones respecto a T5» |
| Responsable | Santiago (plan de pruebas, sección 7) |
| Fecha | 2026-11-25, sobre `develop` @ `483654e`. La sección de regresiones, el 2026-12-01 sobre `develop` @ `90bfd94` |
| Herramienta | ESLint 9.39.5 (configuración plana) |
| Cómo correrlo | `pnpm --dir backend lint` y `pnpm --dir frontend lint` |
| En el CI | Paso «Linter (ESLint)» en los jobs `backend` y `frontend` de `.github/workflows/tests.yml`: un error hace fallar el PR; los avisos no |

## Resultado

| Proyecto | Antes de este cambio | Después | Configuración |
|---|---|---|---|
| Backend | No había linter. Con las reglas de abajo: 4 errores y 15 avisos | **0 errores**, 8 avisos | [`backend/eslint.config.js`](../../backend/eslint.config.js) |
| Frontend | No había linter. Con las reglas de abajo: 5 errores y 12 avisos | **0 errores**, 8 avisos | [`frontend/eslint.config.mjs`](../../frontend/eslint.config.mjs) |

Antes de T6 el proyecto no tenía linter configurado: ni dependencia, ni script, ni paso en el CI. Por eso no hay un resultado de linter de T5 con qué comparar. Desde ahora el CI impide que entre un error nuevo. Que no haya regresiones en lo que ya funcionaba se comprueba con las pruebas: ver [«Sin regresiones respecto a T5»](#sin-regresiones-respecto-a-t5).

## Sin regresiones respecto a T5

Como el linter es nuevo, la otra mitad del ítem se mide con las pruebas: lo que ya funcionaba antes de T6 tiene que seguir funcionando. El punto de partida medible es la línea base del 2026-10-26, la primera medición del bootcamp de pruebas, con el código que venía de T5 (`develop` @ `7e3ede9`).

| Comprobación | Resultado | Dónde se ve |
|---|---|---|
| **Las pruebas de octubre contra el código de hoy.** Las 251 pruebas del backend que existían el 2026-10-26 se copiaron sin tocarlas y se corrieron contra el código del 2026-12-01 | **228 de 251 pasan.** Las 23 que fallan son de cambios hechos a propósito, cada uno con su commit y sus pruebas nuevas (tabla de abajo) | [`regresion-pruebas-octubre-2026-12-01.txt`](../pruebas/resultados-de-ejecucion/regresion-pruebas-octubre-2026-12-01.txt) |
| **Ninguna fusión con una prueba rota.** `develop` y `main` exigen 6 checks en verde (`rama`, `backend`, `frontend`, `integracion`, `e2e` y `evidencia-individual`) | El #113 comprobó que una prueba rota en cada capa bloquea la fusión | Regla de rama; `.github/workflows/tests.yml` |
| **La cobertura nunca baja** (regla de trinquete del bootcamp) | Umbral del backend: de 39 / 35 / 43 / 41 (sentencias, ramas, funciones y líneas, 2026-10-26) a **90 / 84 / 89 / 91**. Panel: de 1 / 9 / 6 / 1 a **85 / 92 / 93 / 85** | `backend/jest.config.js`, `frontend/vite.config.js`, [líneas base](../pruebas/resultados-de-ejecucion/) |
| **Linter** | 0 errores en el backend y el panel, en el CI desde el #130 | Tabla «Resultado» de arriba |

### Las 23 pruebas de octubre que hoy fallan, y por qué

Ninguna es un daño: todas simulan la base de datos o el contrato de la API como eran en octubre, y el código cambió a propósito después.

| Pruebas | Qué esperaban | Qué pasa hoy | Cambio a propósito |
|---|---|---|---|
| 6 del check-in (`acceso-bloqueado`, `checkin-notificaciones`) | 201 o 200 | 503: el doble de la base de octubre solo simula `query`, y el check-in ahora guarda dentro de una transacción con `pool.connect()` | `67478b9` (2026-11-19): arreglo del #80, dos ingresos con dos peticiones casi simultáneas |
| 10 del job de vencimientos (`expiracion`) | Envía el aviso | No envía: el mismo motivo; el job ahora revisa las reglas de la Ley 2300 dentro de una transacción | `2d75efc` (2026-11-21): RQNF-16 |
| 3 del registro de envíos (`POST /notificaciones/enviado`) | 201, 404 y 503 | 400: el cuerpo de octubre no trae `mensaje`, que ahora es obligatorio para dejar constancia del texto enviado | `30cb421` (2026-11-13): arreglo del #24 (RQF-09) |
| 3 del contrato (`contrato`) | 200 | 409 `CONTRACT_INCOMPLETE`: ya no se envía un contrato al que le faltan datos del gimnasio | `e66e54f` (2026-11-17): RQNF-18 |
| 1 de la prueba gratis (`reglas-base`) | 500 si la base falla | 503 `DB_UNREACHABLE` | `63648a3` (2026-10-27): la base caída se responde con 503 |

Cómo repetirlo (desde `backend/`):

```bash
mkdir tests-viejas-tmp
git -C .. archive 7e3ede9 backend/tests | tar -x -C tests-viejas-tmp --strip-components=2
npx jest --rootDir . --testMatch "<rootDir>/tests-viejas-tmp/**/*.test.js" --coverage=false
rm -rf tests-viejas-tmp
```

### Reglas

- **Las dos:** las recomendadas de ESLint (`@eslint/js`), que detectan variables sin declarar, código inalcanzable, claves duplicadas, comparaciones con `NaN` y similares. Además: `eqeqeq` (comparar con `===`, salvo `== null`), `no-var` y `no-empty`, que permite el `catch` vacío.
- **Frontend:** las reglas de React (`eslint-plugin-react`) y de los hooks (`eslint-plugin-react-hooks`). Un hook dentro de un `if` o un bucle es error.
- **Avisos, no errores:** variables sin usar (`no-unused-vars`), `prefer-const` y las dependencias de `useEffect` (`exhaustive-deps`).

Decisiones de la configuración:
- **`catch` vacío permitido.** En este código es a propósito: un `ROLLBACK` de mejor esfuerzo que, si falla, no cambia nada (`auth.js`, `staff.js`). Los demás bloques vacíos sí son error.
- **`react/prop-types` apagada.** El proyecto no usa PropTypes.
- **`fetchpriority` en minúscula permitido.** React 18 no conoce la prop `fetchPriority` (llega en React 19); en minúscula pasa tal cual al `<img>` y el navegador la entiende (`LandingPage.jsx`).

### Errores corregidos

| Archivo | Error | Corrección |
|---|---|---|
| `frontend/src/components/ErrorBoundary.jsx:50` | `process` no está definido en el navegador (`no-undef`) | `import.meta.env.PROD`, la forma de Vite. Hace lo mismo: el detalle del error solo se ve fuera de producción |
| `frontend/src/pages/MiembrosPage.jsx:733` | Tres escapes innecesarios en `/[\s\-\(\)\+]/` (`no-useless-escape`) | `/[\s\-()+]/`. Se comprobó que limpia el teléfono igual |

Los 4 errores del backend eran `catch` vacíos (ver «Decisiones» arriba).

### Avisos limpiados en la zona de Santiago

`backend/src/routes/checkin.js`, `backend/src/lib/whatsapp.js` y `frontend/src/pages/CheckinPage.jsx`: variables de error sin usar en `catch`, una función muerta (`isWhatsAppModuleEnabled`), dos `let` que deben ser `const`, e importaciones y variables sin usar (`EmptyState`, `COP`, `seenIds`, `useMemo`, `idx`).

## Deuda técnica: avisos que quedan

Ninguno rompe nada; se limpian cuando el dueño toque el archivo. Están en orden de prioridad.

| Prioridad | Archivo | Aviso | Por qué importa | Zona |
|---|---|---|---|---|
| Media | `frontend/src/pages/CheckinPage.jsx:123` | Al `useEffect` le falta `handleAutoCheckIn` entre sus dependencias | Puede usar una versión vieja de la función. No se cambió porque altera cuándo se dispara el check-in automático, y hay que probarlo con el lector | Santiago |
| Media | `backend/src/routes/miembros.js:100` | `decryptQrCode` sin usar | Copia de la función de `checkin.js`: dos versiones del mismo descifrado | Luis |
| Baja | `backend/src/index.js:39` | `IS_PROD` sin usar | Código muerto | Daniel |
| Baja | `frontend/src/pages/MiembrosPage.jsx:390`, `:489` | `qrCanvasRef` y `crearRipple` sin usar | Código muerto | Luis |
| Baja | `frontend/src/pages/DashboardPage.jsx:32` | `useMemo` importado sin usar | Código muerto | Luis |
| Baja | `backend/src/routes/dashboard.js:242` | `idx` sin usar | Código muerto | Luis |
| Baja | `backend/src/index.js:145`, `backend/src/middleware/auth.js:55`, `backend/src/routes/miembros.js:111`, `backend/scripts/postinstall.js:71`, `frontend/src/components/MenuNotificaciones.jsx:45`, `frontend/src/pages/MiembrosPage.jsx:840` | Variable del `catch` sin usar | Se puede escribir `catch {` | Varios |
| Baja | `backend/src/middleware/errorHandler.js:17` | `next` sin usar en `notFound` | Express lo pasa igual; se puede llamar `_next` | Daniel |
| Baja | `frontend/src/components/ErrorBoundary.jsx:23` | Comentario `eslint-disable` que ya no hace falta | Se borra la línea | — |
| Baja | `frontend/tests/TrialContext.test.jsx:7` | `waitFor` importado sin usar | Código muerto en una prueba | Luis |

## Cómo repetirlo

```bash
pnpm --dir backend install
pnpm --dir backend lint
pnpm --dir frontend install
pnpm --dir frontend lint
```

Los dos deben terminar con `0 errors`.
