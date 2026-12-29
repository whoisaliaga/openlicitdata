# Registro de cambios

## [Unreleased]
- Establecida la base de trabajo del monorepositorio y sus normas de coordinación.
- Incorporados marcadores académicos, hoja de ruta, backlog, modelo de evidencias y controles locales.
- Adaptada la base a publicación pública: se excluyen datos de acceso, evidencia inédita y detalles operativos.
- No se ha incorporado la tesis original ni el código de los laboratorios previos.
- 2026-12-29 — P0-01: inventario privado del repositorio previo y de los documentos de tesis, fuera de Git. Se agregaron reglas de exclusión para el material previo local y el plan de fases `project/PHASE_PLAN.md`. Pruebas: `python3 scripts/check_workspace.py`, `python3 -m unittest discover -s tests -v`, `git diff --check`. Sin servicio desplegado.
- 2026-12-29 — P0-01: importación autorizada de los 621 archivos rastreados del repositorio previo en `legacy/licitdata/`, con verificación de hashes y escaneo de credenciales sin hallazgos. Se mantienen fuera de Git el manuscrito, los documentos de tesis originales y el inventario privado. El material importado es referencia, no un stack aprobado.

Registrar cambios posteriores con fecha, alcance, pruebas y enlace a PR/experimento cuando exista.
