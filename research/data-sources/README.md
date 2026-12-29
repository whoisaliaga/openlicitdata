# Investigación de fuentes de datos

Estado: **PROPOSED / en revisión**. Este documento resume únicamente evidencia técnica verificable del material previo importado en `legacy/licitdata/`. No certifica acceso operativo, licencias ni disponibilidad actual de las fuentes.

## Matriz de países

| País | Fuente principal candidata | Estado | Evidencia | Bloqueo o siguiente paso |
|---|---|---|---|---|
| CO | SECOP II / datos.gov.co (SODA/Socrata) | **DOCUMENTED** en material previo | `legacy/licitdata/docs/06-data/data-sources.md`; `backend/src/licitdata/modules/ingesta/infrastructure/soda.py` (datasets `p6dx-8zbt` y `hgi6-6wh3`); `backend/src/licitdata/modules/documentos/infrastructure/archivos.py` (archivos `dmgg-8hin`, `nbae-kzan`, `3skv-9na7`, `kgcd-kt7i`, `f8va-cf4m`); `backend/src/licitdata/modules/ofertas/infrastructure/soda.py` (`hgi6-6wh3`) | Validar términos y licencias de publicación; no se ejecutaron llamadas vivas en esta sesión |
| PY | DNCP / OCDS | **NOT_VERIFIED** | Sin implementación ni referencias en el material previo (búsquedas de `DNCP`, `Paraguay`, `OAuth` sin coincidencias) | OAuth de Paraguay no validado; requiere autorización explícita para pruebas acotadas y documentar licencia y límites |
| UY | ARCE / OCDS | **NOT_VERIFIED** | Sin implementación ni referencias en el material previo (búsquedas de `ARCE`, `Uruguay` sin coincidencias) | Requiere estudio de API oficial, licencia y límites; sin pruebas vivas |
| PE | OECE / SEACE OCDS | **NOT_VERIFIED** | Sin implementación ni referencias en el material previo (búsquedas de `OECE`, `SEACE` sin coincidencias) | Requiere estudio de API oficial, licencia y límites; sin pruebas vivas |

Chile y Ecuador quedan fuera del alcance inicial según [ADR-002](../../docs/adr/ADR-002-scope.md).

## Sincronización

- El material previo implementa sincronización únicamente para **Colombia / SECOP II** mediante SODA/Socrata (`https://www.datos.gov.co/resource`).
- Parámetros documentados en `legacy/licitdata/backend/src/licitdata/shared/config.py`: `SYNC_DIAS_ATRAS=2`, `SYNC_INTERVAL_HOURS=24`, `SYNC_ENABLED=true`, `DOCUMENTO_MAX_MB=50`, `DOCUMENTOS_MAX_DESCARGA=40`.
- No existe sincronización implementada para Paraguay, Uruguay ni Perú.
- No se ejecutó ninguna sincronización real ni prueba contra servicios externos.

## Licencias y límites

- **Licencias de datos:** **NOT_VERIFIED**. El material previo no documenta términos de uso o licencias de SECOP II, DNCP, ARCE u OECE. Confirmar cada fuente antes de redistribuir metadatos o documentos.
- **Límites externos:** **NOT_VERIFIED**; no se midieron tasas, cuotas ni bloqueos de las fuentes.
- **Límites técnicos del material previo:** documentados en `legacy/licitdata/docs/02-requirements/limitations-and-future-work.md` (identificadores `LIM-01` a `LIM-20`) y en `legacy/licitdata/backend/src/licitdata/shared/config.py`.

## Reglas de trabajo

- Usar únicamente API y conjuntos de datos oficiales; no raspar interfaces transaccionales ni evadir controles.
- Las pruebas vivas son opt-in, acotadas y requieren autorización explícita y límites de transferencia.
- Mantener credenciales, documentos brutos y evidencia inédita fuera de Git.
