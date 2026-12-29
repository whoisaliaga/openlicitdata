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
| Investigación de fuentes | Material previo auditado: CO DOCUMENTED; PY/UY/PE NOT_VERIFIED; licencias NOT_VERIFIED | Validar licencias y APIs con autorización; ver [research/data-sources/README.md](research/data-sources/README.md) |
| Fuentes de cuatro países | Seleccionadas como candidatas; cobertura no certificada aquí | Validar APIs, documentos, licencias y sincronización |
| Tesis de título | Reformulación propuesta; manuscrito previo revisado en privado | Definir pregunta, objetivos y contribución con el asesor |
| PRD / arquitectura | Borradores PROPOSED creados en [docs/product/PRD.md](docs/product/PRD.md) y [docs/architecture/LEGACY_MAPPING.md](docs/architecture/LEGACY_MAPPING.md) | Completar decisiones y ADR |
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

- **Estado:** completa en lo disponible. Manifiesto privado con hashes/revisión de 13 evidencias y resumen autorizado publicado en `research/data-sources/README.md`.
- **Hallazgo principal:** el material previo implementa únicamente Colombia / SECOP II (SODA/Socrata).
- **Original:** preservado fuera de Git.

## P0-03 — Pendientes de fuentes

- **Estado:** parcial / bloqueada por autorización externa y verificación de licencias.
- **Sincronización:** documentada solo para Colombia (`SYNC_DIAS_ATRAS=2`, `SYNC_INTERVAL_HOURS=24`); sin implementación para PY/UY/PE.
- **OAuth PY:** **NOT_VERIFIED**; no existe implementación en el material y no se ejecutaron pruebas vivas.
- **Licencias y límites externos:** **NOT_VERIFIED**; el material previo no documenta licencias de las fuentes.
- **Límites técnicos:** documentados en `legacy/licitdata/docs/02-requirements/limitations-and-future-work.md` y en `legacy/licitdata/backend/src/licitdata/shared/config.py`.

## P0-04 a P0-07

- **P0-04:** pendiente de asesor/coautor. Revisión privada del manuscrito preparada; no se publicó contenido inédito.
- **P0-05:** borrador PROPOSED del PRD en `docs/product/PRD.md`, con MVP, cuotas heredadas como propuestas, privacidad y criterios de salida; decisiones abiertas.
- **P0-06:** protocolo PROPOSED en `research/literature-review/PROTOCOL.md`; sin referencias inventadas.
- **P0-07:** correspondencia con el material previo en `docs/architecture/LEGACY_MAPPING.md`; stack y ADR siguen pendientes de aprobación.

Mantener credenciales, originales, ubicaciones privadas y resultados inéditos fuera del repositorio público. La privacidad, licencias, financiación y permisos son condiciones de publicación, no logros ya verificados.
