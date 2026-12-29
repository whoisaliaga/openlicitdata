# PRD — OpenLicitData (borrador)

Estado: **PROPOSED**, no es una especificación aprobada. Este borrador se apoya en el material previo importado en `legacy/licitdata/` (documentación de requisitos, ADR y código de referencia) y en los documentos de alcance de este monorepo. Los valores numéricos heredados son propuestas a validar, no compromisos aprobados.

## Objetivo

Permitir a usuarios consultar oportunidades de contratación pública de Colombia, Paraguay, Uruguay y Perú y, cuando exista permiso y disponibilidad, analizar sus documentos originales con IA, manteniendo la evidencia, la procedencia y la revisión humana.

## Usuarios y roles candidatos

| Usuario | Necesidad principal | Rol en el sistema propuesto |
|---|---|---|
| Analista comercial | Decidir si conviene participar en una oportunidad | `analista` (rol base) |
| Responsable de propuesta | Entender requisitos, plazos, riesgos y documentos faltantes | `analista` |
| Administrador | Gestionar cuentas, auditoría, sincronizaciones y configuración de IA | `admin` |
| Superadministrador | Todo lo anterior y cuentas privilegiadas / claves de proveedores | `superadmin` |
| Operador técnico | Instalar, respaldar, observar y recuperar | CLI / operación |

Fuente de referencia: `legacy/licitdata/docs/01-introduction/objectives-and-scope.md`. Roles a confirmar en el diseño definitivo.

## MVP candidato

1. **Exploración y búsqueda** de licitaciones con filtros, paginación, detalle y procedencia.
2. **Documentos** de cada proceso, descarga segura, carga manual y extracción de texto (PDF, OCR, DOCX, XLSX, ZIP con guardas).
3. **Análisis asistido por IA** bajo demanda, con citas a documento y página, riesgos, preguntas a la entidad y recomendación con revisión humana.
4. **Favoritos y alertas** de cierre; notificación en la aplicación y, si se configura, canal externo autorizado.
5. **Administración** de usuarios, auditoría, sincronizaciones, configuración de proveedores de IA y criterios de vigilancia.
6. **Cliente de escritorio gratuito**; sistema(s) operativo(s) y framework por decidir mediante ADR.

## Control de costos y cuotas (propuestas heredadas, a validar)

| Control | Valor de referencia en material previo | Estado |
|---|---|---|
| Cuota de regeneración de análisis | 20 por usuario por hora, ventana deslizante | PROPOSED — validar con producto y presupuesto |
| Documentos descargados por análisis | 40 por defecto (`DOCUMENTOS_MAX_DESCARGA`) | PROPOSED |
| Tamaño máximo por documento | 50 MB por defecto (`DOCUMENTO_MAX_MB`) | PROPOSED |
| Llamadas diarias de vigilancia | 20 por día (`VIGILANCIA_MAX_SCREENINGS_DIA`) | PROPOSED |
| Contexto de análisis | 100 000 caracteres totales, 30 000 por documento | PROPOSED |

Fuentes: `legacy/licitdata/backend/src/licitdata/shared/config.py`, `legacy/licitdata/docs/02-requirements/functional-requirements.md` y `legacy/licitdata/docs/02-requirements/limitations-and-future-work.md`.

## Privacidad y seguridad

- No guardar credenciales de fuentes gubernamentales ni de proveedores de IA en el cliente.
- Minimizar datos personales; las claves se toman de entorno o almacenamiento cifrado en backend.
- Validar firma, MIME, tamaño y expansión de archivos descargados; eliminar descargas incompletas.
- Tratar los documentos como contenido no confiable frente a inyección de prompts.
- No publicar datos personales, documentos brutos ni resultados inéditos en Git.
- El repositorio es público pero sin licencia open source.

## Criterios de salida propuestos

- [ ] PRD aprobado por el investigador y su asesor/coautor, con usuarios, plataformas, alcance P0/P1 y límites decididos.
- [ ] Contratos de API, autenticación, cuotas, aislamiento y errores documentados.
- [ ] Política de privacidad, licencias documentales y análisis de datos personales confirmados.
- [ ] Protocolo de evaluación y presupuesto de IA acordados.
- [ ] Decisiones técnicas registradas en ADR aceptados.

## Fuera de alcance inicial

Otros países, entrenamiento de modelos fundacionales, automatización de ofertas, monetización y promesa de disponibilidad 24/7. La distribución pública queda condicionada a validación y permisos.

## Pendientes de decisión

Usuarios objetivo, sistemas operativos, funcionalidades P0/P1, métricas de latencia, concurrencia, actualización, presupuesto y límites, licencias documentales, política de privacidad, análisis de datos personales, disponibilidad y soporte.

## Referencias de material previo

- `legacy/licitdata/docs/02-requirements/`
- `legacy/licitdata/docs/04-design-decisions/` (13 ADR previos, no aprobados automáticamente en este monorepo)
- `legacy/licitdata/docs/06-data/data-sources.md`
- `legacy/licitdata/docs/02-requirements/limitations-and-future-work.md`
