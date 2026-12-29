# Backlog inicial

Estado inicial: pendiente, salvo lo documentado como resultado previo en PROJECT_STATUS.md.

| ID | Prioridad | Tarea | Criterio de aceptación | Estado |
|---|---|---|---|---|
| P0-01 | P0 | Inventariar tesis y repositorios previos | Inventario privado de rutas y revisiones; listado de archivos autorizados para publicar; secretos excluidos | Completa: inventario privado; listado aprobado por propietario; 621 archivos rastreados importados a `legacy/licitdata/`; hashes y escaneo de credenciales sin hallazgos |
| P0-02 | P0 | Revisar evidencia de Fase 0 y preparar resumen autorizado | Manifiesto privado con hashes/revisiones y fuentes; resúmenes autorizados; original preservado | Completa: revisadas fases 0.1–0.3 del `research-repo` (commit `04acc5f5`); manifiesto privado de 1 424 archivos rastreados; consolidado CO/PY/UY/PE en `research/data-sources/README.md`; original preservado |
| P0-03 | P0 | Cerrar pendientes de fuentes | OAuth PY validado (si autorizado), sincronización, licencias y límites documentados; bloqueos explícitos | Parcial / bloqueada: CO/PY/UY/PE validados experimentalmente (metadatos y documentos); sincronización documentada por país; aplicación OAuth PY registrada en DNCP (credenciales/flujo sin validar); licencias documentales NOT_VERIFIED; campaña 72 h no completada; bloqueos explícitos en `research/data-sources/README.md` |
| P0-04 | P0 | Reformular Capítulo I | Título, problema, objetivos, alcance y criterios acordados con asesor/coautor | Pendiente de asesor/coautor; revisión privada del manuscrito previo preparada |
| P0-05 | P0 | Elaborar PRD | MVP, cuotas, costos, privacidad, criterios de salida | Borrador PROPOSED en `docs/product/PRD.md`; requiere revisión y aprobación |
| P0-06 | P0 | Actualizar estado del arte | Protocolo, referencias verificadas y matriz de antecedentes | Protocolo PROPOSED en `research/literature-review/PROTOCOL.md`; referencias pendientes |
| P0-07 | P0 | Diseñar arquitectura y metodología | ADR aceptados y matriz de requisitos medibles | Auditoría técnica integral en `docs/architecture/TECHNICAL_AUDIT.md`; correspondencia previa y plan de migración en `docs/architecture/LEGACY_MAPPING.md` y `MIGRATION_PLAN.md`; ADR pendientes de aprobación; nueva arquitectura no implementada |
| P1-01 | P1 | Validar campaña continua | Protocolo autorizado, límites y evidencia real; distinguir simulación | Pendiente |
| P1-02 | P1 | Implementar MVP | Servicios y cliente mínimos, pruebas locales e integración | Pendiente |
| P1-03 | P1 | Evaluar arquitectura | Experimentos comparativos reproducibles y análisis crítico | Pendiente |
| P2-01 | P2 | Publicar beta | Permisos, licencias, seguridad y presupuesto confirmados | Pendiente |

La prioridad P0 indica dependencia del trabajo científico, no autorización automática para operar servicios externos.
