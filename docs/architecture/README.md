# Arquitectura

Estado: PROPOSED. La arquitectura preliminar separa adquisición, gestión de datos, procesamiento documental, inferencia, API y escritorio. La nube privada y una nube pública son entornos candidatos; los detalles operativos se conservan fuera de Git.

Antes de implementar: definir requisitos medibles, describir flujos, evaluar distribución de cargas, costos, seguridad, resiliencia y alternativas. Documentar diagramas versionables y ADR. No seleccionar tecnologías de forma automática.

No incluir IP públicas, topologías operativas sensibles ni secretos reales en diagramas o configuración.

Material de referencia: [correspondencia con el repositorio previo](LEGACY_MAPPING.md), [plan de migración selectiva del código de investigación](MIGRATION_PLAN.md) y [auditoría técnica integral](TECHNICAL_AUDIT.md) (todos PROPOSED; no constituyen aprobación de stack ni migración ejecutada).
