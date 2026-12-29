# Estado del proyecto

Base pública de coordinación. Solo se registran aquí avances autorizados; el trabajo académico privado se conserva fuera de Git.

## Alcance vigente

- Primera versión: Colombia, Paraguay, Uruguay y Perú.
- Chile y Ecuador: integraciones futuras, fuera del MVP inicial.
- Producto: escritorio gratuito como objetivo; código publicado sin licencia open source; cuotas de IA por definir.
- Investigación: arquitectura de nube híbrida y procesamiento documental inteligente; plataforma cliente como caso de aplicación.

## Estado de partida

| Área | Estado | Acción |
|---|---|---|
| Tesis original | Conservada fuera del repositorio; revisión privada inicial preparada | Definir reformulación con asesor/coautor |
| Investigación de fuentes | Repositorio independiente de investigación (fases 0.1–0.3) revisado: CO/PY/UY/PE con metadatos y documentos VERIFIED en muestras; CL READY_METADATA; EC BLOCKED. Licencias documentales NOT_VERIFIED; aplicación OAuth de PY registrada (credenciales/flujo sin validar); campaña de 72 h no completada | Ver [research/data-sources/README.md](research/data-sources/README.md); validar pendientes con autorización |
| Fuentes de cuatro países | CO, PY, UY y PE: `READY_DOCUMENTS` en investigación experimental. Implementación en LicitData: solo CO en el material previo; ningún país implementado en el monorepo nuevo | Decidir migración de conectores tras ADR; ver [docs/architecture/MIGRATION_PLAN.md](docs/architecture/MIGRATION_PLAN.md) |
| Tesis de título | Reformulación propuesta; manuscrito previo revisado en privado | Definir pregunta, objetivos y contribución con el asesor |
| PRD / arquitectura | Borradores PROPOSED creados en [docs/product/PRD.md](docs/product/PRD.md), [docs/architecture/LEGACY_MAPPING.md](docs/architecture/LEGACY_MAPPING.md) y [docs/architecture/MIGRATION_PLAN.md](docs/architecture/MIGRATION_PLAN.md) | Completar decisiones y ADR |
| Aplicación / Cloud / IA | Material previo importado como referencia en `legacy/licitdata/` | No comenzar despliegues sin ADR y autorización |
| Evaluación | Pendiente | Acordar protocolo, recursos y límites |

## P0-01 — Inventario de material previo

- **Estado:** inventario privado generado en modo lectura, fuera de Git (directorio local ignorado).
- **Repositorio previo inspeccionado:** 624 archivos clasificados; revisión y hashes conservados en el inventario privado fuera de Git.
- **Documentos de tesis:** manuscrito editable `.docx` y versión `.pdf` identificados y conservados fuera de Git; no se copió contenido al repositorio.
- **Nombres sensibles:** 7 rutas detectadas por nombre (contenido no leído) y excluidas de publicación por defecto.
- **Licencia del repo previo:** propietaria / "All rights reserved"; publicación requiere autorización expresa del propietario.
- **Listado autorizado:** aprobado por el propietario el 2026-12-29: todo el material rastreado del repositorio previo salvo lo excluido por `.gitignore`.
- **Importación:** 621 archivos rastreados copiados fielmente a `legacy/licitdata/` (sin `.git/` ni `.atl/`; hashes verificados). El manuscrito, el inventario privado y los directorios locales ignorados permanecen fuera de Git.
- **Verificación:** `legacy/licitdata/scripts/verificar_secretos.py --arbol` → “sin hallazgos” (exit 0).
- **Alcance:** material de referencia; no constituye stack aprobado ni servicio desplegado.
- **Plan:** ver [project/PHASE_PLAN.md](project/PHASE_PLAN.md).

## P0-02 — Evidencia de Fase 0 y resumen autorizado

- **Estado:** completa. Se revisó el repositorio independiente de investigación `research-repo` (rama `master`, commit `04acc5f5aba44c975473c33d460f042f9b879279`, 13 commits), fases 0.1, 0.2 y 0.3.
- **Manifiesto privado:** hashes SHA-256 de 1 424 archivos rastreados de `research-repo` y de las evidencias seleccionadas, fuera de Git.
- **Resultados consolidados:** CO, PY, UY y PE con metadatos y documentos experimentales verificados (`READY_DOCUMENTS`); CL con metadatos verificados y documentos bloqueados por reCAPTCHA Enterprise (`READY_METADATA`); EC bloqueado en hosts oficiales (`BLOCKED`).
- **Distinción verificada:** la validación experimental de una fuente no equivale a implementación en LicitData. El material previo `legacy/licitdata/` implementa solo Colombia/SECOP II; PY, UY y PE solo tienen conectores experimentales en `research-repo`, y el monorepo nuevo no implementa ninguno todavía.
- **Pruebas del `research-repo`:** `uv run pytest -q` → 118 passed, 6 skipped (integración viva omitida; no se ejecutó con `LR_LIVE=1`).
- **Resumen autorizado:** [research/data-sources/README.md](research/data-sources/README.md).
- **Original:** preservado fuera de Git.

## P0-03 — Pendientes de fuentes

- **Estado:** parcial / bloqueada por autorización externa y verificación de licencias.
- **Fuentes verificadas experimentalmente:** CO (Socrata SECOP II + archivo `dmgg-8hin`), PY (DNCP API v3 OCDS), UY (ARCE OCDS con fusión de releases), PE (OECE OCDS + Alfresco). CL solo metadatos; EC bloqueado.
- **Sincronización:** CO por watermark `fecha_carga`; PY por ventana `fecha_desde`/`fecha_hasta`; UY parcial (ventana rodante de 500 releases + feed mensual, sin cursor, deduplicación `id_compra+release_id`); PE por `publishedDate`. En `legacy/licitdata/` solo existe sincronización CO (`SYNC_DIAS_ATRAS=2`, `SYNC_INTERVAL_HOURS=24`).
- **OAuth PY:** aplicación **OpenLicitData registrada en DNCP**; **credenciales y flujo OAuth aún no validados** (estado corregido; no se ejecutaron llamadas con token). Sin OAuth el límite anónimo es 15 llamadas/minuto; el token dura 15 minutos.
- **Licencias documentales:** **NOT_VERIFIED** en CO, PY, UY y PE. Licencias de metadatos verificadas: CO CC BY-SA 4.0; PY CC BY 4.0; UY Licencia de Datos Abiertos – Uruguay v0.1; PE CC BY 4.0.
- **Campaña continua de 72 h:** **no completada**. Solo se ejecutó una prueba corta de 2 ciclos/2 exitosos (10 peticiones HTTP, 89 procedimientos nuevos, 0 errores, 650 285 bytes). Script preparado: `scripts/p3_campaign.py start --hours 72 --interval 1800` en `research-repo`.
- **Otras validaciones pendientes:** descarga masiva CSV/XLSX de PE; documentos > 6 MB de PY; caché persistente/cursor de UY; User-Agent de navegador en CO; solicitudes institucionales a ChileCompra y SERCOP; prueba Apify opcional no autorizada (máximo propuesto USD 1,62, tope USD 5,00).
- **Seguridad/publicación:** `research-repo` tiene 1 424 archivos rastreados; escaneo de credenciales en 1 254 archivos de texto: 0 coincidencias. `samples/` (172 MB) y `evidence/` (125 MB) no se migraron.
- **Límites técnicos del material previo:** documentados en `legacy/licitdata/docs/02-requirements/limitations-and-future-work.md` y `legacy/licitdata/backend/src/licitdata/shared/config.py`.

## P0-04 a P0-07

- **P0-04:** pendiente de asesor/coautor. Revisión privada del manuscrito preparada; no se publicó contenido inédito.
- **P0-05:** borrador PROPOSED del PRD en `docs/product/PRD.md`, con MVP, cuotas heredadas como propuestas, privacidad y criterios de salida; decisiones abiertas.
- **P0-06:** protocolo PROPOSED en `research/literature-review/PROTOCOL.md`; sin referencias inventadas.
- **P0-07:** correspondencia con el material previo en `docs/architecture/LEGACY_MAPPING.md` y plan de migración selectiva del código de investigación en `docs/architecture/MIGRATION_PLAN.md`; stack y ADR siguen pendientes de aprobación.

## Auditoría técnica integral (2026-12-29)

- **Estado:** completa, sin implementar la nueva arquitectura. Resultado en [docs/architecture/TECHNICAL_AUDIT.md](docs/architecture/TECHNICAL_AUDIT.md).
- **Alcance:** backend previo (`legacy/licitdata/backend`), frontend previo (`legacy/licitdata/frontend`), adquisición de datos (`research-repo`), procesamiento documental, IA, datos/almacenamiento, infraestructura Cloud, seguridad y pruebas.
- **Backend:** monolito modular de 12 módulos; 0 ciclos de importación a nivel de archivo, 2 dependencias mutuas de paquete (`analisis<->documentos`, `ia<->configuracion_ia`); `ruff` sin errores en fuente, pruebas, scripts y migraciones.
- **Frontend:** React 19 + Vite + TypeScript estricto + TanStack Query + Ant Design; SPA reutilizable; requiere adaptación de sesión/CORS/cookies/rutas/descargas para escritorio (Tauri 2 o Electron no decididos).
- **Adquisición de datos:** `research-repo` es la base del contrato multi-país y normalización OCDS; para SECOP II debe combinarse con paginación keyset, oferentes `hgi6-6wh3` y persistencia PostgreSQL del backend previo. PY/UY/PE solo tienen conectores experimentales en `research-repo`, no implementados en LicitData.
- **Documentos:** combinar `documents/verifier.py` y `documents/streaming.py` de `research-repo` con el extractor/OCR previo.
- **IA:** conservar cliente común, cifrado de claves, validación y citas del backend previo; faltan abstracción de proveedor, inferencia local, presupuesto/costo por análisis y evaluación de calidad.
- **Datos:** esquema PostgreSQL actual es de un solo país (`licitaciones.codigo_externo UNIQUE` sin país/fuente/OCID); se requiere rediseño multi-país.
- **Seguridad:** sin credenciales reales detectadas en archivos rastreados; escáner de secretos del material previo sin hallazgos y 0 coincidencias en 1 254 archivos de texto de `research-repo`. Detalle sensible fuera de Git.
- **Pruebas ejecutadas:** `ruff` del backend previo (0 errores); `research-repo` `uv run pytest -q` → 118 passed, 6 skipped; controles del monorepo nuevo verificados con `check_workspace`, `unittest` y `git diff --check`.
- **No ejecutado:** pruebas unitarias de `legacy` (faltan dependencias locales sin instalar por red), frontend (sin `node_modules`), auditoría de dependencias, pruebas vivas.

Mantener credenciales, originales, ubicaciones privadas y resultados inéditos fuera del repositorio público. La privacidad, licencias, financiación y permisos son condiciones de publicación, no logros ya verificados.
