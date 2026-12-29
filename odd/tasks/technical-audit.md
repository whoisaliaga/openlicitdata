# Technical audit of legacy LicitData and data-research repository

Feature branch: `docs/p0-01-import-inventory`

## Specs

- **S1:** Update Paraguay status: application already registered in DNCP; credentials and OAuth flow not yet validated.
- **S2:** Identify and document `.gitignore` deficiencies of the research repository without modifying it.
- **S3:** Identify inconsistencies between phase 0.1 and phase 0.3 configurations.
- **S4:** Reconcile document metrics, distinguishing references, files, HTML pages, download attempts, valid downloads and processable documents.
- **S5:** Audit backend: architecture, responsibilities, coupling, quality, circular dependencies, API contracts, exceptions, async processing, concurrency, transactions, consistency, idempotency, performance, horizontal scaling, and modules reusable without major changes.
- **S6:** Audit frontend: React/Vite architecture, components, state, API consumption, authentication, dependencies, code quality, accessibility, Tauri 2/Electron compatibility and UI reuse; do not select a framework.
- **S7:** Audit data acquisition: contracts, OCDS normalization, models, pagination, checkpoints, incremental sync, deduplication, rate limiting, retries/backoff, HTTP errors, provenance, CO/PY/UY/PE compatibility, and a specific SECOP II comparison with a justified base choice.
- **S8:** Audit document processing: downloads, format validation, streaming, limits, extraction, OCR, PDF/DOCX/XLSX/ZIP/RAR, hashes, malicious-file protection, CPU/memory, parallel processing, failure recovery, per-document/page traceability, and overlap between projects.
- **S9:** Audit AI: provider integration/abstraction, prompts, validation, structured extraction, context, tokens, cache, quotas, prompt injection, local inference compatibility, separation from backend, observability and quality; distinguish implemented from proposed; do not download models or run paid inference.
- **S10:** Audit data/storage: PostgreSQL schemas, migrations, indexes, relational models, objects/MinIO/Redis, referential integrity, multinational IDs, OCDS compatibility, document versioning, retention, backup/recovery, and changes for four countries.
- **S11:** Audit cloud infrastructure: Dockerfiles, Compose, networks, services, persistence, observability, automation, portability, resource management, security, reproducibility, hybrid cloud distribution, and environment-specific items not to migrate; do not deploy.
- **S12:** Perform a static local security review and keep sensitive findings in a private report outside Git; do not publish secret values or vulnerability details.
- **S13:** Audit tests: unit, integration, e2e, fixtures, mocks, measurable coverage, reproducibility, external dependencies, and critical gaps; run only safe local tests without external services, deployment or spending; do not invent coverage metrics.
- **S14:** Classify each component as `KEEP`, `REFACTOR`, `REPLACE`, `REMOVE` or `DEFER` and justify with code evidence.
- **S15:** Do not implement the new architecture. Deliver verdict, matrix 12 and recommendations.

## Tasks

| ID | Specs | Task | Route | Commit |
|---|---|---|---|---|
| T1 | S1-S4 | Preliminary corrections: Paraguay OAuth, research `.gitignore`, phase 0.1/0.3 config drift, document metric reconciliation | inline | `49cf9f1` |
| T2 | S5 | Backend audit including static import graph, modules, contracts, concurrency and reusable modules | inline | `49cf9f1` |
| T3 | S6 | Frontend audit including React/Vite, auth, accessibility and desktop compatibility | inline | `49cf9f1` |
| T4 | S7-S8 | Data acquisition and document-processing audits, including SECOP II comparison | inline | `49cf9f1` |
| T5 | S9-S11 | AI, data/storage and cloud infrastructure audits | inline | `49cf9f1` |
| T6 | S12-S14 | Security review, private sensitive report and evidence-based decision matrix | inline | `49cf9f1` |
| T7 | S13 | Test audit and safe local controls | inline | `49cf9f1` |
| T8 | S15 | Write public audit, update project docs, commit and push | inline | `49cf9f1` |

## Log

- L1 (user, verbatim): "# OpenLicitData — Auditoría técnica integral

## 1. Contexto

Hemos completado la consolidación de las investigaciones correspondientes a las fases 0.1, 0.2 y 0.3.

Actualmente contamos con dos bases de trabajo:

- LicitData original, importado en `legacy/licitdata/`.
- OpenLicitData Data Research, repositorio independiente previamente identificado.

El objetivo de esta tarea es realizar una auditoría técnica exhaustiva de ambos proyectos para determinar qué componentes debemos conservar, refactorizar, reemplazar o eliminar de la futura arquitectura.

No debes implementar todavía la nueva arquitectura.

## 2. Correcciones preliminares

Antes de iniciar la auditoría:

- Actualiza el estado de Paraguay: la aplicación OpenLicitData ya fue registrada en DNCP. Las credenciales y el flujo OAuth todavía no han sido validados.
- Identifica y documenta las deficiencias del `.gitignore` del repositorio de investigación. No modifiques ese repositorio sin autorización.
- Identifica inconsistencias entre las configuraciones de las fases 0.1 y 0.3.
- Reconcilia las métricas documentales, diferenciando referencias, archivos, páginas HTML, intentos de descarga, descargas válidas y documentos procesables.

## 3. Auditoría del backend

Evalúa:

- Arquitectura y patrones de diseño.
- Separación de responsabilidades.
- Acoplamiento entre módulos.
- Calidad y mantenibilidad del código.
- Dependencias circulares.
- Contratos de API.
- Manejo de excepciones.
- Procesamiento asíncrono.
- Gestión de concurrencia.
- Transacciones y consistencia.
- Idempotencia.
- Rendimiento potencial y cuellos de botella.
- Capacidad de escalamiento horizontal.

Determina qué módulos pueden reutilizarse sin modificaciones importantes.

## 4. Auditoría del frontend

Evalúa:

- Arquitectura React y Vite.
- Organización de componentes.
- Gestión de estado.
- Consumo de APIs.
- Autenticación.
- Dependencias.
- Calidad de código.
- Accesibilidad.
- Compatibilidad potencial con Tauri 2 y Electron.
- Reutilización de la interfaz para una aplicación de escritorio.

No selecciones todavía el framework definitivo.

## 5. Auditoría de adquisición de datos

Compara los conectores de ambos proyectos.

Evalúa:

- Contratos e interfaces.
- Normalización OCDS.
- Modelos de dominio.
- Paginación.
- Checkpoints.
- Sincronización incremental.
- Deduplicación.
- Rate limiting.
- Reintentos y backoff.
- Manejo de errores HTTP.
- Trazabilidad y procedencia.
- Compatibilidad con Colombia, Paraguay, Uruguay y Perú.

Realiza una comparación específica entre las dos implementaciones de SECOP II.

Identifica cuál debería utilizarse como base y justifica tu recomendación mediante evidencia del código.

## 6. Auditoría de procesamiento documental

Evalúa:

- Descarga de archivos.
- Validación de formatos.
- Streaming.
- Límites de tamaño.
- Extracción de texto.
- OCR.
- PDF, DOCX, XLSX, ZIP y RAR.
- Integridad mediante hashes.
- Protección contra archivos maliciosos.
- Consumo potencial de CPU y memoria.
- Procesamiento paralelo.
- Recuperación ante fallos.
- Trazabilidad por documento y página.

Identifica solapamientos entre ambos proyectos.

## 7. Auditoría de inteligencia artificial

Evalúa:

- Integración con proveedores de modelos.
- Abstracción de proveedores.
- Gestión de prompts.
- Validación de respuestas.
- Extracción estructurada.
- Gestión del contexto.
- Consumo de tokens.
- Caché.
- Cuotas.
- Protección frente a prompt injection documental.
- Compatibilidad potencial con inferencia local.
- Posibilidad de separar la inferencia del backend.
- Observabilidad y evaluación de calidad.

Diferencia las capacidades implementadas de las capacidades propuestas.

No descargues modelos ni ejecutes inferencias pagadas.

## 8. Auditoría de datos y almacenamiento

Evalúa:

- Esquemas PostgreSQL.
- Migraciones.
- Índices.
- Modelos relacionales.
- Almacenamiento de objetos.
- MinIO.
- Redis.
- Integridad referencial.
- Identificadores multinacionales.
- Compatibilidad con OCDS.
- Versionamiento de documentos.
- Retención de información.
- Copias de seguridad y recuperación.

Identifica los cambios necesarios para soportar los cuatro países.

## 9. Auditoría de infraestructura Cloud

Evalúa:

- Dockerfiles.
- Docker Compose.
- Redes.
- Configuración de servicios.
- Persistencia.
- Observabilidad.
- Prometheus.
- Grafana.
- Loki.
- Automatización.
- Portabilidad.
- Gestión de recursos.
- Seguridad.
- Reproducibilidad.
- Capacidad potencial de distribución entre nube privada y pública.

Identifica dependencias del entorno original y configuraciones que no deben migrarse.

No despliegues infraestructura.

## 10. Auditoría de seguridad

Realiza una revisión estática y local de:

- Credenciales y secretos.
- Archivos rastreados que deberían estar excluidos.
- Configuraciones sensibles.
- Autenticación y autorización.
- Aislamiento entre usuarios.
- Gestión de sesiones.
- Validación de entradas.
- Riesgos de inyección.
- Procesamiento de archivos no confiables.
- Dependencias y vulnerabilidades conocidas, cuando exista información local verificable.
- Licencias de dependencias.
- Exposición accidental de información.

No publiques valores de secretos ni detalles sensibles de vulnerabilidades. Conserva esos hallazgos en un informe privado fuera de Git.

## 11. Auditoría de pruebas

Evalúa:

- Pruebas unitarias.
- Pruebas de integración.
- Pruebas end-to-end.
- Fixtures.
- Mocks.
- Cobertura, cuando pueda medirse.
- Reproducibilidad.
- Dependencias externas.
- Casos críticos sin cobertura.

Ejecuta únicamente pruebas locales seguras que no requieran servicios externos, despliegues ni gastos.

No inventes métricas de cobertura.

## 12. Matriz de decisiones

Clasifica cada componente relevante mediante una de las siguientes categorías:

- KEEP: conservar.
- REFACTOR: reutilizar con modificaciones.
- REPLACE: sustituir.
- REMOVE: excluir de la futura arquitectura.
- DEFER: diferir hasta contar con una decisión o evidencia suficiente."

- L2 (tool evidence): legacy import revision `6c7e2881cd4852db4f06ed3aa3a275c76502aa0b`; research repo `master` commit `04acc5f5aba44c975473c33d460f042f9b879279`; research secret scan 0 hits across 1 254 text files; research tests 118 passed, 6 skipped; legacy ruff clean.
