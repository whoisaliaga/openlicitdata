# Estado más reciente

| Campo | Valor |
|---|---|
| Última fase ejecutada | INF-03.2 — configuración segura de infraestructura |
| Estado de la fase | COMPLETADA estáticamente; no desplegada; INF-04.1 no iniciada |
| Fecha | 2026-12-30 (UTC) |
| Rama | `reports/progress` |
| Informe | [INF-03.2-REPORT.md](infrastructure/INF-03.2-REPORT.md) |

## Resumen de resultados

- **VERIFIED:** configuración Compose piloto para PostgreSQL 16, MinIO y Redis en `infrastructure/compose/compose.yaml`; red `data_internal` interna; cero puertos publicados; `compose.admin.yaml` opcional solo en `127.0.0.1`.
- **VERIFIED:** secretos internos generados fuera de Git en `~/workspace/private/credentials/infra-pilot/` (700/600) y env privado `infra-pilot.env` (600); ningún valor en el repositorio.
- **VERIFIED:** límites propuestos: PostgreSQL 1 GiB/1,5 CPU, MinIO 512 MiB/0,5 CPU, Redis 128 MiB/0,25 CPU; son límites configurados, no mediciones.
- **VERIFIED:** `docker compose config --quiet` base y override pasar con secretos sintéticos; YAML válido; controles del monorepo y publication safety OK.
- **VERIFIED:** `pdftotext` wrapper y `/usr/bin/pdftotext` (24.02.0) produjeron salida idéntica en PDF sintético; se referencia `/usr/bin/pdftotext` + `/usr/bin/pdfinfo` y se conserva el wrapper.
- **VERIFIED:** Node 22.24.0 en OpenLicitData; wrapper de Gentle Shell con Node 24.24.0; sesión actual conserva Node 26 hasta reiniciar.

## Bloqueos

- **Resuelto (2026-12-30):** acceso operativo a Docker mediante grupo `docker`, autorizado por el investigador para esta VM dedicada y validado sin `sudo` (`id` con `987(docker)`, `docker version` 29.10.2, `docker compose version` v5.8.1, `config --quiet` exit 0, sin contenedores/redes/volúmenes de datos). No se modificaron `sudoers`, `NOPASSWD` ni el socket.
- **De fase:** INF-04.1 no iniciada; requiere revisión de ChatGPT y autorización.
- **No bloqueante:** digest de MinIO pendiente; `_FILE`/healthchecks reales y backup/restauración no ejecutados; no se desplegaron servicios.

## Siguiente actividad propuesta

Revisar INF-03.2 y decidir el modelo de acceso a Docker. Después autorizar INF-04.1 para desplegar únicamente los servicios de datos. **No iniciar INF-04.1 sin autorización.**
