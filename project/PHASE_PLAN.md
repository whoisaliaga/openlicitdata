# Plan de avance por fases

Este documento ordena el trabajo del [ROADMAP](ROADMAP.md) y del [BACKLOG](BACKLOG.md). Es una guía operativa: no aprueba objetivos científicos, tecnologías, servicios externos ni publicación de material previo.

## Reglas permanentes

- El manuscrito inédito, el original aprobado, los datos privados y las credenciales permanecen fuera de Git.
- No se implementan servicios, no se contratan recursos y no se realizan operaciones externas sin autorización explícita.
- Toda afirmación empírica debe distinguir `VERIFIED`, `DOCUMENTED`, `THIRD_PARTY_CLAIM`, `PARTIAL`, `BLOCKED`, `NOT_VERIFIED`, `NOT_APPLICABLE` y `PROPOSED`.
- Cada tarea termina actualizando `PROJECT_STATUS.md`, `project/BACKLOG.md` y `CHANGELOG.md`, con pruebas y evidencia verificable.
- Los cambios se trabajan en ramas propias y se revisan antes de integrar. No se hace push a `main` ni se fusiona sin autorización.

## Estado de fases

| Fase | Hito del roadmap | Estado | Próxima acción autorizada |
|---|---|---|---|
| 0 | Fuentes de datos | En curso (P0-01) | Inventario privado completo; pendiente aprobar el listado de archivos a publicar y continuar con P0-02/P0-03 |
| 1 | Reformulación de tesis | Pendiente (P0-04) | Acordar título, problema, objetivos y alcance con asesor/coautor |
| 2 | Producto | Pendiente (P0-05) | Elaborar PRD con MVP, cuotas, costos y privacidad |
| 3 | Literatura | Pendiente (P0-06) | Definir protocolo y matriz de antecedentes |
| 4 | Arquitectura | Pendiente (P0-07) | Requisitos medibles, alternativas y ADR aceptados |
| 5 | Implementación | Bloqueada por decisiones de fases 1–4 | No iniciar servicios sin ADR y autorización |
| 6 | Procesamiento IA | Bloqueada por fases 1–5 | No iniciar entrenamiento ni cuota de inferencia sin autorización |
| 7 | Escritorio | Bloqueada por fases 1–5 | Selección de tecnología pendiente de ADR |
| 8 | Evaluación | Bloqueada por protocolo y recursos | Acordar protocolo, métricas y límites |
| 9 | Manuscrito | Pendiente | Integrar capítulos solo tras acuerdos académicos |
| 10 | Publicación beta (opcional) | Pendiente | Confirmar licencias, privacidad, seguridad y presupuesto |
| 11 | Sustentación | Pendiente | Revisar evidencia y ejecutar la defensa |

## Criterios de avance por fase

### Fase 0 — Fuentes de datos

- **P0-01 (completa).** Inventario privado, aprobación del propietario e importación verificada del material previo rastreado. Checklist de aceptación:
  - [x] Inventario privado de archivos y revisiones generado en directorio ignorado.
  - [x] Secretos y material inédito excluidos por defecto.
  - [x] Listado de archivos autorizados para publicar aprobado por el propietario (todo el material rastreado salvo lo excluido por `.gitignore`).
  - [x] Importación verificada: 621 archivos en `legacy/licitdata/`, hashes coincidentes, sin `.git/` ni `.atl/`, escaneo de credenciales sin hallazgos.
- **P0-02.** Revisar evidencia de Fase 0 y preparar un resumen autorizado.
- **P0-03.** Cerrar pendientes de fuentes: OAuth de Paraguay si está autorizado, sincronización, licencias y límites; documentar bloqueos.

### Fase 1 — Reformulación de tesis

- **P0-04.** Acordar con asesor/coautor el título, el problema, los objetivos, el alcance y los criterios de evaluación.
- Actualizar `thesis/` y `project/TRACEABILITY.csv` únicamente con lo acordado.
- Compilar el borrador con `cd thesis && latexmk -pdf main.tex` cuando TeX esté disponible.

### Fases 2–4 — Producto, literatura y arquitectura

- **P0-05.** PRD con MVP, cuotas, costos, privacidad y criterios de salida.
- **P0-06.** Protocolo de revisión de literatura, referencias verificadas y matriz de antecedentes.
- **P0-07.** Requisitos medibles, análisis de alternativas y ADR aceptados.
- Toda decisión técnica pendiente se documenta como propuesta, nunca como hecho aprobado.

### Fases 5–8 — Implementación, IA, escritorio y evaluación

- Se habilitan solo cuando las fases 1–4 tengan decisiones aceptadas y exista autorización explícita para recursos, despliegues o servicios de pago.
- Cada experimento debe seguir `experiments/protocols/TEMPLATE.md` y registrarse en `experiments/results/EVIDENCE_MANIFEST.csv`.
- Las pruebas deben ser locales y deterministas por defecto; las pruebas vivas son opt-in y acotadas.

### Fases 9–11 — Manuscrito, beta y sustentación

- El manuscrito nuevo permanece separado del original aprobado y se redacta en español académico.
- La publicación beta exige confirmar permisos, licencias, seguridad, privacidad y presupuesto.
- La sustentación usa evidencia verificable y distingue lo medido de lo propuesto.

## Comandos de verificación local

```bash
python3 scripts/check_workspace.py
python3 -m unittest discover -s tests -v
git diff --check
git status --short
```

## Criterio de cierre de una tarea

Una tarea se considera cerrada solo cuando su criterio de aceptación está cumplido, las pruebas pertinentes se ejecutaron y reportaron, la documentación de estado y backlog está actualizada y el diff fue revisado por el propietario.
