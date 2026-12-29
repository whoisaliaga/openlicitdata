# Correct and complete P0-02 and P0-03 with the independent data-acquisition research

Feature branch: `docs/p0-01-import-inventory`

## Specs

- **S1:** Review the reports, code, tests and evidence of phases 0.1, 0.2 and 0.3 of the independent data-acquisition research.
- **S2:** Consolidate results for Colombia, Paraguay, Uruguay and Peru.
- **S3:** Differentiate experimental validation of a source from its implementation inside LicitData.
- **S4:** Identify reusable connectors, data models, synchronization mechanisms and scripts.
- **S5:** Identify pending validations, including Paraguay OAuth, document licenses and the 72-hour campaign.
- **S6:** Produce a selective migration plan for reusable code.
- **S7:** Update documentation, `PROJECT_STATUS.md`, `BACKLOG.md` and `PHASE_PLAN.md`.
- **S8:** Verify that no credentials, sensitive documents or results whose publication is not authorized are published.
- **S9:** "No repitas investigaciones ya realizadas sin una justificación técnica. No ejecutes pruebas externas ni despliegues infraestructura. No migres código todavía."
- **S10:** "Trabaja sobre la rama actual, ejecuta los controles correspondientes y genera un commit descriptivo."

## Tasks

| ID | Specs | Task | Route | Commit |
|---|---|---|---|---|
| T1 | S1-S3 | Survey research repo phases 0.1-0.3 and consolidate CO/PY/UY/PE results | inline | `cfb825e` |
| T2 | S4-S6 | Inventory reusable code and write selective migration plan | inline | `cfb825e` |
| T3 | S5 | Document pending validations and blockers | inline | `cfb825e` |
| T4 | S7 | Update public docs, PROJECT_STATUS, BACKLOG and PHASE_PLAN | inline | `cfb825e` |
| T5 | S8-S10 | Run checks, review publication safety, commit and push | inline | `cfb825e` |

## Slice boundary

The earlier import (`3ea1845`..`6da1e94`) is far above the ~400 authored
changed lines guideline and is recorded as domain slices in
`odd/tasks/import-previous-material.md`. This P0-02/P0-03 consolidation is a
documentation-only slice (`cfb825e`) and does not migrate code.

## Log

- L1 (user, verbatim): "Necesitamos corregir y completar las tareas P0-02 y P0-03.

La revisión realizada hasta ahora considera principalmente el repositorio anterior LicitData. Sin embargo, existe una investigación independiente de adquisición de datos correspondiente a las fases 0.1, 0.2 y 0.3.

Solicítame la ruta local de ese proyecto si no puedes localizarlo.

Debes:
1. Revisar los informes, código, pruebas y evidencias de las tres fases.
2. Consolidar los resultados correspondientes a Colombia, Paraguay, Uruguay y Perú.
3. Diferenciar la validación experimental de una fuente de su implementación dentro de LicitData.
4. Identificar los conectores, modelos de datos, mecanismos de sincronización y scripts reutilizables.
5. Identificar las validaciones pendientes, incluyendo OAuth de Paraguay, licencias documentales y campaña de 72 horas.
6. Elaborar un plan de migración selectiva del código reutilizable.
7. Actualizar la documentación, PROJECT_STATUS.md, BACKLOG.md y PHASE_PLAN.md.
8. Revisar que no se publiquen credenciales, documentos sensibles ni resultados cuya publicación no esté autorizada.
No repitas investigaciones ya realizadas sin una justificación técnica. No ejecutes pruebas externas ni despliegues infraestructura. No migres código todavía.

Trabaja sobre la rama actual, ejecuta los controles correspondientes y genera un commit descriptivo.

Al finalizar, presenta un informe detallado de los resultados y las actividades pendientes."

- L2 (tool evidence): localizado el repositorio independiente de investigación de adquisición de datos; rama `master`, commit `04acc5f5aba44c975473c33d460f042f9b879279`, 13 commits, 1 424 archivos rastreados.
- L3 (tool evidence): `uv run pytest -q` in the research repo → 118 passed, 6 skipped; integration live tests skipped unless `LR_LIVE=1`; no external tests executed.
- L4 (tool evidence): credential scan over 1 254 text files in the research repo → 0 hits; `samples/` (172 MB) and `evidence/` (125 MB) not migrated.
