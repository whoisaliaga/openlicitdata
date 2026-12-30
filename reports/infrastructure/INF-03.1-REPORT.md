# INF-03.1 — Instalación y validación de infraestructura base

## 1. Identificador de fase

**INF-03.1** — instalación y validación de la infraestructura base de VNRT.

**Estado:** COMPLETADA dentro del alcance autorizado. **INF-03.2 no iniciada.**

## 2. Fecha y hora

- Inicio de verificación previa: 2026-12-30T01:03:02Z.
- Cierre de verificación y publicación: 2026-12-30 (UTC).

## 3. Objetivo

Instalar y validar Docker Engine, Docker Compose, Docker Buildx y containerd; completar Poppler y Tesseract; establecer selección reproducible de Node.js; ejecutar las pruebas pendientes de configuración Compose y la suite offline del backend; y documentar y publicar resultados sanitizados.

## 4. Rama y commit inicial

- **OpenLicitData desarrollo:** rama `docs/vnrt-migration`, HEAD inicial `f33c284e2bf1b364bd69d0236f3299afb2858ce29e9cb1bedf9eb4a2ce141cc8`.
- **Informe de referencia:** rama `reports/progress`, commit inicial `17b5a0703bb01deee87de29da8124396c6ffdf8718bf6f56281461be80c37b6d`.
- **Data Research:** `master`, `04acc5f5aba44c975473c33d460f042f9b879279`, sin cambios.

## 5. Actividades realizadas

1. Verificación previa de HEAD, estado limpio de repositorios, recursos disponibles, permisos administrativos, paquetes instalados, UFW, Nginx, Ollama, puertos en escucha y posibles solapamientos con las redes predeterminadas de Docker.
2. Confirmación de que `sudo` no era no interactivo y presentación al investigador del bloque exacto de instalación para ejecución manual en terminal interactiva.
3. Instalación manual autorizada de Docker Engine, Compose, Buildx, containerd y paquetes documentales desde fuentes oficiales.
4. Verificación posterior de servicios, versiones, red, puertos, SSH y conservación de Nginx/Ollama.
5. Ejecución de la prueba mínima `hello-world` sin publicar puertos.
6. Configuración reproducible de Node mediante fnm y `.node-version` por proyecto.
7. Instalación y validación de Poppler/Tesseract, incluida una prueba OCR local con documento sintético.
8. Ejecución de las pruebas de configuración Compose y de la suite unitaria offline del backend con cobertura.
9. Actualización de documentación del proyecto y creación del informe privado y de la versión sanitizada.

## 6. Archivos creados o modificados

**Rama de desarrollo `docs/vnrt-migration` (commit local, no publicado):**

- `.node-version` (nuevo; `22.24.0`).
- `legacy/licitdata/frontend/.node-version` (nuevo; `22.24.0`).
- `AGENTS.md` (protocolo de colaboración con ChatGPT).
- `PROJECT_STATUS.md`.
- `CHANGELOG.md`.
- `project/BACKLOG.md`.
- `project/PHASE_PLAN.md`.
- `docs/development/TOOLCHAIN.md`.
- `docs/development/VNRT_SETUP.md`.

**Cambios locales de entorno (fuera de Git):**

- `~/workspace/tools/openlicitdata-env.sh` (hook fnm recursivo).
- `~/.local/bin/gentle-shell` (wrapper con Node 24.24.0).

**Rama de informes `reports/progress`:**

- `reports/infrastructure/INF-03.1-REPORT.md` (nuevo).
- `reports/LATEST.md` (actualizado).
- `reports/README.md` (actualizado).

**Sin cambios:** código funcional de la aplicación, locks, `package-lock.json`, Data Research, Nginx, Ollama, UFW y reglas de red institucionales.

## 7. Comandos relevantes, sanitizados

**Instalación ejecutada manualmente por el investigador:**

```bash
sudo apt-get update
sudo apt-get install -y ca-certificates curl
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

sudo apt-get update
sudo apt-get install -y \
  docker-ce docker-ce-cli containerd.io \
  docker-buildx-plugin docker-compose-plugin
sudo apt-get install -y \
  poppler-utils tesseract-ocr tesseract-ocr-spa tesseract-ocr-eng
sudo systemctl enable --now containerd docker
sudo docker info
sudo docker run --rm hello-world
```

**Verificación y pruebas ejecutadas por el agente (sin secretos):**

```bash
docker --version
docker compose version
docker buildx version
dpkg-query -W -f='${binary:Package}|${Version}\n' \
  docker-ce containerd.io docker-buildx-plugin docker-compose-plugin \
  poppler-utils tesseract-ocr tesseract-ocr-eng tesseract-ocr-spa
systemctl is-active containerd docker
tesseract --list-langs
pdftotext -v
pdfinfo -v

cd ~/workspace/openlicitdata/legacy/licitdata/backend
uv run --no-sync pytest tests/test_check_compose_configuracion.py -ra
uv run --no-sync pytest -o addopts='-m "not integration"' \
  --cov=licitdata --cov-report=term --cov-fail-under=78 -q
```

Las pruebas Compose usaron variables sintéticas; no se generaron credenciales reales ni se mostraron renders con secretos.

## 8. Resultados verificados

### 8.1 Docker y contenedores

- **VERIFIED:** Docker Engine `29.10.2` (build `57d3ebd`).
- **VERIFIED:** Docker Compose `v5.8.1`.
- **VERIFIED:** Docker Buildx `v0.39.1`.
- **VERIFIED:** containerd `2.4.3`.
- **VERIFIED:** servicios `containerd` y `docker` activos y en ejecución.
- **VERIFIED:** repositorio APT oficial configurado en `/etc/apt/sources.list.d/docker.sources`; clave en `/etc/apt/keyrings/docker.asc`.
- **VERIFIED:** `ubuntu` no fue agregado al grupo `docker`; `docker info` directo como `ubuntu` falla por permisos sobre el socket. El investigador ejecutó `sudo docker info` y `sudo docker run --rm hello-world` en el bloque manual.
- **VERIFIED (journal):** el daemon registró la descarga de `hello-world:latest` y la eliminación de la tarea; el contenedor fue eliminado y no se publicaron puertos.
- **VERIFIED:** interfaz `docker0` creada; rutas existentes sin solapamiento con las subredes predeterminadas comprobadas.
- **NOT_VERIFIED:** el agente no capturó la salida literal de `hello-world` ni listados privilegiados de imágenes/redes/volúmenes; el daemon confirma la ejecución y eliminación.

### 8.2 Red y servicios existentes

- **VERIFIED:** UFW permanece activo; firewalld inactivo.
- **VERIFIED:** Nginx y Ollama permanecen activos y sin modificaciones.
- **VERIFIED:** SSH continúa escuchando en el puerto 22; conectividad preservada.
- **VERIFIED:** ningún puerto candidato de aplicación (`80`, `443`, `3000`, `3001`, `5432`, `6379`, `8000`, `8080`, `9000`, `9001`, `9090`, `3100`, `4317`, `4318`) quedó en escucha.
- **VERIFIED:** no se modificaron reglas de firewall, VPN ni configuración institucional.

### 8.3 Herramientas documentales

- **VERIFIED:** poppler-utils `24.02.0-1ubuntu9.11`; `pdfinfo 24.02.0` del sistema disponible en `/usr/bin`.
- **PARTIAL:** `pdftotext` sigue resolviéndose al wrapper previo `~/.local/bin/pdftotext` (24.02.0); se conservó por no eliminar herramientas funcionales sin autorización.
- **VERIFIED:** Tesseract `5.3.4`; idiomas disponibles `eng`, `osd`, `spa`.
- **VERIFIED:** OCR local con imagen sintética que contiene `OpenLicitData 031`; salida reconocida correctamente con `-l spa+eng --psm 7`.
- **VERIFIED:** la prueba usó archivo temporal sintético; no se usaron datos privados, documentos de contratación ni APIs externas.

### 8.4 Node.js reproducible

- **VERIFIED:** `.node-version` en raíz y en `legacy/licitdata/frontend` fija `22.24.0`.
- **VERIFIED:** `fnm default` apunta a `24.24.0`.
- **VERIFIED:** `~/workspace/tools/openlicitdata-env.sh` activa fnm con `--use-on-cd --version-file-strategy recursive`.
- **VERIFIED:** en subshell dentro de OpenLicitData: Node `v22.24.0`, npm `10.9.9`; fuera del proyecto: Node `v24.24.0`, npm `11.21.3`.
- **VERIFIED:** wrapper `~/.local/bin/gentle-shell` ejecuta Gentle Shell con Node 24.24.0 y respondió `gentle-shell 5.4.0` / `pi 1.12.0`.
- **VERIFIED:** Node 26.15.1 original en `~/.local/bin/node` y Node 18.19.1 del sistema permanecen sin cambios. El proceso Gentle Shell ya abierto al momento de configurar conserva Node 26 hasta reiniciarse.
- **VERIFIED:** `package-lock.json` sin cambios.

### 8.5 Repositorios y documentación

- **VERIFIED:** OpenLicitData `docs/vnrt-migration` limpio tras el commit local `7540ca8`.
- **VERIFIED:** `reports/progress` parte de `origin/main` y solo incorpora informes sanitizados; la rama de desarrollo no se publicó ni se fusionó.
- **VERIFIED:** Data Research permanece limpio en `04acc5f5aba44c975473c33d460f042f9b879279`.
- **VERIFIED:** `AGENTS.md` de la rama de desarrollo contiene la sección **Protocolo de colaboración con ChatGPT**.

## 9. Resultados de pruebas

| Control | Resultado | Clasificación |
|---|---|---|
| `test_check_compose_configuracion.py` | **56 passed**, 2 warnings, exit 0; 1,32 s | VERIFIED |
| Suite unitaria offline backend | **640 passed, 417 deselected**, 2 warnings, exit 0; 27,41 s | VERIFIED |
| Cobertura backend | **78,03 %**; umbral 78 % alcanzado | VERIFIED |
| `check_workspace.py` | `Workspace structure OK (28 required files)` | VERIFIED |
| `unittest` monorepo | 5 pruebas OK | VERIFIED |
| `check_publication_safety.py` | 740 archivos de texto; sin hallazgos | VERIFIED |
| `git diff --check` | exit 0 | VERIFIED |
| OCR sintético | `OpenLicitData OCR 031` reconocido | VERIFIED |
| Integración/E2E | No ejecutados | NOT_VERIFIED |
| `docker info`/listados directos sin `sudo` | Bloqueados por permisos de socket | PARTIAL |

## 10. Métricas obtenidas

- Recursos al inicio: 15 GiB RAM (14 GiB disponibles), 8 GiB swap sin uso, 296 GiB ext4 con 265 GiB libres.
- Recursos al cierre de validación: 15 GiB RAM (14 GiB disponibles), swap sin uso, 296 GiB ext4 con **264 GiB libres** (~1 GiB adicional consumido por instalación).
- Duración de pruebas: Compose 1,32 s; suite backend 27,41 s.
- Cobertura backend: 7 027 sentencias, 1 544 descubiertas, 78,03 %.
- Servicios de aplicación desplegados: **0**. Contenedores permanentes: **0**. Solo `hello-world` descargado y eliminado.

## 11. Decisiones técnicas

- Usar el repositorio APT oficial de Docker para Ubuntu Noble y no `docker.io` de la distribución.
- No agregar automáticamente `ubuntu` al grupo `docker`; las operaciones que requieren daemon permanecen privilegiadas hasta decisión separada.
- Mantener `hello-world` como única prueba de contenedor y no desplegar servicios de aplicación en INF-03.1.
- Conservar el wrapper previo de `pdftotext` y el wrapper de `pdfinfo` del sistema sin eliminar herramientas funcionales.
- Usar `.node-version` y fnm para selección por proyecto; wrapper de Gentle Shell con Node 24.24.0; no modificar Node del sistema ni Node 26.
- No iniciar INF-03.2 hasta revisión de ChatGPT y autorización del investigador.

## 12. Riesgos

| Riesgo | Clasificación |
|---|---|
| Socket Docker pertenece a `root:docker`; automatizaciones futuras sin `sudo` no pueden usar daemon | VERIFIED / PARTIAL |
| Agregar el usuario al grupo `docker` equivale a privilegios de root; debe ser decisión explícita | PROPOSED |
| Docker puede insertar reglas de iptables que no sigan automáticamente UFW al publicar puertos | PROPOSED; sin puertos publicados en esta fase |
| El proceso Gentle Shell actual no adopta Node 24 hasta reiniciar | VERIFIED; próximo reinicio |
| `pdftotext` usa wrapper de usuario y `pdfinfo` usa binario del sistema; posibles diferencias de versión | PARTIAL |
| Imagen `hello-world` permanece en caché local; no afecta red ni servicios | VERIFIED |
| No se ejecutaron integración/E2E; los servicios de datos aún no están desplegados | NOT_VERIFIED |

## 13. Bloqueos

- **Parcial operativo:** `docker info`, `docker images`, `docker network ls`, `docker volume ls` y `docker run` como `ubuntu` requieren `sudo` o una decisión de acceso al socket; no se modificó `sudoers` ni la pertenencia al grupo `docker`.
- **No bloqueante:** no se capturó la salida literal del bloque manual `hello-world`; el journal del daemon confirma descarga y eliminación.
- **Pendiente de fase futura:** INF-03.2 no autorizada.

## 14. Actividades pendientes

1. Revisión de este informe por ChatGPT y autorización explícita para INF-03.2.
2. Decidir si las operaciones automatizadas de Docker usarán `sudo`, grupo `docker` o Docker rootless.
3. Reiniciar Gentle Shell en una sesión nueva para adoptar Node 24.24.0 conforme al wrapper.
4. Considerar unificación o decisión sobre `pdftotext` wrapper frente a `/usr/bin/pdftotext`.
5. Ejecutar integración/E2E y despliegue de servicios de datos solo tras autorización de fase siguiente.

## 15. Criterios de aceptación

- **VERIFIED:** Docker Engine, Compose, Buildx y containerd instalados y servicios activos.
- **VERIFIED:** prueba `hello-world` ejecutada sin publicar puertos; imagen retirada y tarea eliminada.
- **VERIFIED:** SSH preservado, sin nuevos puertos de aplicación, UFW sin cambios, Nginx/Ollama intactos.
- **VERIFIED:** Poppler/Tesseract disponibles y OCR sintético validado.
- **VERIFIED:** Node 22 seleccionado en OpenLicitData y Node 24 para Gentle Shell; Node 26 y sistema preservados.
- **VERIFIED:** seis pruebas pendientes (56 casos del archivo) y suite offline aprobadas; cobertura 78,03 %.
- **VERIFIED:** informe sanitizado preparado y rama de desarrollo mantenida sin publicar.
- **NOT_VERIFIED:** salida literal de `hello-world` no capturada por el agente; evidencia del daemon disponible.

## 16. Próximos pasos propuestos

1. Publicar la actualización de `reports/progress` y verificar SHA remoto.
2. Revisar INF-03.1 en GitHub antes de autorizar INF-03.2.
3. En INF-03.2, decidir modelo de acceso a Docker y desplegar únicamente los servicios de datos autorizados.
4. No crear credenciales reales, no consumir APIs externas y no modificar Nginx/Ollama sin autorización específica.

## 17. Referencias a evidencias reproducibles

- Informe privado: `~/workspace/private/reports/INF-03.1-REPORT.md` (fuera de Git).
- Versión sanitizada: `reports/infrastructure/INF-03.1-REPORT.md`.
- Estado resumido: `reports/LATEST.md`.
- Commit local de desarrollo: `7540ca8414055aa4c664071029cd0f1f7bf1019fdaed438147b6adb3fbe0f782` (`docs/vnrt-migration`, no publicado).
- Base de informes: `reports/progress` desde `origin/main` (`dce5333`), con INF-03.0 en `17b5a07`.
- Documentación actualizada: `PROJECT_STATUS.md`, `CHANGELOG.md`, `project/BACKLOG.md`, `project/PHASE_PLAN.md`, `docs/development/TOOLCHAIN.md`, `docs/development/VNRT_SETUP.md`, `AGENTS.md`.
- Controles: `scripts/check_workspace.py`, `scripts/check_publication_safety.py`, `git diff --check`.
