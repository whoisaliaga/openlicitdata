# Plan de migración selectiva del código de investigación

Estado: **PROPOSED — no ejecutado**. No se migró código del repositorio independiente de investigación en esta tarea.

Fuente analizada: repositorio independiente `research-repo`, rama `master`, commit `04acc5f5aba44c975473c33d460f042f9b879279` (13 commits). Referencias con prefijo `research-repo:`.

## 1. Criterio de selección

Se clasifica cada componente como:

- **REUSE**: copiar/adaptar con pruebas automatizadas y contratos estables.
- **ADAPT**: reutilizar solo la parte técnica tras reconciliar con el material previo `legacy/licitdata/`.
- **DEFER**: esperar decisión de alcance o autorización.
- **EXCLUDE**: no migrar al repositorio público.

Criterios de inclusión: utilidad multi-país directa, pruebas unitarias offline existentes, ausencia de credenciales y datos personales embebidos, y compatibilidad conceptual con `services/` (`ingestion`, `document-processing`) o `research/`.

## 2. Inventario de componentes reutilizables

| Componente | Origen en `research-repo` | Responsabilidad | Destino candidato | Decisión | Evidencia / pruebas |
|---|---|---|---|---|---|
| Contrato de conectores | `src/licitdata_research/connectors/base.py` | `ProcurementConnector` (`authenticate`, `health_check`, `search_procurements`, `get_procurement`, `list_documents`), `ConnectorCapabilities`, `CapabilityNotSupported` | `services/ingestion/` | **REUSE** | interfaz común; base para adaptar conectores |
| Normalización OCDS común | `src/licitdata_research/connectors/common.py` | `ocds_to_procurement`, `extract_compiled_release`, `merge_ocds_releases` | `services/ingestion/` (dominio/normalización) | **REUSE** | `tests/unit/test_p3_streaming_merge_connectors.py` |
| Conector Colombia | `src/licitdata_research/connectors/colombia/secop_socrata.py` | `ColombiaSecopConnector`, `normalize_process`, `normalize_contract`, `_documents_from_dataset` | `services/ingestion/` | **ADAPT** | ya existe implementación CO en `legacy/licitdata/backend`; evitar duplicar y reconciliar modelos |
| Conector Paraguay | `src/licitdata_research/connectors/paraguay/dncp_ocds.py` | `ParaguayDncpConnector` (search/processes, OCDS record, documentos) | `services/ingestion/` | **REUSE** (tras ADR) | `tests/unit/test_connectors_parsing.py`; aplicación OAuth registrada en DNCP, credenciales y flujo pendientes de validar |
| Conector Uruguay | `src/licitdata_research/connectors/uruguay/arce_ocds.py` | `UruguayArceConnector`, `parse_rss`, fusión de releases y caché por URL | `services/ingestion/` | **REUSE** (tras ADR) | requiere fusión de releases y caché persistente |
| Conector Perú | `src/licitdata_research/connectors/peru/oece_ocds.py` | `PeruOeceConnector`, `list_files`, documentos OCDS | `services/ingestion/` | **REUSE** (tras ADR) | `tests/unit/test_connectors_parsing.py`; manejo de 403 lógico |
| Conectores Chile/Ecuador | `connectors/chile/mercadopublico_ocds.py`, `mercadopublico.py`, `ecuador/sercop.py` | OCDS anónimo Chile; conector Ecuador bloqueado | — | **DEFER** | fuera del alcance inicial (ADR-002); Chile solo metadatos |
| Modelo de dominio | `src/licitdata_research/normalization/models.py` | `Provenance`, `Country`, `DataSource`, `Procurement`, `Document`, `Item`, `Lot`, `Buyer`, `Supplier`, `Award`, `Contract`, `IngestionRun`, `AIAnalysis`, `SourceRecord`, `ProcurementCommonFields` | `services/api/` o paquete compartido de dominio | **REUSE** (revisar contrato con modelo previo) | `tests/unit/test_models_and_schemas.py` |
| Normalizadores | `src/licitdata_research/normalization/mappers.py` | `normalize_date`, `normalize_currency`, `normalize_status`, `normalize_method`, `normalize_category`, `normalize_country`, `dedupe_key` | `services/ingestion/` | **REUSE** | `tests/unit/test_mappers.py` |
| Esquemas y validación | `schemas/*.json`, `src/licitdata_research/validation/schema.py` | `procurement.schema.json`, `document.schema.json`, `source.schema.json`; `validate_procurement`, `validate_document`, `validate_source` | `services/ingestion/` / `research/` | **REUSE** | `scripts/generate_schemas.py`; pruebas de modelos |
| Motor de sincronización | `src/licitdata_research/sync/engine.py`, `state.py` | `SyncAdapter`, `SyncItem`, `SyncRunResult`, `CheckpointState`; watermarks, `payload_hash`, `mark_seen`, `mark_document`, guardado atómico, versión, recuperación de `active_run` | `services/ingestion/` | **REUSE** | `tests/unit/test_incremental_sync.py` |
| Adaptadores de sincronización | `src/licitdata_research/sync/adapters.py` | `ColombiaDocumentsAdapter`, `ParaguayProcessesAdapter`, `UruguayReleasesAdapter`, `PeruReleasesAdapter`, `ChileOcdsAdapter` | `services/ingestion/` | **ADAPT** | conectar con conectores y configuración; pruebas simuladas INC03–INC10 |
| Pipeline documental | `src/licitdata_research/documents/pipeline.py` | `extract_ocds_documents`, `classify_document_type`, `format_from_url`, `select_sample`, `verify_payload` | `services/document-processing/` | **REUSE** | `tests/unit/test_p2_documents_pipeline.py` |
| Verificador de documentos | `src/licitdata_research/documents/verifier.py` | `sniff_format`, `pdf_page_count`, `pdf_text_layer` (usa `pdftotext` si está disponible), `verify_download`; rechaza HTML de error, valida magic bytes y SHA-256 | `services/document-processing/` | **REUSE** | `tests/unit/test_documents_and_http.py` |
| Streaming y archivos | `src/licitdata_research/documents/streaming.py` | `size_category`, `detect_format`, `inspect_zip_archive`, `inspect_rar5_archive`, `inspect_archive`; descarga con SHA-256 incremental y guardas de bombas ZIP | `services/document-processing/` | **REUSE** | `tests/unit/test_p3_streaming_merge_connectors.py` |
| Cliente HTTP y evidencia | `src/licitdata_research/utils/http.py` | `RecordedClient`, `AsyncRecordedClient`, `EvidenceStore`, `ResponseRecord`, `redact`, `redact_url`, `logical_error`, `is_transient_error`; reintentos, backoff, `Retry-After`, pacing | `services/ingestion/` (harness de ingesta) | **REUSE** | `tests/unit/test_documents_and_http.py` |
| Configuración | `configs/countries.yaml`, `sources.yaml`, `research.yaml` | Registro de fuentes, parámetros de protocolo, límites y mecanismos | `research/data-sources/` o `services/ingestion/` | **ADAPT** | detectado desfase: `countries.yaml`/`sources.yaml` conservan valores de fase 0.1 en algunos campos (p. ej. licencia UY y estado OCDS Chile); reconciliar con `results/phase3/` antes de usar |
| Sondas y scripts de fase 0.1 | `scripts/probe_endpoints.py`, `scripts/consolidate_evidence.py` | Ejecución y consolidación de T01–T12 | `research/data-sources/` | **REUSE** (consolidación) | no ejecutar sin autorización: hace llamadas externas |
| Scripts documentales fase 0.2 | `scripts/p2_colombia_documents.py`, `p2_paraguay_documents.py`, `p2_peru_documents.py`, `p2_uruguay_documents.py`, `p2_consolidate.py` | Recolección documental acotada y consolidación | `research/data-sources/` | **REUSE** con autorización | requiere red si se ejecutan |
| Scripts fase 0.3 | `scripts/p3_colombia_consolidation.py`, `p3_uruguay_consolidation.py`, `p3_paraguay_scenarios.py`, `p3_large_document_benchmark.py`, `p3_incremental_sync.py`, `p3_campaign.py`, `p3_licensing.py`, `p3_consolidate.py` | Consolidación, escenarios, benchmark, sincronización, campaña 72 h, licencias | `research/data-sources/` | **ADAPT** | `p3_campaign.py` no ejecutado en 72 h; los demás requieren red si se ejecutan |
| Generadores de reportes | `scripts/build_reports.py`, `p2_build_reports.py`, `p3_build_reports.py`, `p3_verify_deliverables.py` | D01–D03 y 13 informes de fase 3 | `research/data-sources/` | **DEFER** | los PDF/XLSX generados son artefactos a revisar antes de publicar |
| Pruebas unitarias | `tests/unit/` | 118 pruebas en verde, sin red | junto al código migrado | **REUSE** | `uv run pytest -q` → 118 passed, 6 skipped |
| Pruebas de integración vivas | `tests/integration/test_live_smoke.py` | 6 pruebas opt-in con `LR_LIVE=1` contra endpoints públicos | `experiments/` o tests opt-in | **DEFER** | no ejecutar sin autorización; skipped por defecto |

## 3. Elementos excluidos de la migración inmediata

| Material | Motivo |
|---|---|
| `samples/` (172 MB, 96 archivos descargados de entidades) | Documentos originales de terceros; pueden tener datos personales y licencia no verificada |
| `evidence/` (125 MB de peticiones, respuestas crudas, metadatos y logs) | Evidencia bruta; no revisada para publicación; puede contener datos personales o URLs externas |
| `.venv/`, `.atl/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/` | Caché local no versionable |
| `reports/D01_*.pdf`, `reports/D02_*.xlsx`, `reports/phase3/*.md` | Defer: resúmenes generados que deben revisarse antes de publicar |
| `scripts/p3_apify_run.py` y cualquier ejecución pagada de Apify | Requiere autorización y no fue ejecutado |

## 4. Correspondencia con el material previo `legacy/licitdata/`

| Tema | Material previo | Investigación independiente | Recomendación |
|---|---|---|---|
| Ingesta Colombia | `backend/src/licitdata/modules/ingesta/` (Socrata, `p6dx-8zbt`) | `connectors/colombia/secop_socrata.py` + `sync/adapters.py` | No duplicar: evaluar si se incorpora solo el harness de evidencia/pruebas y la validación documental; el conector CO previo ya existe |
| Documentos Colombia | `modules/documentos/infrastructure/archivos.py` (`dmgg-8hin`, `hgi6-6wh3`) | `connectors/colombia/secop_socrata.py`, `documents/verifier.py` | Reutilizar verificación de magic bytes/hash y la descarga con User-Agent de navegador; comparar límites |
| Paraguay, Uruguay, Perú | Sin implementación (búsqueda de DNCP/ARCE/SEACE/OECE sin coincidencias en `legacy/licitdata/`) | Conectores, adaptadores y normalización OCDS | Migrar primero a `services/ingestion/` con feature flags y fixtures offline |
| Modelo de datos | Tablas/read model propios de LicitData (`backend/migrations/`) | Modelo OCDS interno + `Procurement`/`Document`/`Provenance` | Revisar solapamiento mediante ADR antes de cambiar el modelo vigente |
| Documentos | Extractor PDF/OCR (`modules/analisis/application/extractor.py`) | `documents/verifier.py` y `streaming.py` | Integrar solo capacidades faltantes (magic bytes, categorías de tamaño, inspección ZIP/RAR5) |

## 5. Secuencia de migración propuesta

1. **Fase A — decisión de arquitectura (pendiente):** ADR que decida si el código de investigación entra como paquete compartido, dentro de `services/ingestion/` y `services/document-processing/`, o ambos.
2. **Fase B — núcleo sin red:** migrar `normalization/models.py`, `normalization/mappers.py`, `validation/`, `schemas/*.json`, `connectors/base.py`, `connectors/common.py`, `utils/http.py` (harness de evidencia) y sus pruebas unitarias. Verificar:
   - `uv run pytest -q` → 118 passed, 6 skipped (o subconjunto equivalente)
   - `python3 scripts/check_workspace.py`
   - `python3 -m unittest discover -s tests -v`
   - `git diff --check`
3. **Fase C — document processing:** migrar `documents/pipeline.py`, `verifier.py`, `streaming.py` y pruebas. No descargar nuevos documentos durante la migración.
4. **Fase D — sincronización:** migrar `sync/engine.py`, `sync/state.py` y adaptadores, con fixtures en memoria; preservar la distinción `real` vs `SIMULATED_FIXTURE` de la evidencia.
5. **Fase E — conectores:** PY, UY y PE primero (no tienen equivalente en el material previo); CO solo después de comparar con la implementación existente. Mantener pruebas vivas deshabilitadas salvo `LR_LIVE=1` y autorización expresa.
6. **Fase F — configuración y scripts:** reconciliar `configs/*.yaml` con `results/phase3/`; adaptar `scripts/p3_campaign.py` y las sondas a rutas del monorepo; no copiar `evidence/` ni `samples/`.
7. **Fase G — validación pendiente:** OAuth PY, licencias documentales, campaña de 72 h y descargas masivas de PE solo cuando el investigador lo autorice y con límites definidos.

## 6. Bloqueos que impiden cerrar la migración ahora

- Aprobación de ADR de arquitectura/stack en este monorepo.
- OAuth de Paraguay: aplicación registrada en DNCP, credenciales y flujo OAuth aún no validados.
- Licencias de documentos CO/PY/UY/PE (`NOT_VERIFIED`).
- Campaña continua de 72 h no completada.
- Revisión de datos personales y permisos de publicación sobre muestras y evidencia bruta.
- Decisión sobre Chile/Ecuador (fuera del alcance inicial).
