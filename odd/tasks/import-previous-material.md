# Import previous LicitData material into the public monorepo

Feature branch: `docs/p0-01-import-inventory`

## Specs

- **S1:** “Con respecto a P0-01, por ahora todo puede ser publicable, menos lo que evita el gitignore.”
- **S2:** “Registra únicamente decisiones, limitaciones y evidencia autorizadas para publicación en los archivos de proyecto. No escribas rutas privadas ni resultados inéditos en Git.”
- **S3:** “No implementes todavía servicios, no contrates recursos, no hagas push a main ni modifiques otro repositorio.”
- **S4:** “Mantener la tesis original aprobada intacta y el manuscrito nuevo separado.”
- **S5:** “Cada agente debe actualizar el estado y el backlog al terminar.”

## Tasks

| ID | Specs | Task | Route | Commit |
|---|---|---|---|---|
| T1 | S1-S5 | Create ODD tracking document and visible task list | inline | `3136674` |
| T2 | S1-S2 | Import prior repository tracked material under `legacy/licitdata/`, excluding ignored/private files | inline | `3136674`, `3a4bf9d`, `baab2ff`, `35bac0a` |
| T3 | S1-S4 | Verify import scope: no `.git`, no `.atl`, no manuscript, no private inventory, no ignored paths | inline | `3136674`..`35bac0a` |
| T4 | S5 | Update README, PROJECT_STATUS, BACKLOG, CHANGELOG and PHASE_PLAN with authorized summary | inline | `ff70200` |
| T5 | S1-S5 | Run local checks and the prior repo's secret checker; commit in reviewable slices | inline | `3136674`..`ff70200` |

## Slice boundary

The import exceeds the ~400 authored changed lines guideline (78,740 authored
changed lines across `3136674`..`ff70200`, lock files excluded). It is
intentionally split into four domain slices plus one project-status slice so
each area can be reviewed separately: documentation/metadata, backend,
frontend, observability/scripts/compose, and project status.

## Log

- L1 (user): “Lee las instrucciones de AGENTS.md y docs/development/GENTLE_SHELL.md. Revisa el estado del proyecto, el roadmap y el backlog. Ejecuta las pruebas locales y comienza con la tarea P0-01, siguiendo las restricciones de seguridad y publicación del repositorio.”
- L2 (user): “Esta es la ruta: /home/judainho/Desktop/openlicitdata/tesis-aliaga-agreda-licitdata Los documentos se encuentran aca: /home/judainho/Desktop/openlicitdata/documentos-tesis-revisados”
- L3 (user): “Agregalos al gitignore, y crea todo lo necesario para avanzar con las fases.”
- L4 (user): “Con respecto a P0-01, por ahora todo puede ser publicable, menos lo que evita el gitignore. Ahora podemos avanzar con lo demas?”
- Evidence: prior repo has 621 Git-tracked files; `.atl/` (3 files) is the only ignored content. The prior repo's `scripts/verificar_secretos.py --arbol` returned exit 0 with “sin hallazgos”. New repo `.gitignore` excludes `tesis-aliaga-agreda-licitdata/`, `documentos-tesis-revisados/` and `**/inventory-private/`.
