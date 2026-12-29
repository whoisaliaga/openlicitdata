# Registro de cambios

## [Unreleased]
- Establecida la base de trabajo del monorepositorio y sus normas de coordinación.
- Incorporados marcadores académicos, hoja de ruta, backlog, modelo de evidencias y controles locales.
- Adaptada la base a publicación pública: se excluyen datos de acceso, evidencia inédita y detalles operativos.
- No se ha incorporado la tesis original ni el código de los laboratorios previos.
- 2026-12-29 — P0-01: inventario privado del repositorio previo y de los documentos de tesis, fuera de Git. Se agregaron reglas de exclusión para el material previo local y el plan de fases `project/PHASE_PLAN.md`. Pruebas: `python3 scripts/check_workspace.py`, `python3 -m unittest discover -s tests -v`, `git diff --check`. Sin servicio desplegado.
- 2026-12-29 — P0-01: importación autorizada de los 621 archivos rastreados del repositorio previo en `legacy/licitdata/`, con verificación de hashes y escaneo de credenciales sin hallazgos. Se mantienen fuera de Git el manuscrito, los documentos de tesis originales y el inventario privado. El material importado es referencia, no un stack aprobado.
- 2026-12-29 — P0-02/P0-03/P0-05/P0-06/P0-07 (avance inicial): manifiesto privado de 13 evidencias de Fase 0; resumen público de fuentes en `research/data-sources/README.md`; PRD PROPOSED; protocolo de literatura PROPOSED; mapeo de arquitectura previa PROPOSED. Se documentaron bloqueos: solo CO/SECOP II en el material previo, PY/UY/PE NOT_VERIFIED, OAuth PY NOT_VERIFIED, licencias NOT_VERIFIED. Sin servicios desplegados ni pruebas vivas.
- 2026-12-29 — P0-02/P0-03: consolidada la investigación independiente de adquisición de datos (fases 0.1–0.3, `research-repo` commit `04acc5f5`). CO/PY/UY/PE `READY_DOCUMENTS` en validación experimental; CL `READY_METADATA`; EC `BLOCKED`. Manifiesto privado de 1 424 archivos rastreados; escaneo de credenciales en 1 254 archivos de texto sin coincidencias. Creado `docs/architecture/MIGRATION_PLAN.md` con conectores, modelos, sincronización y scripts reutilizables. Pruebas: `uv run pytest -q` → 118 passed, 6 skipped; controles locales del monorepo sin errores. No se migró código ni se ejecutaron pruebas externas.

Registrar cambios posteriores con fecha, alcance, pruebas y enlace a PR/experimento cuando exista.
