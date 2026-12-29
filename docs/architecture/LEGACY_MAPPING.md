# Correspondencia con el material previo

Estado: **PROPOSED**, análisis de referencia. El material importado en `legacy/licitdata/` no define por sí solo el stack ni la arquitectura del monorepo nuevo; cada decisión debe justificarse en un ADR.

## Mapa de ubicaciones

| Área nueva candidata | Material previo | Responsabilidad observada | Observaciones |
|---|---|---|---|
| `services/api/` | `legacy/licitdata/backend/src/licitdata/` (FastAPI, monolito modular) | API HTTP, autenticación, autorización, cuotas, auditoría | El previo es un monolito modular con capas `domain`, `application`, `infrastructure`, `api` |
| `services/ingestion/` | `backend/src/licitdata/modules/ingesta/`, `modules/ofertas/`, `modules/documentos/infrastructure/archivos.py` | Ingesta SECOP II, oferentes e índice de documentos | Solo Colombia/SECOP II en el material previo |
| `services/document-processing/` | `backend/src/licitdata/modules/documentos/`, `modules/analisis/application/extractor.py` | Descarga segura, extracción PDF/OCR/DOCX/XLSX/ZIP | Revisar límites y uso de Tesseract/Poppler |
| `services/ai-inference/` | `backend/src/licitdata/modules/ia/`, `modules/configuracion_ia/` | Cliente de proveedores OpenAI-compatible, prompts, validación de salida, claves híbridas | No hay servicio de inferencia local implementado |
| `apps/desktop/` | `legacy/licitdata/frontend/` (React/Vite, web) | Interfaz de usuario | El previo es una SPA web; el cliente de escritorio requiere decisión de framework |
| `infrastructure/` | `docker-compose*.yml`, `observability/`, `scripts/` | Compose, Prometheus/Grafana/Loki/Alloy, backups y scripts operativos | No desplegar ni provisionar recursos sin autorización |
| `research/` | `docs/01-introduction/`, `docs/06-data/`, `docs/07-api/` | Contexto, fuentes, datos y contratos | Mantener resultados inéditos fuera de Git |
| `experiments/` | `docs/08-quality/`, pruebas del backend/frontend | Calidad, pruebas y evidencia | Requiere adaptar protocolos al monorepo nuevo |

## Decisiones técnicas que siguen pendientes de ADR

- Framework y arquitectura del cliente de escritorio (el material previo usa React 19 + Vite, web).
- Distribución definitiva entre `services/api/`, `services/ingestion/`, `services/document-processing/` y `services/ai-inference/`; el previo es un monolito modular.
- Base de datos, almacenamiento de objetos, colas/caché y proveedor de IA (el previo usa PostgreSQL 16, MinIO, Redis y proveedores OpenAI-compatible; no hay ADR aceptado en este monorepo).
- Estrategia multi-país (Paraguay, Uruguay, Perú) y contratos de fuentes.
- Estrategia de inferencia en nube privada/pública y sus métricas.

## Evidencia base

- `legacy/licitdata/docs/12-development/repository-layout.md`
- `legacy/licitdata/docs/03-architecture/containers.md`
- `legacy/licitdata/docs/04-design-decisions/index.md`
- `legacy/licitdata/README.md`
- `legacy/licitdata/LICENSE` (propietaria / “All rights reserved”)
