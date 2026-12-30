# INF-03.2 — Configuración segura de infraestructura

## 1. Identificador de fase

**INF-03.2** — preparación y validación estática de la configuración segura de infraestructura piloto.

**Estado:** COMPLETADA dentro del alcance autorizado. **No desplegada. INF-04.1 no iniciada.**

## 2. Fecha y hora

Ejecución y verificación: **2026-12-30 (UTC)**.

## 3. Objetivo

Resolver o documentar el modelo de acceso operativo a Docker, establecer la gestión segura de secretos, preparar redes privadas, persistencia, límites de recursos, configuración Compose piloto de PostgreSQL/MinIO/Redis y procedimientos de backup/restauración, con validación estática y publicación sanitizada.

## 4. Rama y commit inicial

- **OpenLicitData desarrollo:** rama `docs/vnrt-migration`, HEAD inicial `7540ca8414055aa4c664071029cd0f1f7bf1019fdaed438147b6adb3fbe0f782`.
- **Informes:** rama `reports/progress`, base inmediata `180d8090a137e7706c08653cb968cfd7e72e3f10e444dcf77ebb170faf3f5894`.
- **Data Research:** `master`, `04acc5f5aba44c975473c33d460f042f9b879279`, sin cambios.

## 5. Actividades realizadas

1. Verificación de estado de repositorios, Node 22 para OpenLicitData, wrapper de Gentle Shell con Node 24, acceso Docker y recursos disponibles.
2. Lectura de ADR relevantes y documentos de arquitectura; confirmación de que ADR-003 a ADR-012 continúan **PROPOSED**.
3. Comparación de `pdftotext` del wrapper de usuario frente a `/usr/bin/pdftotext` con un PDF sintético.
4. Generación local de secretos internos en el directorio privado con permisos restrictivos, sin mostrar valores.
5. Diseño de redes privadas, persistencia, límites de recursos, healthchecks, rotación de logs y políticas de reinicio.
6. Creación de `infrastructure/compose/compose.yaml`, `compose.admin.yaml`, plantillas y documentación de backup/restauración.
7. Validación estática de YAML, `docker compose config --quiet`, política de puertos, red interna, secretos, límites y controles del monorepo.
8. Actualización de documentación y creación de informes privado y sanitizado.

## 6. Archivos creados o modificados

**Rama `docs/vnrt-migration` (commit local, no publicado):**

- `infrastructure/compose/compose.yaml` (nuevo).
- `infrastructure/compose/compose.admin.yaml` (nuevo).
- `infrastructure/compose/README.md` (nuevo).
- `infrastructure/compose/infra.env.example` (nuevo).
- `infrastructure/compose/secrets.example/README.md` (nuevo).
- `infrastructure/compose/secrets.example/redis.conf.example` (nuevo).
- `docs/development/SECRET_MANAGEMENT.md`.
- `docs/development/VNRT_SETUP.md`.
- `docs/development/TOOLCHAIN.md`.
- `docs/architecture/SECURITY_ARCHITECTURE.md`.
- `docs/architecture/RESOURCE_REQUIREMENTS.md`.
- `PROJECT_STATUS.md`, `CHANGELOG.md`, `project/BACKLOG.md`, `project/PHASE_PLAN.md`.

**Rama `reports/progress`:**

- `reports/infrastructure/INF-03.2-REPORT.md` (nuevo).
- `reports/LATEST.md`.
- `reports/README.md`.

**Fuera de Git:**

- `~/workspace/private/credentials/infra-pilot/` (directorio `700`).
- `~/workspace/private/credentials/infra-pilot.env` (`600`).
- `~/workspace/private/reports/INF-03.2-REPORT.md` (`600`).

**Sin cambios:** código funcional, locks, Data Research, redes Docker existentes, UFW, Nginx, Ollama, socket Docker y pertenencia de grupos.

## 7. Comandos relevantes, sanitizados

```bash
# Verificación de acceso y estado
id
docker --version
docker compose version
docker buildx version
docker info

# Comparación de pdftotext con PDF sintético en /tmp
~/.local/bin/pdftotext -enc UTF-8 synthetic.pdf wrapper.txt
/usr/bin/pdftotext -enc UTF-8 synthetic.pdf system.txt
cmp -s wrapper.txt system.txt

# Validación estática con secretos sintéticos temporales
python3 - <<'PY'
import yaml
for p in ('infrastructure/compose/compose.yaml',
          'infrastructure/compose/compose.admin.yaml'):
    yaml.safe_load(open(p))
PY
docker compose --env-file /tmp/infra.env \
  -f infrastructure/compose/compose.yaml config --quiet
docker compose --env-file /tmp/infra.env \
  -f infrastructure/compose/compose.yaml \
  -f infrastructure/compose/compose.admin.yaml config --quiet

# Configuración real solo con --quiet, sin imprimir contenido
docker compose --env-file ~/workspace/private/credentials/infra-pilot.env \
  -f infrastructure/compose/compose.yaml config --quiet

# Controles del monorepo
python3 scripts/check_workspace.py
python3 -m unittest discover -s tests -v
python3 scripts/check_publication_safety.py
git diff --check
```

No se ejecutó `docker compose up`, no se descargaron imágenes adicionales y no se imprimió la configuración renderizada.

## 8. Resultados verificados

### 8.1 Acceso a Docker

- **VERIFIED:** `ubuntu` no pertenece al grupo `docker`; socket `root:docker`; `docker info` directo falla por permisos.
- **VERIFIED:** Docker Engine 29.10.2, Compose v5.8.1 y Buildx v0.39.1 disponibles.
- **PROPOSED / BLOQUEADO (resuelto el 2026-12-30):** el modelo de acceso operativo quedó pendiente de decisión explícita en esta fase: `sudo` interactivo, grupo `docker` (requiere autorización institucional y del investigador; no se ejecutó `usermod`) o rootless. No se modificaron `sudoers`, `NOPASSWD`, socket ni grupos. **Actualización:** el investigador autorizó el grupo `docker` y lo validó; ver §19.

### 8.2 Node y Poppler

- **VERIFIED:** Node `v22.24.0` / npm `10.9.9` se selecciona dentro de OpenLicitData mediante `.node-version` y `~/workspace/tools/openlicitdata-env.sh`.
- **VERIFIED:** wrapper `~/.local/bin/gentle-shell` apunta a Node `24.24.0`; Gentle Shell `5.4.0` / Pi `1.12.0` responde con el wrapper. La sesión actual ya abierta conserva Node 26 hasta reiniciar.
- **VERIFIED:** `~/.local/bin/pdftotext` y `/usr/bin/pdftotext` son ambos versión `24.02.0`; ambos extrajeron `OpenLicitData PDF 032` desde un PDF sintético con salida idéntica.
- **DECIDIDO:** para documentación y automatización reproducible del piloto se referencia `/usr/bin/pdftotext` junto con `/usr/bin/pdfinfo`; el wrapper previo se conserva sin eliminar.

### 8.3 Secretos

- **VERIFIED:** creado `~/workspace/private/credentials/infra-pilot/` con modo `700`; archivos con modo `600`; env privado `infra-pilot.env` con modo `600`.
- **VERIFIED:** se generaron secretos internos para PostgreSQL (admin, app, exporter), MinIO (root y app), Redis, JWT y `SECRETS_KEY`; `redis.conf` contiene `requirepass` y política efímera. Los valores no se mostraron ni se versionaron.
- **VERIFIED:** no se generaron credenciales de proveedores externos ni de Grafana.
- **VERIFIED:** el directorio contiene 11 archivos (10 secretos/archivos auxiliares y `redis.conf`), todos fuera de Git.

### 8.4 Redes y configuración Compose

- **VERIFIED:** servicios definidos exclusivamente: `postgres`, `minio`, `redis`.
- **VERIFIED:** `data_internal` es `internal: true`; subred configurable con valor propuesto `172.30.0.0/24`, sin solapamiento detectado con rutas observadas en VNRT; verificar antes de cualquier despliegue.
- **VERIFIED:** `compose.yaml` no publica ningún puerto; `compose.admin.yaml` es un override opcional con cuatro puertos únicamente en `127.0.0.1`.
- **VERIFIED:** imágenes: PostgreSQL y Redis fijadas por digest; MinIO con etiqueta explícita `RELEASE.2025-10-15T17-29-55Z`, sin `latest`; digest de MinIO pendiente de resolver antes de desplegar.
- **VERIFIED:** healthchecks para PostgreSQL, MinIO y Redis; `restart: unless-stopped`; rotación `json-file` de 10 MB × 3; `security_opt: no-new-privileges:true`.
- **VERIFIED:** límites configurados: PostgreSQL 1024 MiB / 1,5 CPU; MinIO 512 MiB / 0,5 CPU; Redis 128 MiB / 0,25 CPU. Son límites, no reservas ni mediciones.
- **VERIFIED:** Redis usa `tmpfs` y sin AOF/RDB; PostgreSQL y MinIO usan volúmenes nombrados. No se crearon volúmenes, redes, bases ni contenedores.

### 8.5 UFW y servicios existentes

- **VERIFIED:** no se modificaron UFW, VPN, DNS, Nginx ni Ollama. Se documenta que Docker puede insertar reglas de iptables no gobernadas automáticamente por UFW al publicar puertos; por eso no se publica ningún servicio de datos por defecto.
- **VERIFIED:** la configuración admin opcional está limitada a loopback y requiere autorización.

## 9. Resultados de pruebas

| Control | Resultado | Clasificación |
|---|---|---|
| Sintaxis YAML | `compose.yaml` y `compose.admin.yaml` parsean correctamente | VERIFIED |
| `docker compose config --quiet` base | exit 0 con secretos sintéticos | VERIFIED |
| `config --quiet` base + admin | exit 0 con secretos sintéticos | VERIFIED |
| `config --quiet` base con env privado | exit 0; sin salida de secretos | VERIFIED |
| Política de puertos | 0 puertos publicados en base; 4 en override, todos `127.0.0.1` | VERIFIED |
| Alcance de servicios | exactamente PostgreSQL, MinIO y Redis | VERIFIED |
| Red interna | `data_internal: internal=true` | VERIFIED |
| Límites y logging | 1024/512/128 MiB; 1,5/0,5/0,25 CPU; logs `json-file` | VERIFIED |
| `check_workspace.py` | 28 archivos OK | VERIFIED |
| `unittest` monorepo | 5 pruebas OK | VERIFIED |
| `check_publication_safety.py` | 748 archivos de texto; sin hallazgos | VERIFIED |
| `git diff --check` | exit 0 | VERIFIED |
| `docker compose up` / healthchecks reales | No ejecutados; prohibido en INF-03.2 | NOT_VERIFIED |
| Backup/restauración real | No ejecutado; procedimiento documentado | NOT_VERIFIED |

## 10. Métricas obtenidas

- Recursos disponibles al inicio: 15 GiB RAM (14 GiB disponibles), 8 GiB swap sin uso, 264 GiB libres.
- Límites configurados del piloto: **1 664 MiB RAM** y **2,25 CPU** en total.
- Puertos publicados por defecto: **0**.
- Puertos del override administrativo: **4**, todos en loopback.
- Secretos privados generados: **11 archivos**; ninguno en Git.
- Duración de validaciones estáticas: inferior a 2 s; no se registraron métricas de consumo real de contenedores porque no se desplegaron.

## 11. Decisiones técnicas

- Mantener `sudo` interactivo como opción por defecto; recomendar grupo `docker` solo para VM dedicada con autorización explícita de investigador e institución; documentar rootless como alternativa.
- No publicar servicios de datos por defecto; el override administrativo solo usa loopback.
- Usar secretos por archivo en `~/workspace/private/credentials/infra-pilot/` en lugar de valores en Compose o Git.
- Reconocer las limitaciones de Compose Secrets fuera de Swarm: sin cifrado en reposo, KMS ni rotación automática.
- Elegir volúmenes nombrados para PostgreSQL y MinIO; Redis efímero (`tmpfs`, sin persistencia) conforme a su papel de caché/cuotas.
- Fijar PostgreSQL y Redis por digest; MinIO por etiqueta explícita con digest pendiente.
- Mantener `/usr/bin/pdftotext` + `/usr/bin/pdfinfo` como referencia reproducible; preservar wrapper existente.
- No marcar ADR-003 a ADR-012 como ACCEPTED.

## 12. Riesgos

| Riesgo | Clasificación |
|---|---|
| Acceso al socket Docker sin `sudo` no habilitado; automatizaciones requieren decisión de acceso | VERIFIED / BLOQUEADO |
| Grupo `docker` equivale a privilegios de root | PROPOSED |
| Docker puede modificar iptables y no seguir automáticamente UFW al publicar puertos | PROPOSED; mitigado por cero puertos base |
| Compose Secrets fuera de Swarm no cifra en reposo ni rota automáticamente | DOCUMENTED |
| MinIO sin digest fijado | PARTIAL; resolver antes de desplegar |
| Subred propuesta `172.30.0.0/24` debe revalidarse antes de crear red | PARTIAL |
| La sesión Gentle Shell actual no adopta Node 24 hasta reiniciar | VERIFIED |
| Redis no persiste datos; su pérdida debe ser tolerada por diseño | VERIFIED |
| Backups/restauración no ensayados todavía | NOT_VERIFIED |

## 13. Bloqueos

- **Resuelto (2026-12-30):** modelo de acceso operativo a Docker: grupo `docker` autorizado por el investigador y validado sin `sudo`; ver §19.
- **Bloqueo de fase:** INF-04.1 no autorizada.
- **No bloqueante:** backup/restauración y healthchecks reales quedan para el despliegue autorizado.
- **No bloqueante:** digest de MinIO y verificación de soporte `_FILE` en la imagen fijada.

## 14. Actividades pendientes

1. Revisión de INF-03.2 por ChatGPT.
2. Decisión del investigador sobre acceso a Docker (`sudo`, grupo `docker` o rootless).
3. Autorización de INF-04.1 para desplegar únicamente los servicios de datos.
4. Resolver digest de MinIO y verificar `_FILE`/healthcheck en la imagen real.
5. Ensayar backup/restauración en proyecto/volumen aislado y medir consumo real.
6. Reiniciar Gentle Shell en una sesión nueva para adoptar Node 24.24.0.

## 15. Criterios de aceptación

- **VERIFIED:** configuración Compose piloto preparada para PostgreSQL 16, MinIO y Redis, con versiones explícitas, healthchecks, límites, redes privadas, persistencia, secretos, rotación de logs y reinicio justificado.
- **VERIFIED:** secretos internos protegidos (`700/600`) y excluidos de Git.
- **VERIFIED:** validaciones estáticas superadas con credenciales sintéticas; sin `compose up`, sin redes/volúmenes/bases y sin imágenes adicionales.
- **VERIFIED:** `compose.admin.yaml` limitado a loopback; base sin puertos públicos.
- **PARTIAL:** modelo de acceso a Docker documentado con bloqueo pendiente de decisión; MinIO sin digest; backup/restauración no ensayados.
- **VERIFIED:** documentación e informes creados y listos para publicación en `reports/progress`.

## 16. Próximos pasos propuestos

1. Publicar la actualización de `reports/progress` y verificar SHA remoto.
2. Revisar INF-03.2 en GitHub.
3. Modelo de acceso a Docker ya decidido (grupo `docker`, validado el 2026-12-30); autorizar INF-04.1 por separado tras la revisión.
4. No desplegar servicios, no consumir APIs externas y no modificar Nginx/Ollama sin autorización específica.

## 17. Referencias a evidencias reproducibles

- Informe privado: `~/workspace/private/reports/INF-03.2-REPORT.md` (fuera de Git).
- Versión sanitizada: `reports/infrastructure/INF-03.2-REPORT.md`.
- Estado resumido: `reports/LATEST.md`.
- Configuración: `infrastructure/compose/compose.yaml`, `compose.admin.yaml`, `README.md`, `infra.env.example`, `secrets.example/`.
- Commit local de desarrollo: `7fdc2e46fcb0524cb7a4f2e315c0b185d01c4972440d818f3390f3f76b3b278c` (`docs/vnrt-migration`, no publicado).
- Base de informes: `reports/progress`, con INF-03.1 en `180d8090a137e7706c08653cb968cfd7e72e3f10e444dcf77ebb170faf3f5894`.
- Documentación: `docs/development/SECRET_MANAGEMENT.md`, `docs/development/VNRT_SETUP.md`, `docs/development/TOOLCHAIN.md`, `docs/architecture/SECURITY_ARCHITECTURE.md`, `docs/architecture/RESOURCE_REQUIREMENTS.md`.
- Controles: `scripts/check_workspace.py`, `scripts/check_publication_safety.py`, `git diff --check`.

## 19. Actualización (2026-12-30): acceso a Docker resuelto

- **Decisión:** el investigador autorizó el modelo de grupo `docker` para esta VM dedicada y ejecutó manualmente `sudo usermod -aG docker "$(id -un)"`; después reabrió la sesión SSH y Gentle Shell.
- **VERIFIED (sin `sudo`):** `id` incluye `987(docker)`; `docker version` servidor 29.10.2; `docker compose version` v5.8.1; `docker info` con driver `overlayfs`, cgroup `systemd`, raíz `/var/lib/docker` y `0` contenedores; `docker ps -a` vacío; `docker image ls` solo `hello-world:latest`; `docker network ls` solo `bridge`, `host`, `none`; `docker volume ls` vacío.
- **VERIFIED:** `docker compose --env-file ~/workspace/private/credentials/infra-pilot.env -f infrastructure/compose/compose.yaml config --quiet` y el mismo comando con `compose.admin.yaml`: exit 0; servicios `postgres`, `redis`, `minio`.
- **Riesgo aceptado:** el grupo `docker` equivale a privilegios de root sobre el host; queda documentado en `docs/architecture/SECURITY_ARCHITECTURE.md`.
- **Límites intactos:** no se ejecutó `docker compose up`; no se crearon redes, volúmenes, bases ni contenedores de datos; no se modificaron `sudoers`, `NOPASSWD`, el socket, UFW, Nginx ni Ollama, y no se publicaron puertos.
- **Estado:** el bloqueo de acceso a Docker queda resuelto. Siguen pendientes la revisión de ChatGPT, la autorización explícita de INF-04.1, el digest de MinIO, el ensayo de backup/restauración y las métricas reales de consumo.
