# INF-03.0 — Reconocimiento del entorno y preparación del despliegue

## 1. Identificador de fase

**INF-03.0** — reconocimiento del entorno VNRT y preparación del despliegue de OpenLicitData.

**Estado:** completada en modo diagnóstico y planificación. **INF-03.1 no iniciada.**

## 2. Fecha y hora

**Verificación ejecutada:** 2026-12-30T00:45:18Z.

**Informe sanitizado preparado:** 2026-12-30, a partir del informe privado autorizado. No se modificó el original privado.

## 3. Objetivo

Verificar, sin realizar cambios, el estado real de VNRT, los repositorios, las herramientas, Docker, los servicios existentes, las dependencias y las credenciales; distinguir la arquitectura implementada de la propuesta y preparar un plan de instalación y despliegue incremental sujeto a autorización.

**Alcance:** exclusivamente diagnóstico y planificación. No se instalaron paquetes, desplegaron servicios, descargaron imágenes ni ejecutaron APIs externas de la aplicación. No se modificaron código funcional, locks, credenciales ni historial Git durante el diagnóstico. Data Research no fue modificado.

## 4. Rama y commit inicial

**OpenLicitData, rama de trabajo de desarrollo:**

- Rama: `docs/vnrt-migration`.
- HEAD: `f33c284e2bf1b364bd69d0236f3299afb2858ce29e9cb1bedf9eb4a2ce141cc8`.
- Estado del árbol: limpio.
- `git fsck --full`: exit 0.
- Commits locales ausentes de todos los remotos: 14.

**Repositorio Data Research:**

- Rama: `master`.
- HEAD: `04acc5f5aba44c975473c33d460f042f9b879279`.
- Estado del árbol: limpio.
- `git fsck --full`: exit 0.
- Sin remoto configurado; 13 commits locales.

**Base de publicación de este informe:**

- Rama: `reports/progress`.
- Base: `origin/main`, commit `dce533369bfa7ecacdafedbe15c08fed2c401bc647ce8e93e2e7cc91556887c5`.
- Worktree separado; no se fusionó ni publicó la rama de desarrollo.

## 5. Actividades realizadas

1. Lectura y verificación de la existencia de la documentación obligatoria del proyecto, incluidos `AGENTS.md`, `README.md`, `PROJECT_STATUS.md`, `CHANGELOG.md`, planes, documentos de arquitectura, ADR y auditoría.
2. Comprobación no destructiva del host: sistema operativo, kernel, virtualización, CPU, memoria, swap, disco, carga y usuario.
3. Comprobación de red sin escaneos: interfaces, ruta predeterminada, DNS, sockets en escucha, servicios activos y estado legible de firewall.
4. Verificación de Git en `openlicitdata`, `openlicitdata-data-research`, `private` y `tools`: rama, HEAD, estado, ramas, commits no publicados e integridad.
5. Inventario de versiones y disponibilidad de herramientas.
6. Verificación de la ausencia de Docker Engine, Compose, Buildx y containerd, sin instalarlos.
7. Inventario de servicios implementados en `legacy/licitdata/` y de componentes propuestos para la arquitectura nueva.
8. Comprobación de entornos reconstruidos y locks sin actualizarlos.
9. Verificación de permisos de `~/workspace/private/` y de la ausencia de archivos en `~/workspace/private/credentials/`, sin leer secretos.
10. Preparación del informe privado y de esta versión sanitizada para revisión mediante GitHub.

## 6. Archivos creados o modificados

**Creados en la rama `reports/progress`:**

- `reports/infrastructure/INF-03.0-REPORT.md`.
- `reports/README.md`.
- `reports/LATEST.md`.
- `reports/development/.gitkeep`.
- `reports/testing/.gitkeep`.
- `reports/research/.gitkeep`.
- `reports/experiments/.gitkeep`.
- `reports/security/.gitkeep`.

**Modificados en la rama `reports/progress`:**

- `AGENTS.md`: incorporación de la sección permanente **Protocolo de colaboración con ChatGPT**.

**No modificados:** código funcional, `PROJECT_STATUS.md`, `CHANGELOG.md`, locks, repositorios de datos, credenciales e historial de desarrollo. El informe privado original permanece fuera de Git.

## 7. Comandos relevantes, sanitizados

**Durante el diagnóstico, solo lectura:**

```bash
git status --porcelain=v1 --untracked-files=all
git rev-parse HEAD
git fsck --full --no-dangling --no-progress
git ls-remote --heads origin
uname -r
lscpu
free -h
df -hT /
ss -lntupH
systemctl is-active ufw
systemctl is-active firewalld
uv pip check --python <entorno>
npm ls --depth=0
```

Se omiten direcciones, interfaces, rutas de red y valores de credenciales. Las comprobaciones de permisos privados consultaron solo metadatos; no se mostró contenido de secretos.

**Propuestos para INF-03.1, no ejecutados** — instalación oficial de Docker Engine en Ubuntu 24.04:

```bash
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
  -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF

sudo apt update
sudo apt install docker-ce docker-ce-cli containerd.io \
  docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now containerd docker
sudo docker version
sudo docker info
sudo docker compose version
sudo docker buildx version
```

Estos comandos requieren autorización privilegiada interactiva y no se ejecutaron. La descarga de imágenes y el arranque de servicios requieren autorización adicional.

## 8. Resultados verificados

### 8.1 Host VNRT

| Aspecto | Resultado | Clasificación |
|---|---|---|
| SO | Ubuntu 24.04.5 LTS | VERIFIED |
| Kernel | `6.8.0-155-generic` | VERIFIED |
| Arquitectura y virtualización | `x86_64`, KVM, VT-x | VERIFIED |
| CPU | 6 CPU lógicas online, Intel Xeon Sapphire Rapids | VERIFIED |
| Memoria | 15 GiB totales; 1,3 GiB usados y 14 GiB disponibles en la medición | VERIFIED |
| Swap | 8 GiB, sin uso en la medición | VERIFIED |
| Almacenamiento | 296 GiB ext4; 19 GiB usados, 265 GiB libres (7 %) | VERIFIED |
| Uptime | Aproximadamente 7 días y 4 horas | VERIFIED |
| Carga | `0,00 / 0,04 / 0,06` | VERIFIED |
| sudo no interactivo | No disponible; requiere contraseña | VERIFIED |

### 8.2 Red y servicios del host

- **VERIFIED:** hay conectividad configurada, ruta predeterminada y DNS; no se realizaron escaneos ni cambios de red.
- **VERIFIED:** se omiten direcciones, interfaces y rutas internas por sanitización.
- **VERIFIED:** UFW está activo; firewalld está inactivo.
- **PARTIAL:** las reglas UFW/nftables no pudieron leerse sin privilegios; no se modificaron.
- **VERIFIED:** Nginx está activo, aunque no se observaron sockets TCP en los puertos HTTP/HTTPS candidatos durante el chequeo.
- **VERIFIED:** Ollama está activo en loopback. No se detuvo; requiere autorización y debe reconciliarse con la decisión de usar APIs externas.
- **VERIFIED:** no había conflictos en los puertos candidatos de OpenLicitData.

### 8.3 Gentle Shell

- **VERIFIED:** `gentle-shell 5.4.0`, Pi `1.12.0`, paquete global `gentle-pi@5.4.0`.
- **VERIFIED:** el ejecutable se resuelve en `~/.npm-global/bin/gentle-shell` y se ejecuta directamente en VNRT.
- **VERIFIED:** proceso local `node .../gentle-shell` bajo la cuenta de trabajo; home aislado `~/.gentle-shell/agent`.
- **DOCUMENTED:** Gentle Shell es el agente principal y definitivo de desarrollo; Ubuntico es solo estación de acceso remoto y respaldo temporal.
- **VERIFIED:** OpenCode quedó fuera del entorno requerido; no se instaló, configuró ni desinstaló. No se copiaron credenciales de otro entorno.

### 8.4 Repositorios

| Directorio | Resultado |
|---|---|
| `~/workspace/openlicitdata/` | VERIFIED: rama `docs/vnrt-migration`, HEAD `f33c284...`, árbol limpio, `git fsck` exit 0, modo `775`. |
| `~/workspace/openlicitdata-data-research/` | VERIFIED: rama `master`, HEAD `04acc5f5...`, árbol limpio, `git fsck` exit 0, modo `775`. |
| `~/workspace/private/` | VERIFIED: existe, modo `700`, no es worktree Git. |
| `~/workspace/tools/` | VERIFIED: existe, modo `755`, no es worktree Git. |

**Publicación:** `docs/vnrt-migration` tiene 14 commits no publicados; `audit/baseline-validation` 2; `design/hybrid-cloud-architecture` 6; `fix/baseline-remediation` 4. Data Research no tiene remoto configurado. La publicación de la rama de desarrollo permanece congelada por la remediación pendiente del historial remoto; no se publicó ni reescribió.

### 8.5 Herramientas

| Herramienta | Estado verificado |
|---|---|
| Git | `2.43.0` |
| Gentle Shell | `5.4.0`; Pi `1.12.0` |
| Tmux | `3.4` |
| Python del sistema | `3.12.3` |
| Python administrado por uv | `3.12.13` |
| uv | `0.11.20` |
| fnm | `1.39.0` |
| Node 22 | `22.24.0`; npm `10.9.9`, funcional mediante fnm |
| Node 24 | `24.24.0`; npm `11.21.3`, funcional mediante fnm |
| Node activo por `PATH` | `26.15.1`, npm `11.21.3`; fuera de fnm |
| Docker Engine, Compose y Buildx | Ausentes |
| containerd | Ausente |
| Tectonic | `0.17.0` |
| latexmk | Ausente |
| Poppler | PARTIAL: `pdftotext 24.02.0`; `pdfinfo` y paquete del sistema ausentes |
| Tesseract | Ausente |
| curl | `8.5.0` |
| jq | `1.7` |
| rsync | `3.2.8` |
| Compilación | GCC/G++ `13.3.0`, Make `4.3` |

**Riesgo:** el `PATH` actual resuelve Node 26; las validaciones deben fijar Node 22 explícitamente o corregir el entorno mediante decisión separada. No se reinstaló ninguna herramienta funcional.

### 8.6 Docker

- **VERIFIED:** ausentes los paquetes `docker.io`, `docker-ce`, `docker-ce-cli`, `containerd.io`, `docker-buildx-plugin` y `docker-compose-plugin`.
- **VERIFIED:** ausentes los sockets rootful y rootless consultados, las unidades systemd `docker` y `containerd`, y la configuración APT de Docker.
- **VERIFIED:** la cuenta de trabajo no pertenece al grupo `docker`.
- **NOT_VERIFIED:** no pudo inventariarse imágenes, contenedores, redes o volúmenes sin daemon/CLI; no se presume que no existan restos.

### 8.7 Servicios y arquitectura

Implementación existente únicamente en `legacy/licitdata/`:

- Backend FastAPI modular, frontend React/Vite/TypeScript, workers `worker` y `analisis-worker`.
- PostgreSQL 16 con 32 migraciones Alembic.
- MinIO con inicialización y cuenta de servicio.
- Redis para caché/cuotas/colas del sistema anterior.
- Nginx como web/proxy y configuración TLS de producción.
- Prometheus, Grafana, Loki, Alloy, socket-proxy y exporters; Alertmanager no implementado.
- Healthchecks de PostgreSQL, MinIO, Redis, API y web; `/health` y `/health/ready`.
- `db-init`, `minio-init`, `migrate`.
- Cinco Compose: base, dev, prod, test y rehearsal.

**PROPOSED y no implementado:** `services/api`, `services/ingestion`, `services/document-processing`, `services/ai-inference`, `apps/desktop` y `packages/procurement-core` carecen de implementación; no existen Dockerfiles, Compose, Terraform o Kubernetes nuevos.

**ADR:** ADR-001 monorepositorio y ADR-002 alcance inicial están **ACCEPTED**. ADR-003 a ADR-012 están **PROPOSED**.

### 8.8 Dependencias y credenciales

- **VERIFIED:** backend legacy `uv pip check` → 67 paquetes compatibles.
- **VERIFIED:** Data Research `uv pip check` → 34 paquetes compatibles.
- **VERIFIED:** `frontend/node_modules` existe y `npm ls --depth=0` exit 0.
- **NOT_VERIFIED:** no se reejecutaron unitarias, integración ni E2E; los resultados históricos son DOCUMENTED.
- **VERIFIED:** el directorio privado de credenciales existe, está vacío y tiene modo `700`; el directorio privado de informes tiene modo `700` y el informe privado modo `600`.
- **PARTIAL:** la política de seguridad bloqueó la inspección de `.env.example`; no se leyó su contenido.
- **VERIFIED:** no se mostraron, generaron ni copiaron secretos.

**Variables requeridas documentadas — solo nombres:** `POSTGRES_PASSWORD`, `POSTGRES_DB`, `POSTGRES_USER`, `DB_APP_USER`, `DB_APP_PASSWORD`, `DB_EXPORTER_USER`, `DB_EXPORTER_PASSWORD`, `DATABASE_URL`; `S3_ENDPOINT_URL`, `S3_ACCESS_KEY`, `S3_SECRET_KEY`, `S3_APP_ACCESS_KEY`, `S3_APP_SECRET_KEY`, `STORAGE_BUCKET`, `MINIO_IMAGE`, `NONCURRENT_EXPIRE_DAYS`; `REDIS_URL`; `JWT_SECRET`, `SECRETS_KEY`, `CORS_ALLOWED_ORIGINS`, `ALLOWED_HOSTS`, `APP_PUBLIC_URL`, `COOKIE_SECURE`, `ENVIRONMENT`, `EXIGIR_SECRETOS`, `EXPOSE_RESET_LINKS`, `REFRESH_REUSE_GRACE_SECONDS`, `PASSWORD_MIN_LENGTH`, `PASSWORD_REQUIERE_MIXTA`, `LOG_LEVEL`, `LOG_FORMAT`; `MINIMAX_API_KEY`, `LLMAPI_API_KEY`, `OPENROUTER_API_KEY`, `SUBQ_API_KEY`; `PARAGUAY_DNCP_API_KEY`, `COLOMBIA_SOCRATA_APP_TOKEN`, `SECOP_BASE_URL`, `SECOP_APP_TOKEN`; `GF_SECURITY_ADMIN_USER`, `GF_SECURITY_ADMIN_PASSWORD`, `GF_SERVER_ROOT_URL`, `TLS_CERT_PATH`, `TLS_KEY_PATH`; `BACKUP_*`, `PROMETHEUS_RETENTION`, `PROMETHEUS_RETENTION_SIZE`. AWS no tiene contrato de variables aprobado; no se inventan nombres ni claves.

## 9. Resultados de pruebas

- **VERIFIED:** `git fsck --full` exit 0 en OpenLicitData y Data Research.
- **VERIFIED:** `git diff --check` exit 0 en ambos repositorios al cierre del diagnóstico.
- **VERIFIED:** `uv pip check` compatible en 67 y 34 paquetes.
- **VERIFIED:** `npm ls --depth=0` exit 0.
- **VERIFIED:** `scripts/check_workspace.py` → “28 required files” OK en la rama de informes.
- **VERIFIED:** `python3 -m unittest discover -s tests -v` → 2 pruebas OK en la rama de informes.
- **VERIFIED:** control de publicación con `scripts/check_publication_safety.py` (función disponible en el worktree de desarrollo, ejecutada contra este worktree) → 61 archivos de texto rastreados comprobados, sin archivos prohibidos ni secretos de alta confianza.
- **VERIFIED:** `git diff --cached --check` exit 0 y revisión manual complementaria sin direcciones IP, rutas de usuario ni secretos.
- **NOT_VERIFIED:** no se ejecutaron pruebas unitarias, de integración ni E2E del proyecto funcional durante INF-03.0.
- **VERIFIED (histórico, DOCUMENTED):** seis pruebas Compose fallaban por `FileNotFoundError: 'docker'`, no por regresión funcional: `test_el_render_de_produccion_da_redis_a_los_tres_servicios`, `test_el_render_es_hermetico`, `test_el_argumento_de_raiz_valida_el_backend_de_esa_raiz`, `test_el_argumento_de_raiz_usa_el_compose_de_esa_raiz`, `test_el_render_de_produccion_conserva_la_dependencia_de_redis` y `test_sin_argumento_se_valida_el_propio_repositorio`, en `legacy/licitdata/backend/tests/test_check_compose_configuracion.py`.
- **Pendiente:** ejecutar esas seis pruebas cuando Docker esté disponible.

## 10. Métricas obtenidas

**Mediciones del host:** 6 vCPU online; 15 GiB RAM total; 1,3 GiB usados y 14 GiB disponibles; 8 GiB swap sin uso; 296 GiB ext4, 19 GiB usados, 265 GiB libres (7 %); uptime aproximado de 7 días y 4 horas; carga `0,00 / 0,04 / 0,06`.

**Presupuesto de memoria propuesto — PROPOSED, no medido:**

| Servicio | Memoria límite | CPU límite | Concurrencia inicial |
|---|---:|---:|---|
| PostgreSQL | 1.024 MiB | 1,50 | Conexiones limitadas |
| MinIO | 384 MiB | 0,50 | 1 servicio |
| Redis | 96 MiB | 0,25 | 1 servicio |
| API | 512 MiB | 0,75 | 1 proceso |
| Worker | 768 MiB | 0,50 | 1 |
| Worker de análisis | 1.024 MiB | 1,00 | 1 |
| Web/Nginx | 128 MiB | 0,25 | 1 |
| Inicializadores | 1.024 MiB combinados | 0,25–0,50 cada uno | One-shots |
| Prometheus/Grafana/Loki/Alloy | 512 MiB cada uno | 0,25–0,50 | Perfiles de observabilidad |
| Socket-proxy y exporters | 384 MiB combinados | 0,40 combinados | Perfiles de observabilidad |

Núcleo estimado de datos + aplicación: aproximadamente 3.936 MiB. Todos los perfiles: aproximadamente 7.392 MiB. Reserva propuesta: 4 GiB para sistema, Gentle Shell y herramientas, más aproximadamente 0,5 GiB para Docker. No se presentan como picos reales.

**Almacenamiento piloto propuesto — PROPOSED, topes operativos:** Docker/caché 15 GiB; PostgreSQL 5 GiB; MinIO 20 GiB; logs 5 GiB; backups locales 10 GiB; total lógico 55 GiB, con alertas a 70/85 %. No se ejecutó `docker system prune` ni `docker compose down -v`.

**Servicios a mantener apagados:** Ollama cuando se autorice; `analisis-worker` fuera de experimentos documentales/IA; workers de ingesta fuera de pruebas; observabilidad completa fuera de experimentos; E2E y builds fuera de sus ventanas; AWS sin autorización.

## 11. Decisiones técnicas

- **DOCUMENTED:** Gentle Shell es el agente principal y definitivo de desarrollo en VNRT; Ubuntico es solo acceso remoto y respaldo temporal. OpenCode queda fuera del entorno operativo.
- **PROPOSED:** no comenzar INF-03.1 hasta recibir autorización; la primera acción sería la Etapa A limitada a instalar y verificar Docker Engine/Compose.
- **PROPOSED:** tratar el Compose de `legacy/licitdata/` como referencia aislada, no como despliegue de la plataforma definitiva.
- **DOCUMENTED:** la arquitectura nueva sigue pendiente de aprobación de ADR-003 a ADR-012 y no está implementada.
- **PROPOSED:** mantener los servicios de datos sin exposición pública; usar secretos fuera de Git; no descargar imágenes ni desplegar contenedores sin autorización específica.
- **DOCUMENTED:** no se modificó la visibilidad del repositorio, no se reescribió historial y no se publicó la rama de desarrollo.

## 12. Riesgos

| Prioridad | Riesgo | Clasificación |
|---|---|---|
| Alta | Docker ausente y `sudo` requiere contraseña; bloquea la instalación y las seis pruebas Compose | BLOCKED / VERIFIED |
| Alta | ADR-003 a ADR-012 sin aprobar; confundir legacy con arquitectura definitiva | PROPOSED / DOCUMENTED |
| Alta | Historial remoto de LicitData con remediación pendiente; no publicar ramas de desarrollo | DOCUMENTED |
| Alta | Grupo `docker` concedería privilegios equivalentes a root | PROPOSED |
| Alta | Credenciales, TLS, DNS, backups, RPO/RTO y retención sin configurar | NOT_VERIFIED |
| Media | Ollama activo pese a la política de APIs externas | VERIFIED; requiere autorización para detenerlo |
| Media | Nginx existente puede interferir con el futuro proxy | PARTIAL |
| Media | Stack completo puede competir por RAM con Gentle Shell | PROPOSED; sin medición de picos |
| Media | Tesseract y Poppler incompletos; Node activo 26 en lugar de 22 | VERIFIED |
| Media | Reglas de firewall no legibles sin privilegios | PARTIAL |
| Baja | `.env.example` no inspeccionado por política de seguridad | PARTIAL |

## 13. Bloqueos

- **BLOCKED:** instalación de Docker pendiente de autorización y de sesión `sudo` interactiva.
- **BLOCKED:** implementación definitiva condicionada a ADR-003 a ADR-012.
- **DOCUMENTED:** publicación de la rama de desarrollo congelada por la remediación del historial remoto.
- **BLOCKED operativo para esta entrega:** no hay helper HTTPS ni autenticación SSH de escritura GitHub disponible en el entorno verificado; el push debe intentarse con la credencial autorizada sin exponerla y detenerse si falla.
- **NOT_VERIFIED:** inventario de imágenes, contenedores, redes y volúmenes Docker sin daemon.

## 14. Actividades pendientes

1. Revisión de este informe por ChatGPT antes de iniciar INF-03.1.
2. Autorización de la Etapa A de INF-03.1: repositorio APT oficial, instalación de Docker Engine/containerd/Buildx/Compose, inicio de servicios y selección del modelo de acceso (`sudo`, grupo `docker` o rootless).
3. Reejecución de las seis pruebas Compose cuando Docker esté disponible.
4. Confirmar si el primer despliegue será legacy aislado o si se esperará la implementación de la arquitectura nueva.
5. Resolver ADR, secretos, TLS/DNS, retención, backups, OCR/Poppler, Node reproducible y política de publicación.
6. No iniciar INF-03.1 hasta recibir autorización explícita.

## 15. Criterios de aceptación

Para INF-03.0:

- Informe privado conservado fuera de Git y versión sanitizada sin secretos, tokens, credenciales, direcciones internas ni configuraciones institucionales sensibles.
- Estructura `reports/` y `reports/LATEST.md` creados.
- `AGENTS.md` con la sección **Protocolo de colaboración con ChatGPT**.
- Publicación limitada a la rama `reports/progress`, creada desde una base remota autorizada.
- Controles de publicación y revisión del diff/historial ejecutados; detención ante cualquier duda de seguridad o derechos.

Para la instalación propuesta de Docker (no ejecutada):

- `docker version`, `docker info`, `docker compose version` y `docker buildx version` exitosos.
- Daemon activo, sin contenedores de aplicación desplegados ni puertos públicos nuevos.

## 16. Próximos pasos propuestos

1. Revisar `reports/infrastructure/INF-03.0-REPORT.md` y este estado en GitHub.
2. Si el investigador autoriza, ejecutar INF-03.1 Etapa A únicamente: instalar y verificar Docker usando el repositorio oficial de Ubuntu/Docker.
3. Elegir el modelo de acceso sin asumir que añadir la cuenta al grupo `docker` es inocuo.
4. Después de Docker, ejecutar las seis pruebas de configuración Compose y registrar resultados.
5. No desplegar servicios, no consumir APIs externas pagas y no crear recursos AWS sin autorización separada.

## 17. Referencias a evidencias reproducibles

- Informe privado original: `~/workspace/private/reports/INF-03.0-REPORT.md` (fuera de Git, no modificado).
- Este informe sanitizado: `reports/infrastructure/INF-03.0-REPORT.md`.
- Estado resumido: `reports/LATEST.md`.
- Protocolo permanente: `AGENTS.md`, sección **Protocolo de colaboración con ChatGPT**.
- Fuentes de documentación del proyecto: `README.md`, `PROJECT_STATUS.md`, `docs/development/TOOLCHAIN.md`, `docs/development/VNRT_SETUP.md`, `docs/development/ENVIRONMENT_MIGRATION.md`, `docs/development/SECRET_MANAGEMENT.md`, `docs/development/REMOTE_WORKFLOW.md`, `docs/architecture/`, `docs/adr/` y `docs/audit/`.
- Control de publicación: `scripts/check_publication_safety.py` (disponible en el worktree de desarrollo; su función `check()` se ejecutó contra el worktree `reports/progress`).
- Base remota autorizada de esta rama: `origin/main`, commit `dce533369bfa7ecacdafedbe15c08fed2c401bc647ce8e93e2e7cc91556887c5`.
- La rama de desarrollo `docs/vnrt-migration` no fue publicada, fusionada ni reescrita.
