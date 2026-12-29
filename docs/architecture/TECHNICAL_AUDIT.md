# Auditoría técnica integral — OpenLicitData

Fecha: 2026-12-29  
Estado: **PROPOSED — auditoría técnica, no implementación de la nueva arquitectura**

Material auditado:
- `legacy/licitdata/` — repositorio previo LicitData importado (624 archivos, 621 rastreados; ver `legacy/README.md`).
- `research-repo` — repositorio independiente de adquisición de datos Fase 0.1–0.3, rama `master`, commit `04acc5f5aba44c975473c33d460f042f9b879279`, 13 commits, 1 424 archivos rastreados. Se referencia como `research-repo:<ruta>`; su manifiesto privado de hashes está fuera de Git.
- Documentos de tesis previos — manuscrito privado, revisado solo en modo lectura y no publicado.

No se modificó `research-repo`. No se ejecutaron pruebas externas, no se levantó infraestructura, no se descargaron modelos y no se ejecutó inferencia pagada.

## 0. Veredicto ejecutivo

1. **Backend previo (`legacy/licitdata/backend`)**: es un monolito modular coherente, con separación por capas y fronteras claras, sin ciclos de importación a nivel de archivo. La lógica de identidad, auditoría, errores, cifrado, CSV seguro, cuotas y validación de IA es reutilizable. El modelo de datos y los casos de uso están fuertemente acoplados a Colombia/SECOP II y a Bogotá; requieren refactor para cuatro países.
2. **Frontend previo (`legacy/licitdata/frontend`)**: SPA React 19 + Vite + TypeScript estricto, bien organizada por features, con TanStack Query, autenticación por access token en memoria + refresh cookie y pruebas Playwright/axe. Es reutilizable como interfaz web; para escritorio requiere resolver origen/CORS/cookies, enrutamiento embebido y diálogos de archivo. No se elige Tauri ni Electron en esta auditoría.
3. **Adquisición de datos**: `research-repo` debe ser la base del contrato multi-país, normalización OCDS, cliente HTTP con evidencia, verificación documental y streaming. El backend previo conserva capacidades únicas que `research-repo` no tiene: ingesta de oferentes (`hgi6-6wh3`), mapeo anual de archivos SECOP, extracción de texto/OCR, cola en base y upsert idempotente. Para SECOP II se recomienda **REFACTOR del conector de `research-repo` usando las capacidades CO del backend previo**, no reemplazar uno por otro sin pruebas de paridad.
4. **Procesamiento documental**: hay complemento claro entre ambos proyectos. El backend previo aporta extracción real (PDF, OCR, DOCX, XLSX, ZIP anidado); `research-repo` aporta validación por magic bytes, rechazo de HTML de error, hashing, streaming a disco, límites de expansión y auditoría de ZIP/RAR5 sin extraer.
5. **IA**: la infraestructura de proveedores, prompts versionados, validación Pydantic, citas verificadas, cuotas y métricas está implementada en el backend previo, pero con lista fija de cuatro proveedores, prompts redactados para Colombia y sin inferencia local, caché de respuestas ni evaluación de calidad automatizada.
6. **Datos y almacenamiento**: PostgreSQL está modelado para un solo país (`licitaciones.codigo_externo UNIQUE`, sin columna de país/fuente). Soportar CO/PY/UY/PE exige agregar país, fuente, OCID, clave compuesta, catálogos multi-país, zona horaria y moneda por fuente, además de adaptar búsqueda y retención.
7. **Infraestructura**: Dockerfiles e imágenes fijadas por digest, usuario no root en backend, límites de memoria, observabilidad completa con Prometheus/Grafana/Loki/Alloy y backup/restore ensayado. Es una arquitectura Compose de un solo host; no está distribuida entre nube privada y pública. Antes de reutilizarla hay que retirar configuración de entorno original y valores por defecto de desarrollo.
8. **Seguridad**: no se encontraron credenciales reales en archivos rastreados de ninguno de los dos proyectos. Sí hay valores por defecto de desarrollo, un dato societario hardcodeado, material documental tesis/sensibles fuera de Git y brechas de validación de descarga. El detalle de hallazgos sensibles está en el informe privado de seguridad (fuera de Git, no versionado).

## 1. Correcciones preliminares

### 1.1 Paraguay — estado OAuth corregido

- La aplicación **OpenLicitData ya fue registrada en DNCP** (corrección aportada por el propietario el 2026-12-29).
- **Las credenciales y el flujo OAuth todavía no fueron validados.** No se ejecutó el intercambio de token ni se realizaron llamadas autenticadas en esta auditoría.
- El material de `research-repo` sigue documentando: acceso anónimo limitado a 15 llamadas/minuto; token OAuth de 15 minutos; `Authorization` con el access token; el flujo documentado usa `customer key`, `customer secret` y `request token` → `POST /datos/api/v3/doc/oauth/token`.
- Evidencia del material: `research-repo:reports/phase3/Authentication_Requirements.md`; `research-repo:src/licitdata_research/connectors/paraguay/dncp_ocds.py` (encabezado y `_headers()`).
- No modifiqué `research-repo`.

### 1.2 Deficiencias del `.gitignore` de `research-repo`

Contenido actual (`research-repo:.gitignore`, 10 líneas):

```text
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.ruff_cache/
dist/
build/
*.egg-info/
*.log
env.local
```

Deficiencias identificadas:
- **Faltan reglas para credenciales**: `.env`, `.env.*` (salvo plantilla explícita si se decide), `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*service-account*.json`, `**/secrets/`, `**/credentials/`, `.netrc`, `.npmrc`.
- **Faltan archivos locales de datos y sistema**: `*.sqlite`, `*.sqlite3`, `*.db`, `.DS_Store`, `.coverage`, `.mypy_cache/`, `.ipynb_checkpoints/`, `playwright-report/`, `htmlcov/`.
- **El repositorio rastrea material pesado y sensible**: `samples/` (172 MB, 96 archivos descargados de entidades) y `evidence/` (125 MB de peticiones, respuestas crudas y metadatos). Ese material no debe migrarse al monorepo público sin revisión individual de datos personales y licencias.
- `README.md` indica `cp configs/env.example .env`, pero `configs/env.example` **no existe** en el árbol revisado.
- `env.local` está ignorado, pero `configs/env.example` o futuros `.env` no tienen una regla explícita. Si se crean credenciales reales sin corregir esto, Git las mostraría como no rastreadas y podrían filtrarse por un `git add -A`.
- El repositorio no tiene un hook/pre-commit de escaneo de secretos equivalente a `legacy/licitdata/scripts/verificar_secretos.py`.

Acción recomendada: corregir el `.gitignore` de `research-repo` y agregar un escáner de credenciales antes de crear o guardar credenciales reales. No se hizo por no tener autorización para modificar ese repositorio.

### 1.3 Inconsistencias entre configuración Fase 0.1 y resultados Fase 0.3

Las fuentes de verdad de cierre son los archivos de Fase 0.3 (`results/phase3/*`, `reports/phase3/*`). Los archivos de configuración y documentos de Fase 0.1 quedaron parcialmente desactualizados:

| Archivo y línea | Valor Fase 0.1 / inicial | Valor Fase 0.3 consolidado |
|---|---|---|
| `research-repo:configs/countries.yaml:35-37` | CO `api_document_urls: NOT_AVAILABLE`, `portal_download: BLOCKED` | CO documentos verificados vía `dmgg-8hin` y `community.secop.gov.co` (17/18 descargas válidas) |
| `research-repo:configs/countries.yaml:41` | CO licencia por dataset `NOT_VERIFIED` | CO metadatos CC BY-SA 4.0 VERIFIED; documentos `NOT_VERIFIED` |
| `research-repo:configs/countries.yaml:101-102` | UY `license: NOT_VERIFIED`, `documents.state: NOT_VERIFIED` | UY metadatos con Licencia de Datos Abiertos – Uruguay v0.1 VERIFIED; documentos VERIFIED (muestra) |
| `research-repo:configs/countries.yaml:184-187` | CL `ocds.state: NOT_AVAILABLE`, documentos `NOT_VERIFIED`, `license: NOT_VERIFIED` | CL OCDS anónimo VERIFIED (CC0); documentos BLOCKED por reCAPTCHA Enterprise |
| `research-repo:configs/sources.yaml:27,34` | CO licencia `NOT_VERIFIED`, `documents_available: NOT_AVAILABLE` | CO metadatos CC BY-SA 4.0, documentos verificados |
| `research-repo:configs/sources.yaml:54,74` | PY y UY `documents_available: PARTIAL` | PY y UY documentos verificados en muestra |
| `research-repo:configs/sources.yaml:133-134` | CL `ocds_available: false`, documentos `NOT_VERIFIED` | CL OCDS VERIFIED; documentos BLOCKED |
| `research-repo:docs/legal/legal_analysis.md:9-15` | CO/UY/CL licencias `NOT_VERIFIED`; sin matrices de licencias de documentos | Reemplazado por `results/phase3/licensing_matrix.csv` y `reports/phase3/Data_Licensing_Matrix.md` |
| `research-repo:docs/decisions/INDEX.md:13-18` | CO “BLOQUEADA (alcance documental)”, PY/UY documentos no verificados | Superado por la sección “Actualización Fase 0.3 (cierre)” en líneas 70–80 |
| `research-repo:docs/countries/paraguay.md:27,157` | “No se creó cuenta” / OAuth `NOT_VERIFIED` | OAuth sigue `NOT_VERIFIED`, pero ahora la aplicación OpenLicitData ya está registrada (dato del propietario) |
| `research-repo:docs/methodology.md:148` | CO sin URLs de documentos y documentos PY/UY/CL sin verificar | Superado por resultados Fase 0.3 |
| `research-repo:README.md` | Referencia `configs/env.example` | El archivo no existe en `configs/` |
| `research-repo:results/phase3/country_readiness.csv` vs `reports/phase3/ADR` inicial | Fase 0.1 marcaba CO bloqueado, PE aceptado, etc. | La matriz final marca CO/PY/UY/PE `READY_DOCUMENTS`; CL `READY_METADATA`; EC `BLOCKED` |

Consecuencia: no usar `configs/countries.yaml`, `configs/sources.yaml`, `docs/legal/legal_analysis.md` ni la tabla inicial de `docs/decisions/INDEX.md` como estado actual sin reconciliarlos con `results/phase3/`.

### 1.4 Reconciliación de métricas documentales

| Concepto | Valor | Fuente y explicación |
|---|---:|---|
| Referencias en inventario | **601** | `research-repo:results/phase3/document_inventory.csv`: CO 337, PY 222 (202 archivos + 20 páginas HTML de convocatoria), UY 9, PE 33 |
| Referencias de CO | **337** | 60 de Fase 0.2 + 277 de las 20 convocatorias activas de Fase 0.3 (`results/phase3/document_metrics.json`, `colombia_consolidation.json`) |
| Referencias de PY | **222** | 202 URLs de archivo + 20 páginas HTML; el informe aclara que las 20 HTML no son documentos |
| Filas de pruebas de descarga | **88** | `results/phase3/document_download_tests.csv`: 79 de Fase 0.2 + 9 de Fase 0.3; incluye 73 filas `document_file`, 11 `other`, 2 `landing_page_html` y 2 `download_error_html`; 84 URLs distintas y 83 claves país/procedimiento/documento |
| Intentos de descarga de archivo consolidados | **70** | Síntesis de Fase 0.3: CO 18, PY 18, UY 9, PE 25; excluye páginas HTML y filas que no son intentos de archivo |
| Descargas válidas / procesables | **66** | CO 17, PY 17, UY 9, PE 23. De 70 intentos: 2 RAR descargados no procesables directamente y 2 no descargados (1 sin respuesta, 1 incompleto por timeout) |
| Documentos con texto digital / requieren OCR | **35 / 21** | Sobre los 66 procesables |
| Volumen descargado | **112 934 168 bytes** | Suma de bytes descargados; CO 50 411 564, PY 16 245 402, UY 5 572 611, PE 40 704 591 |
| Cobertura documental | CO 100 %, PY 100 %, UY 45 %, PE 100 % | Procedimientos con documentos / procedimientos muestreados (20 en cada país) |
| Tasa de descarga | CO 94,4 %, PY 94,4 %, UY 100 %, PE 92,0 % | Descargas exitosas / intentos de descarga de archivo |

Aclaración importante: “referencia localizada”, “fila de prueba”, “intento de descarga”, “descarga válida” y “documento procesable” no son sinónimos. Los denominadores usados en la tabla son los de `reports/phase3/Final_Data_Acquisition_Report.md` y `Methodological_Audit.md`.

## 2. Auditoría del backend

### 2.1 Arquitectura y patrones

- Aplicación FastAPI en `legacy/licitdata/backend/src/licitdata/`, distribuida como `licitdata-backend` (Python ≥3.12, dependencias en `backend/pyproject.toml`).
- Monolito modular: 12 módulos de negocio en `backend/src/licitdata/modules/` (`analisis`, `auditoria`, `catalogos`, `configuracion_ia`, `documentos`, `ia`, `identidad`, `ingesta`, `licitaciones`, `notificaciones`, `ofertas`, `vigilancia`) y un paquete `shared/` de 1 737 líneas.
- Patrón de cuatro capas por módulo (`domain`, `application`, `infrastructure`, `api`) con puertos `Protocol` en `application/ports.py` y repositorios PostgreSQL en `infrastructure/`.
- Composición explícita sin framework de inyección: funciones `get_service`/`get_*` en routers, por ejemplo `modules/identidad/api/dependencies.py:28-38` y `modules/analisis/infrastructure/composicion.py`.
- `main.py:48-164` concentra `create_app`, CORS, `TrustedHostMiddleware`, métricas, auditoría y routers; 76 decoradores de ruta en los routers.

### 2.2 Separación de responsabilidades

- Dominio puro en `modules/*/domain/`, casos de uso en `application/`, SQL en `infrastructure/repository.py`, esquemas Pydantic en `api/schemas.py`.
- `shared/errors.py` define `AppError`, `NotFoundError`, `ServicioNoDisponible` y un envelope de error uniforme `{"error": {"code", "message", "details"}}`.
- `shared/db.py` encapsula `psycopg_pool.ConnectionPool` (perezoso, min/max configurables); `shared/storage.py` encapsula MinIO; `shared/ratelimit.py` implementa limitadores en memoria y Redis.

### 2.3 Acoplamiento y dependencias circulares

Análisis estático con `ast.parse` sobre los 181 archivos Python de `backend/src`:
- **Ciclos de importación a nivel de archivo: 0.**
- **Dependencias mutuas a nivel de paquete: 2**
  1. `modules.analisis -> modules.documentos` (`modules/analisis/application/extractor.py:17`) y `modules.documentos -> modules.analisis` (`modules/documentos/api/router.py:9`, importa `ExtractorTextos`).
  2. `modules.ia -> modules.configuracion_ia` (`modules/ia/infrastructure/analizador.py:7,57`) y `modules.configuracion_ia -> modules.ia` (`modules/configuracion_ia/application/service.py:12`, `CredencialesIA`).
- Acoplamientos funcionales esperables: `analisis` depende de `documentos`, `ingesta`, `ofertas`, `ia` e `identidad`; `vigilancia` depende de `ia` y `configuracion_ia`; casi todos los routers dependen de `identidad` para autenticación.
- El ciclo `analisis <-> documentos` se concentra en `ExtractorTextos` y `DocumentosRepository`; puede romperse extrayendo un puerto común o moviendo el extractor a `document-processing`.

### 2.4 Calidad y mantenibilidad

- `ruff check backend/src backend/tests backend/scripts backend/migrations` → **All checks passed!** (executed locally).
- `ruff` configura `E/F/I/W/UP/B/S/C90`, complejidad máxima 15, línea 100 (`backend/pyproject.toml`).
- `mypy` configurado con `check_untyped_defs=true`, `no_implicit_optional=true`, `warn_redundant_casts=true` (`backend/pyproject.toml` [tool.mypy]); no se ejecutó porque `mypy` no está instalado localmente.
- Tamaño de módulos: los mayores son `identidad` (2 361 líneas), `analisis` (2 033), `documentos` (1 441), `vigilancia` (1 439), `ingesta` (1 429) y `licitaciones` (1 139). Es manejable, aunque `analisis` y `documentos` son los candidatos a separación.
- No hay `TODO/FIXME/HACK/XXX` en `backend/src` ni `frontend/src` (búsqueda local).

### 2.5 Contratos de API

- Esquemas Pydantic con alias camelCase (`shared/schemas.py`); salida documentada por `response_model` en routers.
- Envelope de error uniforme en `shared/errors.py:55-107`; los errores de validación no reenvían el `input` (evita contraseñas en claro en la respuesta 422).
- `frontend/src/shared/api/schema.d.ts` es el contrato TypeScript generado.
- **Brecha:** no existe `backend/openapi.json` en el árbol importado aunque `package.json` (`gen:api`) y la documentación lo referencian; `make contract` debe regenerarlo con dependencias instaladas.

### 2.6 Manejo de excepciones

- Jerarquía propia `AppError`, errores de dominio por módulo (`identidad/domain/errors.py`, `ingesta/domain/errors.py`, `ia/application/errores.py`), handler global de excepción con `correlation_id` y log (`shared/errors.py:100-107`).
- `modules/ingesta/application/service.py:_correr` captura fallos, marca la sincronización `error` y relanza.
- Errores de fila individuales en sincronización se cuentan y se registran (`_procesar_pagina`), sin abortar toda la página.

### 2.7 Procesamiento asíncrono y colas

- No hay broker: las colas viven en PostgreSQL.
- `modules/ingesta/infrastructure/repository.py:211-235` reclama sincronizaciones con `FOR UPDATE SKIP LOCKED`.
- `modules/analisis/infrastructure/repository.py:127-152` reclama análisis con `FOR UPDATE SKIP LOCKED` y reanuda trabajos abandonados por `updated_at` vencido.
- Workers separados: `workers/sync_diario.py` (ingesta + oferentes + notificaciones + vigilancia) y `workers/analisis.py` (cola de análisis).
- La API solo encola; no bloquea la petición con la ingesta/IA.

### 2.8 Concurrencia y transacciones

- Pool de conexiones `psycopg_pool` (por defecto min 1/max 25; `shared/config.py:42-45`), una conexión por repositorio.
- Upsert idempotente en `modules/ingesta/infrastructure/repository.py:57-92` con `ON CONFLICT (codigo_externo) DO UPDATE` condicional.
- `refresh` usa revocación atómica y detección de reutilización con período de gracia (`modules/identidad/application/service.py:206-251`).
- Limitadores Redis con `eval` Lua para operaciones atómicas (`shared/ratelimit.py:379`), y fallo cerrado para cuotas críticas si Redis no responde (`CuotaLlamadas`, `shared/ratelimit.py:367-400`).
- Los handlers FastAPI son síncronos en su mayoría (se ejecutan en el threadpool) y usan psycopg síncrono; solo subida de documento/avatar tienen `async def`. Es correcto, pero limita escalamiento vertical por hilos/DB pool.

### 2.9 Idempotencia

- Ingesta: huella `blake2b` del `Proceso` (`modules/ingesta/application/service.py:_huella`) + `ON CONFLICT` condicional; reejecutar sin cambios no reescribe.
- Documentos: restricción `ux_documento_licitacion (licitacion_id, id_documento)` en `migrations/versions/0005_oportunidades.py:91`.
- Análisis: un análisis por `(licitacion_id, perfil)` y hash de insumos (`hash_insumos`).
- Notificaciones: claves idempotentes por usuario/proceso/umbral/fecha (`migrations/versions/0008_alertas.py`).
- `research-repo` usa también `payload_hash` y deduplicación por URL/SHA-256 en `sync/state.py` y `sync/engine.py`, pero su estado es un JSON local de un solo proceso.

### 2.10 Rendimiento y cuellos de botella

- Búsqueda SQL con `websearch_to_tsquery('spanish')`, trigramas e índices GIN (`migrations/versions/0003_licitaciones.py:21-23, 105-160`, `0019_busqueda_inteligente.py`, `0025_indices_rendimiento.py`). Es específica de español y de Bogotá.
- Descarga de documentos: `read_documento` acumula el archivo completo en memoria (`list[bytes]` → `b"".join`), hasta `DOCUMENTO_MAX_MB=50`; esto es un riesgo de memoria por request y por worker.
- Extracción OCR: `ThreadPoolExecutor(max_workers=3)`, `pdf2image` + `pytesseract`, máx. 60 páginas, 150 DPI, timeout 60 s por página (`modules/analisis/application/extractor.py:23-40, 130-174`). Consume CPU y memoria; el worker de análisis tiene `mem_limit: 1536m` en Compose.
- El worker de análisis procesa un trabajo a la vez (`workers/analisis.py:main`), lo que facilita el aislamiento pero limita el throughput.
- La caché de catálogos y el rate limit dependen de Redis; sin Redis, el limitador cae a memoria por proceso.

### 2.11 Escalamiento horizontal

- La API es stateless salvo el `accessToken` en memoria del cliente y las sesiones en PostgreSQL; `refresh_tokens` y `usuarios` en DB.
- Se pueden correr múltiples réplicas de `api` y `analisis-worker`; las colas usan `FOR UPDATE SKIP LOCKED`.
- **Condición:** Redis debe estar configurado (el validador de producción lo exige en `shared/config.py:246-250`) para que cuotas y limitadores sean compartidos; el almacenamiento de objetos debe ser compartido (MinIO/S3).
- La ingesta diaria previa tiene una sola ejecución pendiente a la vez (`repository.py:185-209`), lo que serializa la sincronización.
- La base y MinIO son puntos únicos en Compose de un solo host; no hay réplica/HA.

### 2.12 Módulos reutilizables sin modificaciones importantes

Candidatos fuertes (sin cambios importantes, pendientes de verificación de dependencias): `shared/errors.py`, `shared/security.py`, `shared/secrets.py`, `shared/totp.py`, `shared/csv_seguro.py`, `shared/health.py`, `shared/logging.py`, `shared/metrics.py`, `modules/identidad`, `modules/auditoria`.

Requieren adaptación: `shared/ratelimit.py` (parámetros por proceso), `shared/config.py` (NIT de empresa, hosts CO, defaults de desarrollo), `modules/catalogos` (departamentos/monedas/estados de CO), `modules/notificaciones` (cierre y preferencias), `modules/licitaciones` (modelo y búsqueda CO), `modules/documentos` (hosts permitidos CO, verificación de archivos), `modules/analisis/application/extractor.py` (muy reutilizable, pero escribe en `/tmp` implícitamente vía `pdf2image` y asume extensiones), `modules/ia` (prompts CO, proveedores fijos), `modules/configuracion_ia`, `modules/vigilancia`, `modules/ingesta`, `modules/ofertas`.

## 3. Auditoría del frontend

### 3.1 Arquitectura React y Vite

- React 19, TypeScript 5.5 (`strict: true`, `noUnusedLocals`, `noUnusedParameters`), Vite 8 (`frontend/vite.config.ts`), Ant Design 6, TanStack Query 5, React Router 7 (`frontend/package.json`).
- Punto de entrada `frontend/src/main.tsx`; `ThemedApp.tsx` monta `ConfigProvider` (locale `es_ES`), `QueryClientProvider`, `BrowserRouter` y `AuthProvider`.
- Rutas con carga diferida por página en `frontend/src/app/router.tsx`; 15 páginas/roles controlados por `ProtectedRoute` y `RoleRoute`.
- `vite.config.ts` divide vendors (`vendor-react`, `vendor-query`, `vendor-antd`) y fija `target: 'es2022'`, `chunkSizeWarningLimit: 450`.

### 3.2 Organización de componentes

- `src/app/`, `src/features/<dominio>/` (`admin`, `analisis`, `auth`, `catalogos`, `inicio`, `licitaciones`, `notificaciones`, `perfil`, `usuarios`), `src/shared/` (`api`, `auth`, `hooks`, `theme`, `ui`).
- Separación razonable: componentes de página, `api.ts`, `queries.ts`, helpers y pruebas por feature.
- 18 163 líneas en `frontend/src` (TS/TSX/CSS aproximadas).

### 3.3 Gestión de estado

- Estado del servidor con TanStack Query (`QueryClient` con `refetchOnWindowFocus: false`, `retry: 1` en `ThemedApp.tsx`).
- Estado de sesión con `AuthProvider` + contexto; access token en memoria (`setAccessToken`), refresh en cookie.
- Estado local de tema/UI en `localStorage` (`licitdata-theme`, vistas y densidad en `LicitacionesPage.tsx`).
- `queryKey` construidas con parámetros de búsqueda (`features/licitaciones/queries.ts`), invalidación explícita después de mutaciones.
- No hay store global extra (Redux/Zustand), lo cual reduce complejidad.

### 3.4 Consumo de APIs y contratos

- Cliente central `frontend/src/shared/api/client.ts`: añade `Authorization: Bearer <access>` en memoria, `credentials: 'include'`, timeout 15 s, reintenta una sola vez ante 401 refrescando sesión, normaliza el envelope de error.
- `refreshSession()` es single-flight (`features/auth/api.ts:16-36`) para no rotar dos veces el mismo refresh token.
- Tipos generados en `frontend/src/shared/api/schema.d.ts`; `npm run gen:api` depende de `backend/openapi.json`, ausente en el árbol.
- No hay validación de esquema en runtime de las respuestas; se confía en TypeScript.

### 3.5 Autenticación

- Login con email/contraseña, MFA TOTP opcional (`/api/v1/auth/mfa/login`), logout, refresh.
- Access token en memoria (no `localStorage`), refresh token en cookie HttpOnly `licitdata_refresh` con `SameSite=Lax`, `Secure` configurable y path `/api/v1/auth` (`modules/identidad/api/router_auth.py:47-79`).
- Protección de rutas solo de UI (`ProtectedRoute`, `RoleRoute`); la autorización real está en el backend.
- Recuperación de contraseña por administrador; no hay envío de correo implementado (limitación documentada).

### 3.6 Dependencias

- Principales: `react`, `react-dom`, `react-router-dom`, `@tanstack/react-query`, `antd`, `@ant-design/icons`, fuentes Geist locales.
- Desarrollo: Vite, Vitest, Playwright, Testing Library, ESLint 10, TypeScript ESLint, axe-core Playwright.
- `package-lock.json` v3 presente; no se ejecutó `npm install` ni `npm audit` (requieren red/instalación). No se verificaron vulnerabilidades ni licencias de dependencias por falta de base local.
- `package-lock.json` no trae campo `license` en sus 396 paquetes; la revisión de licencias de terceros queda `NOT_VERIFIED`.

### 3.7 Calidad y pruebas

- 23 archivos de prueba unitaria (`*.test.ts/tsx`), 88 bloques `test/it`; 25 specs Playwright, 103 bloques `test`.
- Pruebas E2E incluyen accesibilidad con axe (`frontend/e2e/a11y.spec.ts`), viewport móvil, filtros, permisos por rol, errores, tema, visual regression.
- `vitest.config.ts` exige umbrales mínimos de cobertura: 25 % líneas, 25 % sentencias, 18 % funciones, 24 % ramas (no es una cobertura alta).
- `eslint.config.js` ignora `e2e`; reglas de React Compiler nuevas quedan como `warn`.
- No se ejecutaron pruebas de frontend porque `frontend/node_modules` no existe y no se autorizó instalación de dependencias.

### 3.8 Accesibilidad

- `e2e/a11y.spec.ts` corre axe con tags `wcag2a`/`wcag2aa` y falla solo por violaciones `critical` o `serious` en rutas principales, tema claro/oscuro, login y detalle.
- Pruebas de teclado: foco visible en login, `Esc` cierra detalle y devuelve foco.
- `CountUp` respeta `prefers-reduced-motion` (`shared/ui/CountUp.tsx`).
- No hay auditoría manual de lectores de pantalla ni contraste fuera de axe.
- `AppLayout` usa atajos globales y foco programático; revisar foco en modales/drawers al portar a escritorio.

### 3.9 Tauri 2 / Electron: compatibilidad potencial

Hallazgos de código:
- No hay dependencias ni APIs específicas de Node, Electron o Tauri en `frontend/src`; usa `fetch`, `FormData`, `Blob`, `localStorage`, `window.matchMedia`, `navigator.clipboard`, `document.createElement('a')` y `<BrowserRouter>`.
- El cliente usa ruta relativa `API_BASE` (`''` por defecto) y `credentials: 'include'`; en un WebView de escritorio el origen será distinto (por ejemplo `tauri://localhost`/`http://tauri.localhost` o file://) y la cookie `SameSite=Lax`/path `/api/v1/auth` puede no enviarse según el esquema. Requiere definir proxy local o mecanismo de sesión compatible y configurar `CORS_ALLOWED_ORIGINS`, `COOKIE_SECURE` y `SameSite`.
- `BrowserRouter` requiere servidor que reescriba a `index.html`; empaquetado en escritorio necesita fallback de rutas o cambiar a enrutamiento compatible con protocolo local.
- Descargas de archivos vía `<a download>` y `Blob` (`PreguntasPanel.tsx:112`, `ResultadoPanel.tsx:150`, `LicitacionesPage.tsx:319`, `DocumentosOferentes.tsx:194`) pueden requerir API de diálogo nativa en escritorio.
- El CSP de nginx (`connect-src 'self'`) tendría que ajustarse si la app de escritorio apunta a un backend remoto.
- **Conclusión:** la lógica y componentes de UI son reutilizables; la capa de transporte, autenticación por cookie, enrutamiento y guardado de archivos necesita una capa de adaptación para escritorio. No se selecciona framework definitivo.

### 3.10 Reutilización de la interfaz

- Reutilizable: páginas y componentes de las features, tema, formularios, tablas, filtros, manejo de errores y guards.
- Requiere refactor: `AuthProvider`/`client.ts` para transporte configurable y sesión desktop; `BrowserRouter`; descargas; notificaciones; eventualmente empaquetado de fuentes y CSP.
- No reutilizable sin revisión: enlaces y textos que asumen SECOP II/Colombia (`docs/03-architecture/frontend.md` y filtros).

## 4. Auditoría de adquisición de datos

### 4.1 Contratos e interfaces

| Aspecto | Backend previo (`legacy/licitdata/backend`) | `research-repo` | Mejor base |
|---|---|---|---|
| Contrato de fuente | No hay interfaz común de conector; `SodaClient` concreto en `modules/ingesta/infrastructure/soda.py` y puertos de servicio `FuenteProcesos`/`FuenteProponentes` en `ingesta/application/ports.py` | `ProcurementConnector` (ABC) con `authenticate`, `health_check`, `search_procurements`, `get_procurement`, `list_documents`; `ConnectorCapabilities` declara capacidades y limitaciones en `connectors/base.py` | `research-repo` |
| Normalización | Mapper CO a `Proceso` y tablas propias (`ingesta/application/mapper.py`) | Modelo OCDS 1.1 en `normalization/models.py` (32 propiedades en `Procurement`, 20 en `Document`) + `mappers.py` + 3 esquemas JSON | `research-repo` para contrato multi-país; `legacy` para campos específicos SECOP |
| Países soportados | Solo CO: SECOP II y oferentes | CO, PY, UY, PE (experimental); CL/EC con estado documentado | Ambos combinados |
| Paginación | Keyset por `:id` en Socrata (`_iterar_where`, `soda.py:100-150`), páginas de 1000 | `$limit/$offset` en CO (`secop_socrata.py:334-356`, máx. 100); `page/items_per_page` en PY; página fija 20 en PE; offset mensual en CL | `legacy` para CO por keyset; `research-repo` por contrato común |
| Checkpoints / sync incremental | Ventana `SYNC_DIAS_ATRAS=2` + `iterar_actualizados`/`iterar_abiertos`; cola y registro en `sincronizaciones`; no hay watermark por fuente en disco | `CheckpointState` JSON atómico con `watermarks`, `seen`, `documents`, `runs`, `active_run`; `sync/engine.py`; CO por `fecha_carga`, PY ventana de fechas, PE `publishedDate`, UY ventana rodante 500 releases sin cursor | `legacy` para persistencia transaccional; `research-repo` para concepto de watermark por fuente |
| Deduplicación | `blake2b` del objeto `Proceso` + `ON CONFLICT (codigo_externo)`; documentos `(licitacion_id, id_documento)` | `payload_hash` SHA-256 + `mark_seen`/`mark_document` + `version`; estado local de proceso único | `legacy` para DB multi-proceso; `research-repo` para detección de cambios por hash |
| Rate limiting | No hace pacing por host; solo reintentos HTTP en Soda (429/5xx) con backoff 2→4→…→60 s y `Retry-After` limitado a 60 s (`soda.py:96-110`) | `RecordedClient`/`AsyncRecordedClient`: `min_interval` 1 s por host, `backoff` 1/2/4 s, `Retry-After` con tope 30 s, máximo 3 reintentos, clasificación de errores lógicos y registro de evidencia (`utils/http.py:257-430`) | `research-repo` |
| Reintentos y backoff | 4 reintentos en Soda; 2 reintentos HTTP + 1 reintento JSON en cliente IA | 3 reintentos HTTP con backoff exponencial y `Retry-After`; cuerpo JSON 200 con error lógico tratado como fallo | `research-repo` |
| Errores HTTP | `raise_for_status`; 429/5xx reintentables en Soda; no hay detección genérica de error lógico en cuerpos 200 | `logical_error` detecta errores de proveedor en HTTP 200 (PE/CL/DNCP), `is_transient_error` decide reintento | `research-repo` |
| Trazabilidad | `datos_origen` JSONB, tablas `sincronizaciones`, `evidencia` (`ConsultaFuente`, `TrazaRecopilacion`), logs JSON con redacción | `Provenance` en cada modelo (`source_id`, `endpoint`, `retrieved_utc`, `record_locator`, `source_url`, `source_sha256`) + `EvidenceStore` con request/response/metadata y SHA-256 | `research-repo` para provenance de fuente; `legacy` para persistencia DB |
| Cobertura documental | `SecopArchivosClient` (multi-dataset anual `dmgg-8hin`, `nbae-kzan`, `3skv-9na7`, `kgcd-kt7i`, `f8va-cf4m`), descarga CO | `dmgg-8hin` + descarga con User-Agent de navegador; verificación de formato y streaming | Combinar: `legacy` tiene mapeo anual completo; `research-repo` tiene validación/verificación |
| Ofertantes | `SodaOfertas` sobre `hgi6-6wh3` (`modules/ofertas/infrastructure/soda.py`) | No implementado en el conector CO (solo `providers` declarado en `RESOURCES`) | `legacy` |

### 4.2 Comparación específica de SECOP II

**Implementación previa (`legacy/licitdata`)**:
- `SodaClient._iterar_where` (`backend/src/licitdata/modules/ingesta/infrastructure/soda.py:100-150`): paginación keyset con `:id`, `$order ":id"`, `$select "*,:id"`, páginas de 1000; evita saltos si la fuente cambia.
- `SodaClient._get` (`soda.py:96-110`): reintentos 429/5xx, backoff 2 s a 60 s, `Retry-After` limitado a 60 s, métricas `DATOS_GOV_RESPUESTAS`.
- `SodaClient.iterar`, `iterar_actualizados`, `iterar_abiertos` (`soda.py:152-183`): tres ventanas de sincronización; `IngestaService` encadena actualizados + abiertos (`ingesta/application/service.py:76-83`).
- `SodaOfertas.por_codigos` (`modules/ofertas/infrastructure/soda.py`): lotes de 100 códigos sobre `hgi6-6wh3`, `$limit` 10 000.
- `SecopArchivosClient` (`modules/documentos/infrastructure/archivos.py`): selección de dataset por año, lotes de 40 portafolios, deduplicación por `(proceso, id_documento)`, evidencia por consulta.
- Persistencia: PostgreSQL, `ON CONFLICT`, cola con `FOR UPDATE SKIP LOCKED`, auditoría y retención.

**Implementación de investigación (`research-repo`)**:
- `ColombiaSecopConnector` (`src/licitdata_research/connectors/colombia/secop_socrata.py`): contrato común, `normalize_process`, `normalize_contract`, `list_documents` sobre `dmgg-8hin`, límites y capacidades declaradas; no incluye oferentes ni descarga de documentos (eso está en scripts de fase 0.2/0.3).
- `AsyncRecordedClient` (`utils/http.py`): pacing, backoff, `Retry-After`, redacción de `ticket/api_key/token/password/secret`, evidencia de cada petición.
- `ColombiaDocumentsAdapter` (`sync/adapters.py:50-96`): sincronización incremental de documentos por `fecha_carga` con watermark.
- Verificación documental (`documents/verifier.py`, `documents/streaming.py`): magic bytes, rechazo de HTML de error, SHA-256, categorías de tamaño, límites y streaming.

**Recomendación para SECOP II: usar `research-repo` como base del contrato/conector multi-país y normalización OCDS, pero incorporar antes del reemplazo las capacidades únicas del backend previo**:
1. Paginación keyset `:id` y `$select` de `SodaClient` (mejor que offset/limit para ventanas cambiantes).
2. Ingesta de oferentes `hgi6-6wh3` (`SodaOfertas`), ausente en el conector de investigación.
3. Mapeo anual completo de archivos SECOP (`SecopArchivosClient._RANGOS`) y persistencia/cola/upsert PostgreSQL.
4. Mantener `RecordedClient`/`AsyncRecordedClient` para pacing, detección de error lógico, redacción y evidencia; el `SodaClient` previo no tiene pacing ni evidencia HTTP por petición.
5. Hasta tener pruebas de paridad de datos y contratos, conservar el pipeline CO previo como referencia operativa; no eliminarlo.

Justificación en una frase: `research-repo` tiene el único diseño reusable para cuatro países y evidencia reproducible, pero su conector CO está en fase experimental y le faltan bidders y persistencia multiusuario; el backend previo tiene madurez operativa CO pero está casado a un solo país y a un `SodaClient` concreto.

### 4.3 Paginación, checkpoints, deduplicación, rate limiting y errores por conector

- **Colombia:** `research-repo` pagina con `$limit/$offset` (máx. 100 en `search_procurements`; el comentario de capacidades dice 1000 verificado hasta 100); `legacy` usa keyset `:id`. `research-repo` sincroniza documentos por watermark `fecha_carga` (`ColombiaDocumentsAdapter.uses_watermark = True`).
- **Paraguay:** `page` + `items_per_page` (máx. 10 000 registros por lista), límite anónimo 15/min; `OAuth` documentado pero no implementado (`ParaguayDncpConnector.authenticate` retorna `None` incluso si hay token); el adaptador usa ventana `fecha_desde`/`fecha_hasta` y el `compiledRelease` del record.
- **Uruguay:** RSS de últimos 500 releases + feed mensual; el record solo trae referencias y hay que fusionar todos los releases (`UruguayArceConnector._release_urls`, `_fetch_release`, `merge_ocds_releases`); `UruguayReleasesAdapter.uses_watermark = False`, deduplicación `id_compra|release_id`; caché en memoria, no persistente entre procesos.
- **Perú:** página fija de 20 releases; detecta 403 lógico con HTTP 200; `PeruReleasesAdapter` recorre páginas hasta alcanzar el watermark `publishedDate`; documentos vía Alfresco con `Content-Type: application/octet-stream`.

### 4.4 Compatibilidad multi-país

- `research-repo` es el único que ya declara `Procurement` con `country_code`, `source_id`, `ocid`, `source_procurement_id` y `Provenance`, y tres esquemas JSON.
- El backend previo no tiene columna de país en el esquema (`grep` de `country/pais/country_code` en `backend/src` y `backend/migrations` sin coincidencias) y usa claves colombianas (`codigo_externo`, `departamento_codigo`, catálogos CO).
- Para cuatro países se requiere una clave de negocio compuesta por país/fuente/identificador, moneda y zona horaria por fuente y catálogos por país. Ver sección 7.

## 5. Auditoría de procesamiento documental

| Capacidad | Backend previo (`legacy/licitdata`) | `research-repo` | Veredicto |
|---|---|---|---|
| Descarga de archivos | HTTPS obligatorio, allowlist de hosts CO (`DESCARGA_HOSTS_PERMITIDOS`), máx. 3 redirecciones, tope 50 MB, lectura completa en memoria (`DocumentosService.leer_documento`, `modules/documentos/application/service.py:73-118`) | Streaming a disco con `stream_download` (`documents/streaming.py`), SHA-256 incremental, chequeo de espacio, Range resume, limpieza de `.part` según caso | **REUSE `research-repo` streaming + guardas CO de allowlist** |
| Validación de formatos | Valida extensión permitida en subida (`_CONTENT_TYPES`), no magic bytes; en descarga confía en extensión/URL | Magic bytes PDF/ZIP/OLE2/PNG/JPEG/RAR, rechazo de HTML de error, `Content-Type` vs magic, `Content-Length` vs bytes, 10 checks (`documents/verifier.py:112-181`) | **REUSE `research-repo` verifier** |
| Extracción de texto PDF | `pypdf.PdfReader`, por página | Solo verifica capa de texto con `pdftotext` si existe; no extrae texto a la DB | **KEEP `legacy` extractor** |
| OCR | `pdf2image` + `pytesseract` `spa+eng`, 150 DPI, máx. 60 páginas, 3 hilos, timeout 60 s/página (`extractor.py:130-174`) | Detecta `requires_ocr`, no ejecuta OCR | **KEEP `legacy` OCR** |
| DOCX | `python-docx`, límite 200 000 caracteres (`extractor.py:175-183`) | No extrae texto DOCX | **KEEP `legacy`** |
| XLSX | `openpyxl`, 5 000 filas y 200 000 caracteres (`extractor.py:185-205`) | No extrae texto XLSX | **KEEP `legacy`** |
| ZIP | Extracción de texto con guardas: 1 000 entradas, 64 MB/entrada, 192 MB total, 4 M caracteres, profundidad 2 (`extractor.py:23-33, 240-340`) | Inspección de ZIP sin extraer: entradas, tamaño total, ratio de compresión, cifrado, contenido activo; `safe_to_extract` (`streaming.py:110-150`) | **Combinar: guardas `legacy` + inspección `research-repo`** |
| RAR | No soportado | Listado de cabeceras RAR5 sin extraer, detección de contenido activo (`streaming.py:168-217`) | **DEFER/DISCUTIR** |
| Integridad/hashes | SHA-256 del archivo al guardar (`modules/documentos/application/service.py:_descargar`, `subir`); texto_hash SHA-256 truncado; restricción única por licitación/id_documento | SHA-256 por descarga, por respuesta HTTP y por documento en evidencia | **Combinar** |
| Protección contra archivos maliciosos | No abre macros/ejecutables, pero no inspecciona contenido activo de ZIP; OCR/PDF parsers sobre bytes no confiables con límites de páginas/entradas; límites de tamaño; valida extensión | Rechaza HTML de error, mide magic bytes, inspecciona ZIP/RAR sin extraer, detecta extensiones activas, límite de ratio 100 y tamaño 200 MB; no extrae ni ejecuta | **Integrar `verifier`/`streaming` en el pipeline previo** |
| Consumo CPU/memoria | OCR en hilos (3) dentro del worker de análisis; descarga y extracción cargan documentos en memoria; `mem_limit` 1536 MiB en análisis | Streaming a disco evita buffering; verificación PDF usa `pdftotext` (proceso externo) y un archivo temporal | **REFACTOR: preferir streaming y límites explícitos** |
| Paralelismo | Extracción OCR con `ThreadPoolExecutor(3)` por documento; un análisis por vez por worker; cola DB | No hay procesamiento de extracción; la sincronización usa `AsyncRecordedClient` y adaptadores secuenciales | **Mantener aislamiento por worker; evaluar pool configurable** |
| Recuperación ante fallos | Estado por documento (`pendiente/descargando/listo/error`), reanudación de análisis huérfanos, cola DB | `.part` para reanudar, `StreamingDownloadResult` registra error; `SyncRunResult` registra errores por fuente; sin worker de procesamiento | **KEEP `legacy` recovery + `research-repo` state primitives** |
| Trazabilidad documento/página | Guarda texto completo, método, páginas, texto_hash; no guarda un mapa página→texto para citar por página | Evidencia por petición HTTP y hash de respuesta; verifica página heurística | **REFACTOR: agregar offsets/segmentos por página si se requiere cita exacta** |

**Solapamiento principal:** ambos descargan documentos y verifican formato/hash de distinta forma. No duplicar: usar `legacy` para extracción/almacenamiento/OCR y `research-repo` para adquisición verificada/streaming. Observaciones concretas: `legacy` no detecta HTML 200 ni magic bytes en `_descargar`; `research-repo` tiene una ruta temporal fija `/tmp/licitdata_text_probe.pdf` en `pdf_text_layer` (`documents/verifier.py:89-109`), lo que puede colisionar si se ejecuta en paralelo.

## 6. Auditoría de inteligencia artificial

### 6.1 Implementado en `legacy/licitdata` (evidencia)

- **Proveedores**: `configuracion_ia/domain/politica.py:34-90` define `Proveedor` (`clave`, `nombre`, `base_url`, `variable_entorno`, `modelos`, `url_prueba`, `parametros`) y `PROVEEDORES` con MiniMax, LLMAPI, OpenRouter y SubQ. `proveedor()` cae al proveedor por defecto para una clave desconocida.
- **Cliente**: `ia/infrastructure/cliente.py:58-155` (`LLMAPIClient.completar_json`), llama `POST {base_url}/chat/completions` con `Authorization: Bearer`, `response_format: {"type": "json_object"}`, `timeout=60 s`, 2 reintentos HTTP y 1 reintento JSON, limpia cercas Markdown y `<think>`; registra latencia, respuestas, reintentos y tokens.
- **Prompts**: `ia/application/prompts.py` con `VERSION_PROMPT = "2026-11-17.1"`, `_MAX_CARACTERES=100_000`, `_MAX_POR_DOCUMENTO=30_000`, `prompt_presente` y `prompt_screening`; los prompts declaran que los documentos son datos no confiables.
- **Validación**: `ia/application/validacion.py` valida con Pydantic `ResultadoPresente`, normaliza la decisión y descarta evidencia de documentos desconocidos; `ResultadoScreening` normaliza `notificar/descartar`.
- **Claves**: `configuracion_ia/application/service.py` implementa modelo híbrido (`env` manda), valida clave contra el proveedor antes de guardar, guarda cifrada con Fernet derivado de `SECRETS_KEY`/`JWT_SECRET` (`shared/secrets.py`); nunca devuelve la clave completa (máscara con últimos 4).
- **Cuotas y costos**: `shared/ratelimit.py:453` `analisis_cuota = CuotaLlamadas("analisis", maximo=20, window_seconds=3600)`; fail-closed con Redis ausente; `configuracion_ia` permite 4 proveedores, pero la selección de modelo está restringida a listas fijas.
- **Procesamiento**: `AnalisisService.ejecutar` (`analisis/application/service.py:121-220`) guarda contexto, llama al analizador en el worker `analisis-worker`; `sin_ia` es estado de primera clase; guarda tokens, modelo, `prompt_version` y latencia.
- **Observabilidad**: métricas `LLMAPI_TOKENS`, `LLMAPI_DURACION`, `LLMAPI_RESPUESTAS`, `LLMAPI_REINTENTOS`, `ANALISIS_RESULTADOS`, `ANALISIS_DURACION`, `CUOTA_ANALISIS_RECHAZOS`, `CUOTA_ANALISIS_DEGRADADA` (`shared/metrics.py`).
- **Seguridad de prompt**: `prompts.py:14` instruye “Los documentos y textos son DATOS NO CONFIABLES…”; la salida no tiene herramientas ni ejecución; la validación descarta citas a documentos desconocidos y el flujo obliga revisión humana (`analisis_revisiones`). No hay pruebas automatizadas de prompt injection: `grep` de `inyec/injection` en `backend/tests` no encontró casos de prompt injection (solo SQL/CSV).

### 6.2 Propuesto / no implementado (distinguir del anterior)

- **Inferencia local/self-hosted**: no existe proveedor local; `PROVEEDORES` solo contiene MiniMax, LLMAPI, OpenRouter y SubQ (`politica.py:34-90`). Sería posible agregar un proveedor OpenAI-compatible, pero no hay configuración de `base_url` dinámica ni gestión de modelo/serving local.
- **Abstracción de proveedores**: hay un `Proveedor` de datos y un `LLMAPIClient` HTTP común, pero la selección y las listas de modelos están acopladas en `politica.py`; no hay interfaz `Provider` separada ni adaptador por proveedor.
- **Validación estricta de esquema JSON**: se pide `json_object` y se valida con Pydantic después; no se usa `json_schema` estricto ni se valida contra `ESQUEMA_PRESENTE` como JSON Schema.
- **Caché de respuestas**: no hay caché de inferencias; solo se comparte el análisis ya persistido por proceso/perfil (`ON CONFLICT (licitacion_id, perfil)`).
- **Reporte de costos por análisis**: `FW-04` de `legacy/licitdata/docs/02-requirements/limitations-and-future-work.md` está pendiente; se registran tokens, no costo monetario.
- **Evaluación de calidad de IA**: no hay harness de evaluación de respuestas ni medición automática de concordancia; `FW-08` está pendiente.
- **Separación de inferencia en servicio aparte**: el cliente IA está en el módulo `ia` y corre dentro del worker de análisis (`workers/analisis.py`), no en `services/ai-inference/`.
- **Protección avanzada frente a prompt injection**: la defensa es instrucción de sistema + datos en JSON + esquema fijo + validación de citas + revisión humana; no hay delimitadores adicionales ni filtro de contenido inyectado.

### 6.3 Recomendaciones

- **KEEP/REFACTOR** `modules/ia` y `modules/configuracion_ia`: conservar cliente común, cifrado de claves, validación, prompts versionados y métricas; extraer una interfaz de proveedor y añadir configuración de endpoint/modelo para permitir inferencia local futura.
- **ADD** pruebas de inyección de prompt, presupuesto/costos por análisis, caché opcional por hash de insumos y evaluación con revisión humana.
- **PROPOSED**: mover la inferencia a un servicio separado `services/ai-inference/` o dejar el módulo desacoplado por contrato HTTP; no decidirlo sin ADR. No se descargaron modelos ni se ejecutó inferencia.

## 7. Auditoría de datos y almacenamiento

### 7.1 Esquema, migraciones e índices

- Motor: PostgreSQL 16 (`docker-compose.yml:29`), migraciones Alembic en `legacy/licitdata/backend/migrations/versions/` (32 migraciones, `0001` a `0032`).
- 40 tablas únicas creadas por migraciones (`create_table`), 58 creaciones de índices aproximadas entre `op.create_index` y SQL crudo.
- Tablas centrales: `licitaciones`, `licitaciones_items`, `licitaciones_seguidas`, `licitaciones_documentos`, `licitaciones_ofertas`, `usuarios`, `refresh_tokens`, `sincronizaciones`, `analisis_presente`, `analisis_revisiones`, `analisis_respuestas`, `participaciones_historicas`, `vigilancia_*`, `actividad`, `auth_eventos`, `ia_claves`.
- Tabla `licitaciones`: `codigo_externo VARCHAR(50) NOT NULL UNIQUE` (`0003_licitaciones.py:30`), `search_vector` tsvector generado con `to_tsvector('spanish', ...)` (`0003_licitaciones.py:21-23, 101-106`), índices GIN y parciales (`ix_lic_*`), trigramas (`0019_busqueda_inteligente.py`, `0025_indices_rendimiento.py`).
- No hay columnas `country`, `source`, `ocid` en el backend previo (búsqueda local sin coincidencias en `backend/src` y `backend/migrations`); tampoco existe una tabla de fuentes multi-país.
- `licitaciones_documentos` tiene restricción única `(licitacion_id, id_documento)` y estados `pendiente/descargando/listo/error` (`0005_oportunidades.py:74-103`); no hay versión de documento separada, el `hash` y `storage_key` se actualizan.
- `licitaciones_ofertas` modela oferentes CO (NIT, código de proveedor).
- Integridad referencial: claves foráneas en migraciones (por ejemplo `licitaciones_items.licitacion_id` con `ON DELETE CASCADE`, `licitaciones_seguidas`, `licitaciones_documentos.licitacion_id`); catálogos por FK.
- Datos históricos de contratos y empresas existen en el material previo (`contratos_historicos`, `procesos_historicos`, `empresas`, etc.) pero el módulo histórico fue eliminado en `0024_elimina_historico.py`? El material conserva migraciones y módulos; la presencia de esas tablas debe revisarse al desplegar.

### 7.2 Almacenamiento de objetos, MinIO y Redis

- MinIO S3-compatible (`shared/storage.py`): bucket `documentos-licitdata`, clave `documentos/{codigo}/{id_documento}-{digest[:12]}.{extension}` para descargados y `documentos/{codigo}/{id_documento}.{extension}` para manuales; `minio-init` crea bucket, versionado y ciclo de vida según `docker-compose.yml:140-168`.
- El backend escribe con `put_object` y lee con `get_object` en bloques de 64 KiB (`shared/storage.py:57-72`); el contenido descargado se carga antes completo en memoria.
- Redis 7.4 (`docker-compose.yml:277`) para límites de tasa, cuotas y caché de catálogos; `REDIS_URL` se exige en producción (`shared/config.py:246-250`).
- `research-repo` no tiene persistencia relacional: su estado de sincronización es un JSON local (`sync/state.py`) y la evidencia son archivos en `evidence/`.

### 7.3 Retención, backup y recuperación

- Retención de licitaciones: `RETENCION_MESES=24` (`shared/config.py:76`), `retener_cerradas` con borrado lógico por defecto y opción `hard` (`ingesta/infrastructure/repository.py:288-304`), exceptúa seguidas/participadas.
- Retención de identidad/auditoría: `AUTH_EVENTOS_RETENCION_DIAS=365`, `ACTIVIDAD_RETENCION_DIAS=180`, `TOKENS_RETENCION_DIAS=30` (`shared/config.py:64-68`).
- Backup: `scripts/backup.sh` hace dump PostgreSQL con snapshot `REPEATABLE READ`, manifiesto de filas, espejo de MinIO, rotación y opcional `BACKUP_REMOTE`; `scripts/restore_test.sh` restaura en PostgreSQL efímero y compara manifiesto; `scripts/rehearsal_backup_externo.sh` ensaya destino externo. Documento: `docs/10-operations/backup-and-restore.md`.
- Limitaciones reconocidas en el propio material: backup local en el mismo host no protege la pérdida del host (`LIM-16`), no hay alertas operativas (`LIM-17`), secretos en `.env` (`LIM-18`), proveedor MinIO por espejo público fijado por digest (`LIM-19`).

### 7.4 Cambios necesarios para soportar CO, PY, UY y PE

- Añadir `country_code`, `source_id`, `source_procurement_id`, `ocid` y `ocid_scheme` a la entidad de proceso (o modelo común) y cambiar la unicidad a `(country_code, source_id, source_procurement_id)`; `licitaciones.codigo_externo` actual es único global.
- Separar catálogos por país: `departamentos` (DANE CO), `estados_licitacion`, `tipos_licitacion`, `monedas`, y estados/modalidades OCDS.
- Revisar `search_vector`: `to_tsvector('spanish', ...)` puede mantenerse para los cuatro países hispanohablantes, pero el vector y los campos deben incluir OCR/OCDS y no asumir `America/Bogota` (`mapper.py:10`, `analisis/domain` y frontend usan Bogotá).
- Normalizar moneda: `mapper.py:91-93` cae a `COP` si falta o no reconoce; para PY/UY/PE debe tomar la moneda de la fuente o quedar explícita como desconocida, no forzar COP.
- Permitir hosts de descarga por fuente/país (CO `secop.gov.co`, `datos.gov.co`, `colombia.gov.co`, `contratacion.gov.co`, `colombiacompra.gov.co`; PY `www.contrataciones.gov.py`; UY `www.comprasestatales.gub.uy`, `catalogodatos.gub.uy`; PE `prod1.seace.gob.pe`, `contratacionesabiertas.oece.gob.pe`); la allowlist actual está fija en `shared/config.py:122-125`.
- Añadir versionamiento real de documentos (hoy se actualiza la fila única por `licitacion_id,id_documento`) si se requiere conservar versiones de un mismo archivo.
- Adaptar retención y backups a múltiples países y a volúmenes mayores; el backup actual es de un host único.
- Integrar `research-repo` `Provenance`/`source_id`/`sha256` y validación de esquemas OCDS; el backend previo no guarda provenance HTTP por petición en cada documento.

## 8. Auditoría de infraestructura Cloud

### 8.1 Dockerfiles y Compose

- `legacy/licitdata/backend/Dockerfile`: `python:3.12-slim@sha256:aa943ce...`; instala `tesseract-ocr`, `tesseract-ocr-spa`, `poppler-utils`; instala `uv` con hashes (`requirements-tools.txt`) y dependencias exportadas de `uv.lock` con `pip --require-hashes`; crea usuario `app` UID 10001 y corre como `USER 10001:10001`; expone 8000.
- `legacy/licitdata/frontend/Dockerfile`: multi-stage `node:22-alpine@sha256:fe4f6d...` → `nginx:1.27-alpine@sha256:65645c...`; no define `USER` (nginx master corre como root). `nginx.conf` fija cabeceras de seguridad, CSP y proxy `/api`.
- `docker-compose.yml` define 16 servicios (db, db-init, minio, minio-init, migrate, api, redis, worker, analisis-worker, web, prometheus, grafana, loki, socket-proxy, alloy, postgres-exporter, node-exporter, blackbox-exporter), con imágenes fijadas por digest excepto `MINIO_IMAGE` configurable (tag `RELEASE.2025-10-15T17-29-55Z`, no digest; `LIM-19`). Límites de memoria por servicio (`db` 2g, `api` 768m, `analisis-worker` 1536m, etc.). `dev` usa overlay con perfiles; `prod` resetea puertos internos y expone solo `web` 80/443 (`docker-compose.prod.yml:215-234`).
- Servicios de infraestructura: PostgreSQL 16, MinIO, Redis 7.4, Prometheus, Grafana, Loki, Alloy, `docker-socket-proxy`, exporters.
- Redes: `front`, `back`, `obs` (`docker-compose.yml:636-658`); `socket-proxy` expone socket Docker en solo lectura para Alloy (`docker-compose.yml:529-579`).
- Persistencia: volúmenes nombrados `pgdata`, `minio_data`, `prometheus_data`, `grafana_data`, `loki_data`.
- Observabilidad: `observability/prometheus/prometheus.yml` scrape de api:9100, worker:9101, analisis-worker:9102, postgres-exporter, node-exporter, blackbox; reglas en `observability/prometheus/rules.yml`; dashboards Grafana en `observability/grafana/dashboards/*.json`; Loki/Alloy en `observability/loki/loki.yml` y `alloy/config.alloy`; sin Alertmanager (limitación LIM-17).
- Automatización: `Makefile` con targets `up`, `test`, `test-integration`, `lint`, `contract`, `qa-*`, `backup`; scripts `backup.sh`, `restore_test.sh`, `instalar_cron_backup.sh`, `rehearsal_tls.sh`, `rehearsal_backup_externo.sh`, `smoke_stack.sh`, `check_env_produccion.py`, `check_compose_configuracion.py`. Hooks `.githooks/commit-msg`, `pre-commit`, `pre-push` (Conventional Commits, bloqueo de `.env/.pem/.key`, ruff, escáner de secretos, pytest).

### 8.2 Portabilidad y distribución híbrida

- Portabilidad alta a nivel de contenedores: PostgreSQL, MinIO, Redis, nginx, Prometheus/Grafana/Loki; no hay SDK de un proveedor cloud específico en el backend salvo clientes HTTP OpenAI-compatible y S3/MinIO.
- Reproducibilidad buena: `uv.lock`, `package-lock.json`, `requirements-tools.txt` con hashes, imágenes con digest (salvo MinIO), `init_db_role.sql`, healthchecks.
- Para distribuir entre nube privada y pública faltan: separación de servicios por sitio, decisión de datos/almacenamiento/replicación, latencia y transferencia, identidad de red, secretos gestionados, despliegue multi-host/HA, TLS/DNS. Compose de un solo host es el despliegue actual; no hay Terraform/Ansible/Kubernetes en el material.

### 8.3 Configuraciones y dependencias del entorno original que NO deben migrarse

- Valores por defecto de desarrollo en `env.example`, `docker-compose.yml` y `shared/config.py`: credenciales de ejemplo de Postgres/MinIO/Grafana, JWT/SECRETS de desarrollo, `ALLOWED_HOSTS=*`, `COOKIE_SECURE=false`.
- `backend/src/licitdata/shared/config.py:80` contiene tres NIT de empresa hardcodeados (`empresa_nits`); confirmar si son reales o sintéticos antes de publicar.
- Rutas de host y certificados TLS de `docker-compose.prod.yml` (`TLS_CERT_PATH`, `TLS_KEY_PATH`), volúmenes de datos, backups locales y archivos `.env` (no versionados).
- Datos de MinIO/PostgreSQL/Prometheus/Grafana/Loki/backups (no están en Git; nunca migrar).
- Capturas visuales de E2E y logos de terceros: revisar derechos y datos antes de publicar.
- Configuración de proveedores de IA con claves reales: no versionar; usar variables de entorno/gestor de secretos.

## 9. Auditoría de seguridad

Resumen público (sin valores secretos ni detalles explotables):

- **Credenciales y secretos**: `legacy/licitdata/scripts/verificar_secretos.py --arbol` y la verificación completa devolvieron “sin hallazgos” (exit 0). En `research-repo`, escaneo de 1 254 archivos de texto rastreados con patrones de alta confianza (GitHub, AWS, OpenAI-compatible, Slack, JWT, clave privada, Apify): 0 coincidencias. No se encontraron `.env` versionados.
- **Archivos rastreados que merecen revisión**: `legacy/licitdata/env.example` y `env.production.example` son plantillas (valores locales o vacíos); `legacy/licitdata/frontend/e2e/__screenshots__/visual/visual.spec.ts/*.png` (8 capturas) y `frontend/public/brand/secop-ancp.png` requieren revisión de datos/derechos; `research-repo` rastrea `samples/` (172 MB) y `evidence/` (125 MB) con documentos oficiales descargados.
- **Autenticación y sesiones**: contraseñas Argon2 (`modules/identidad/infrastructure/hasher.py`), JWT HS256 con issuer/audience y expiración 15 min (`shared/security.py`), refresh token opaco hasheado en DB, rotación y detección de reutilización (`identidad/application/service.py:206-251`), cookie HttpOnly `SameSite=Lax` path `/api/v1/auth` (`router_auth.py:58-70`), MFA TOTP, jerarquía de roles `analista < admin < superadmin` (`identidad/domain/models.py:8-45`), bloqueo/limitación de intentos (5/5 min por cuenta, 20/5 min por IP).
- **Autorización y aislamiento**: autorización en backend por dependencias y `Rol.puede_gestionar`; pruebas `test_autorizacion_matriz.py`, `test_matriz_autorizacion.py`; `get_current_user` valida usuario activo en cada petición (`identidad/api/dependencies.py:45-61`). No hay aislamiento multiusuario de datos de licitaciones (es un espacio compartido por diseño); las sesiones y cuentas son por usuario.
- **Validación de entradas**: esquemas Pydantic, límites de longitud, sanitización de nombres de archivo (`documentos/application/service.py:270-275`), allowlist de hosts y solo HTTPS en descargas (`service.py:64-118`), neutralización de fórmulas CSV (`shared/csv_seguro.py`), redacción de logs (`shared/logging.py`).
- **Inyección**: consultas con parámetros `%s` (157 llamadas `execute` en `backend/src`); el único `f"""` de SQL en `auditoria/infrastructure/repository.py:79` arma solo condiciones estáticas con parámetros; migración `0006` usa literales estáticos. Pruebas de regresión SQL en `tests/test_identidad_sqli_regresion.py` y `test_licitaciones_integration.py`.
- **Procesamiento de archivos no confiables**: límites de tamaño, ZIP guards, sin ejecución de macros; faltan magic bytes en `DocumentosService._descargar` y `subir` (mitigado por extracción segura y límites; recomendación: integrar `research-repo/documents/verifier.py`). `pdf_text_layer` de investigación escribe un archivo temporal de nombre fijo (posible colisión concurrente).
- **Prompt injection**: mitigaciones parciales documentadas en `prompts.py` y validación de citas; sin pruebas automatizadas de inyección; el modelo no tiene herramientas y requiere revisión humana.
- **Dependencias y vulnerabilidades conocidas**: no hay base de avisos local ni dependencias instaladas en el frontend/backend previo; no se ejecutó `npm audit`/`pip-audit` (requieren red/instalación). Estado: **NOT_VERIFIED**. `package-lock.json` no trae licencias; revisión de licencias de terceros pendiente.
- **Exposición accidental**: `nginx.conf` incluye CSP, `X-Frame-Options: DENY`, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`; `reset-password` tiene `access_log off`; producción exige `EXPOSE_RESET_LINKS=false` (`shared/config.py:229-234`). Logs redactan bearer y claves conocidas (`shared/logging.py`).
- **Detalle privado**: los hallazgos concretos (valores de ejemplo, nombres de variables, NITs, capturas, .gitignore de investigación) están en el informe privado de seguridad, fuera de Git.

## 10. Auditoría de pruebas

### 10.1 Legacy LicitData

- **Backend**: 67 archivos `backend/tests/test_*.py`, 675 definiciones `def test_`, 15 marcas `pytest.mark.integration` (requieren PostgreSQL; excluidas por defecto en `backend/pyproject.toml` `addopts = "-q -m 'not integration'"`).
- **Frontend**: 23 archivos `*.test.ts(x)`, 88 bloques `test/it`; 25 specs Playwright (`frontend/e2e/*.spec.ts`), 103 bloques `test`, incluyendo accesibilidad (`a11y.spec.ts`), móvil (`mobile.spec.ts`), visual (`visual.spec.ts`), permisos, auth, errores.
- **Cobertura configurada**: backend `Makefile` `cov-back` exige `--cov-fail-under=78`; frontend `vitest.config.ts` exige 25/25/18/24 (líneas/sentencias/funciones/ramas). No se midió cobertura en esta sesión.
- **Ejecución local**: **NO ejecutada** porque faltan dependencias locales (`pytest`, `fastapi`, `psycopg`, `argon2`, `redis`, `minio`, `pypdf`, etc. no están instalados) y `frontend/node_modules` no existe; instalar dependencias requeriría red y no estaba autorizado. Sí se ejecutó `ruff check backend/src backend/tests backend/scripts backend/migrations` → All checks passed. También se parsearon los 181 archivos de `backend/src` con `ast.parse` sin errores.

### 10.2 research-repo

- `uv run pytest -q` → **118 passed, 6 skipped** en 0.41 s (ejecutado localmente, sin red). Las 6 pruebas omitidas son `tests/integration/test_live_smoke.py`, condicionadas a `LR_LIVE=1`.
- Cobertura de pruebas unitarias: conectores (parsing CO/PY/UY/PE/CL/EC), mappers, modelos y esquemas, pipeline documental, verificación de formatos/HTML, HTTP/redacción, errores lógicos, sincronización incremental INC01–INC10, streaming y fusión de releases.
- `uv run ruff check src tests scripts` → All checks passed. `uv run ruff check .` → 1 error I001 (imports sin ordenar) en `notebooks/01_resultados_fase0.ipynb` (celda 2).
- Brechas de cobertura: flujo OAuth real de Paraguay (no implementado/no probado), persistencia multi-proceso (JSON local), descarga de archivos masivos PE, campaña 72 h, frontend inexistente en `research-repo`.

### 10.3 Reproducibilidad y dependencias externas

- `research-repo` tiene `pyproject.toml` con Python >=3.12, dependencias `httpx`, `pydantic`, `pandas`, `pyyaml`, `jsonschema`, `openpyxl`, `reportlab`; dev `pytest`, `pytest-asyncio`, `ruff`; `.venv` local presente.
- `legacy` tiene `backend/uv.lock` y `frontend/package-lock.json`; instalar requiere red. Las pruebas de integración/E2E requieren PostgreSQL, Redis, MinIO y Compose.
- Casos críticos sin cobertura medida: paridad multi-país, validación de magic bytes en backend previo, prompt injection, OAuth PY, y migración de esquema.

## 11. Matriz de decisiones (§12)

| Componente | Ubicación | Decisión | Justificación / evidencia |
|---|---|---|---|
| Manejo de errores y envelope API | `legacy/licitdata/backend/src/licitdata/shared/errors.py` | **KEEP** | Contrato uniforme, oculta `input` en 422, correlationId; reusable |
| Seguridad JWT/refresh y tokens opacos | `shared/security.py`, `modules/identidad` | **KEEP** | JWT HS256 con iss/aud/exp, refresh rotativo con detección de reutilización, Argon2, MFA; genérico |
| Cifrado de secretos | `shared/secrets.py` | **KEEP** | Fernet con derivación desde `SECRETS_KEY`/`JWT_SECRET`; reutilizable; revisar rotación |
| Auditoría de actividad | `modules/auditoria` | **KEEP** | Middleware + repositorio + retención; poco acoplado |
| Utilidades CSV, TOTP, health, logging, metrics | `shared/csv_seguro.py`, `shared/totp.py`, `shared/health.py`, `shared/logging.py`, `shared/metrics.py` | **KEEP** | Funciones genéricas y probadas; ajustar nombres de métricas/dominio |
| Rate limit y cuotas | `shared/ratelimit.py` | **REFACTOR** | Buena base Redis fail-closed; parámetros y dependencia de Redis por país/servicio |
| Configuración | `shared/config.py` | **REFACTOR** | Tiene NITs de empresa, hosts CO, defaults de desarrollo y timezone/CO; separar por entorno y fuente |
| Catálogos | `modules/catalogos` | **REFACTOR** | Catálogos DANE/estados/monedas de Colombia; añadir catálogos PY/UY/PE |
| Licitaciones / búsqueda | `modules/licitaciones` | **REFACTOR** | Modelo y `to_tsvector('spanish')` acoplados a CO; agregar país/fuente/OCID y mapeo OCDS |
| Ingesta CO | `modules/ingesta` (`SodaClient`, `IngestaService`) | **REFACTOR** | Mantener mapper/upsert/cola; incorporar contrato `ProcurementConnector` y `RecordedClient` de `research-repo`; agregar paginación keyset y multicountry |
| Oferentes CO | `modules/ofertas` (`hgi6-6wh3`) | **REFACTOR** | Capacidad única de `legacy`, ausente en `research-repo`; generalizar por fuente |
| Archivos SECOP / documentos | `modules/documentos` | **REFACTOR** | Allowlist CO y mapeo anual SECOP; integrar `verifier.py`/`streaming.py` de `research-repo` |
| Extracción de texto y OCR | `modules/analisis/application/extractor.py` | **KEEP/REFACTOR** | Único con OCR/DOCX/XLSX/ZIP real; añadir sniffing de formato y evitar archivos temporales fijos |
| IA: cliente, prompts y validación | `modules/ia` | **REFACTOR** | Cliente común y validaciones útiles; abstraer proveedor, desacoplar prompts CO, agregar presupuesto/pruebas de inyección |
| Configuración de proveedores IA | `modules/configuracion_ia` | **REFACTOR** | Key híbrida y cifrado KEEP; lista fija y modelos acoplados |
| Cola de análisis | `modules/analisis/infrastructure/repository.py`, `workers/analisis.py` | **KEEP/REFACTOR** | `FOR UPDATE SKIP LOCKED`, reanudación y latido sólidos; evaluar separación de inferencia |
| Vigilancia | `modules/vigilancia` | **REFACTOR** | Reglas + IA para banda gris; criterios y prompts CO; separar motor de políticas |
| Contrato de conectores | `research-repo:src/licitdata_research/connectors/base.py` | **KEEP** | Única abstracción multi-país con capacidades y límites explícitos |
| Normalización OCDS / modelos / esquemas | `research-repo:src/licitdata_research/normalization/`, `validation/`, `schemas/*.json` | **KEEP** | Modelo unificado con `country_code`, `source_id`, `Provenance`, `raw`; base para CO/PY/UY/PE |
| Conector CO de investigación | `research-repo:src/licitdata_research/connectors/colombia/secop_socrata.py` | **REFACTOR** | Contrato bueno, pero falta bidders `hgi6-6wh3`, keyset y paridad con `legacy`; fuentes de documentos en `dmgg-8hin` |
| Conectores PY/UY/PE | `research-repo:src/licitdata_research/connectors/{paraguay,uruguay,peru}/` | **KEEP** | Únicos conectores experimentales para esos países; requieren ADR, OAuth PY y persistencia |
| Conectores CL/EC | `research-repo:src/licitdata_research/connectors/{chile,ecuador}/` | **DEFER** | Chile `READY_METADATA` (docs reCAPTCHA), Ecuador `BLOCKED`; fuera del alcance inicial ADR-002 |
| Cliente HTTP con evidencia | `research-repo:src/licitdata_research/utils/http.py` | **KEEP** | Pacing, backoff, Retry-After, errores lógicos, redacción y evidencia por petición |
| Motor de sincronización | `research-repo:src/licitdata_research/sync/{engine,state,adapters}.py` | **REFACTOR** | Interface/watermarks/dedupe reutilizables; `CheckpointState` JSON local no escala a múltiples procesos; usar estado DB |
| Verificación de documentos | `research-repo:src/licitdata_research/documents/verifier.py` | **KEEP** | Magic bytes, HTML de error, Content-Type, integridad, texto/OCR; corregir tmp fijo |
| Descarga streaming | `research-repo:src/licitdata_research/documents/streaming.py` | **KEEP** | Descarga a disco, SHA-256 incremental, límites, Range, inspección ZIP/RAR5 sin extraer |
| Pipeline OCDS de documentos | `research-repo:src/licitdata_research/documents/pipeline.py` | **KEEP** | Extrae referencias y deduplica; no ejecuta OCR |
| Scripts de investigación | `research-repo:scripts/*.py` | **DEFER** | Útiles para reproducir evidencia; no son código de producción; requieren red/autorización para sondas |
| Evidencia y muestras descargadas | `research-repo:samples/`, `evidence/` | **REMOVE** (de la migración) | 172 MB + 125 MB, documentos originales y respuestas crudas; datos personales/licencias no revisados |
| Documentación técnica previa | `legacy/licitdata/docs/` y `docs/` de `research-repo` | **REFACTOR** | Insumo de requisitos y ADR; reconciliar fases 0.1 vs 0.3 antes de adoptar |
| Frontend web | `legacy/licitdata/frontend/` | **REFACTOR** | SPA reutilizable; adaptar transporte/sesión/descargas/rutas para escritorio y multi-país |
| Backend Dockerfile | `legacy/licitdata/backend/Dockerfile` | **KEEP** | Base fijada, usuario no root, dependencias con hashes; actualizar contexto del monorepo |
| Frontend Dockerfile / nginx | `legacy/licitdata/frontend/Dockerfile`, `nginx.conf` | **REFACTOR** | Útil para web; considerar usuario no root y CSP para escritorio/API remota |
| Compose base/dev/prod | `docker-compose*.yml` | **REFACTOR** | Reproducible y con límites; retirar defaults/config de entorno original, añadir multi-país, evaluar separación de hosts |
| Observabilidad | `legacy/licitdata/observability/` | **REFACTOR** | Prometheus/Grafana/Loki/Alloy útil; sin alertas (LIM-17); adaptar métricas y variables por país |
| Backup/restore | `scripts/backup.sh`, `restore_test.sh`, `rehearsal_backup_externo.sh`, `instalar_cron_backup.sh` | **KEEP** | Ensayado en material previo; revisar rutas y cifrado externo |
| Plantillas de entorno y secretos de ejemplo | `legacy/licitdata/env.example`, `env.production.example`, `shared/config.py:15-18,80,115-117` | **REMOVE** de la plantilla productiva | Valores de desarrollo y NIT hardcodeado; no reutilizar; usar gestor de secretos |
| Capturas E2E y logo de terceros | `legacy/licitdata/frontend/e2e/__screenshots__/`, `frontend/public/brand/secop-ancp.png` | **DEFER** | Verificar datos personales/marcas antes de distribuir |
| `research-repo` `.gitignore` | `research-repo:.gitignore` | **REFACTOR** (en el repo de investigación, con autorización) | Faltan `.env*`, claves, credenciales, caches; no modificado |

## 12. Recomendaciones y orden de trabajo propuesto

1. **No borrar ninguna base todavía.** Mantener `legacy/licitdata/` como referencia y `research-repo` como laboratorio independiente; no migrar `samples/` ni `evidence/`.
2. **Resolver decisiones de arquitectura antes de código**: adoptar el modelo OCDS/provenance de `research-repo` y el contrato de conectores; decidir si la nueva ingesta vive en `services/ingestion/` y la extracción en `services/document-processing/`; registrar ADR con evidencia de esta auditoría.
3. **Primer refactor de mayor retorno**: extraer el núcleo reutilizable previo (`shared/errors.py`, `shared/security.py`, `shared/secrets.py`, `shared/totp.py`, `shared/csv_seguro.py`, `shared/logging.py`, `shared/metrics.py`, `modules/identidad`, `modules/auditoria`) con pruebas.
4. **Integrar adquisición**: adoptar `ProcurementConnector`/`RecordedClient`/normalización de `research-repo`; añadir al conector CO la paginación keyset y `SodaOfertas`; implementar persistencia DB de checkpoints en lugar del JSON local; mantener pruebas offline y `LR_LIVE=1` solo con autorización.
5. **Documentos**: combinar `documents/verifier.py` + `streaming.py` con `ExtractorTextos`; usar `pdftotext` solo como verificación y Tesseract como extracción, con límites y ruta temporal única; agregar offsets por página para citas exactas.
6. **IA**: conservar el módulo previo de validación/cifrado/prompt versionado; agregar interfaz de proveedor, parámetro de `base_url`/modelo para inferencia local futura, presupuesto/costo y pruebas de prompt injection. No descargar modelos ni ejecutar inferencia pagada sin autorización.
7. **Datos**: diseñar un esquema multi-país con clave compuesta, catálogos por país, moneda y zona horaria por fuente; decidir versionamiento de documentos; reconciliar retención/backups.
8. **Seguridad**: antes de publicar la rama o migrar código, corregir `.gitignore` de `research-repo` (con autorización), revisar capturas/logo, no migrar valores por defecto, y leer el informe privado de seguridad (fuera de Git).
