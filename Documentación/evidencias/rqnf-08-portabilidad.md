# RQNF-08: la aplicación corre en contenedores

**Fecha:** 2026-11-26 · **Código:** `develop` @ `7abc455` (el contenido de la release 4).
**Resultado:** las dos imágenes se construyen desde cero y, ya prendidas, funcionan. El backend aplica las 22 migraciones en una base vacía y responde por sí mismo y a través del nginx del frontend. Se puede registrar un gimnasio y entrar con él.

## Qué se probó

1. **Construir las imágenes** con los `Dockerfile` del repositorio. La instalación de dependencias y el build se corrieron completos; de la caché de Docker solo salieron la imagen base y dos pasos de copia (`WORKDIR` y `COPY package.json ...`).

   ```bash
   docker build -t fitloyalty-api:rqnf08 backend
   docker build -t fitloyalty-web:rqnf08 frontend
   ```

   | Imagen | Base | Tiempo | Tamaño |
   |---|---|---:|---:|
   | `fitloyalty-api` | `node:24-alpine`, dos etapas; corre como el usuario `node` | 58 s | 510 MB |
   | `fitloyalty-web` | build con `node:24-alpine` y nginx:alpine para servirlo | 36 s | 114 MB |

2. **Prenderlas como en `docker-compose.yml`:** la base (`postgres:16-alpine`, 16.15), el backend con `NODE_ENV=production`, `DB_SSL=false` y un `JWT_SECRET` de prueba, y el frontend. Todo va en una red propia, con el alias `backend` que espera `frontend/nginx.conf`. No se usó `docker compose up` porque el compose fija los nombres `fitloyalty_db`, `fitloyalty_backend` y `fitloyalty_frontend` y el volumen `fitloyalty_pgdata`, que en este equipo ya son la base de desarrollo. Se usaron otros nombres y otros puertos, con las mismas imágenes y las mismas variables.

3. **Comprobar** lo siguiente:

   | Comprobación | Resultado |
   |---|---|
   | `HEALTHCHECK` de cada `Dockerfile` | `healthy` en los dos |
   | Migraciones en la base vacía | 22 aplicadas, de la 002 a la 021 (`schema_migrations`: 22 filas) |
   | `GET /api/healthz` y `GET /api/health` en el backend | 200; `/api/health` responde «PostgreSQL conectado» |
   | `GET /` y `GET /miembros` en el frontend | 200, la misma página (`FitLoyalty · El motor para tu gimnasio`): las rutas de React caen en `index.html` |
   | `GET /api/health` a través del frontend | 200: nginx pasa `/api/*` al backend |
   | `POST /api/auth/signup` y `POST /api/auth/login` a través del frontend | 201 y 200, con token; queda 1 gimnasio en la base |

**Entorno:** Docker Desktop en Windows 11 (WSL2). Base, contraseñas y gimnasio desechables; se borraron al terminar. No se tocó producción.

## Lo que no cubre

- **Render no usa esta imagen.** Corre el backend con su entorno Node nativo (`render.yaml`), y Vercel construye el frontend por su cuenta. La imagen es la vía para instalarlo en cualquier otro servidor con Docker.
- **`docker build` no está en el CI**, así que esta prueba es manual y vale para este commit. Queda en la deuda técnica (B11).
- **WhatsApp automático no entra en la imagen.** El `Dockerfile` se salta la descarga de Chrome a propósito (`PUPPETEER_SKIP_DOWNLOAD`), igual que en Render.
