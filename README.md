# OpenLicitData

Monorepositorio público de investigación y desarrollo para una tesis de titulación en Ingeniería de las Telecomunicaciones. OpenLicitData es el caso de aplicación: una futura plataforma de escritorio gratuita para consultar y analizar contratación pública de Colombia, Paraguay, Uruguay y Perú mediante una infraestructura Cloud e IA.

**Estado:** inicialización. No hay servicios desplegados ni aplicación lista para distribución. Se importó el material previo rastreado del repositorio anterior como referencia en `legacy/licitdata/`; las decisiones técnicas no aprobadas permanecen como propuestas.

## Inicio rápido

1. Clonar el repositorio con las credenciales GitHub propias.
2. Leer [AGENTS.md](AGENTS.md), [PROJECT_STATUS.md](PROJECT_STATUS.md), [hoja de ruta](project/ROADMAP.md) y [flujo de trabajo](docs/development/WORKFLOW.md).
3. Desde la raíz, ejecutar `python3 scripts/check_workspace.py` y `python3 -m unittest discover -s tests -v`.
4. Abrir Gentle Shell desde la raíz y seguir [la instrucción de inicio](docs/development/GENTLE_SHELL.md).

Para compilar el borrador académico: `cd thesis && latexmk -pdf main.tex`. Se requiere una distribución TeX con soporte de español y `latexmk`.

## Organización

| Ruta | Responsabilidad |
|---|---|
| thesis/ | Manuscrito académico, referencias, figuras y anexos |
| legacy/licitdata/ | Material previo importado con autorización; referencia, no stack aprobado |
| apps/desktop/ | Cliente de escritorio; tecnología pendiente de selección |
| services/ | Adquisición, API, procesamiento documental e inferencia |
| infrastructure/ | Diseño de infraestructura de nube híbrida y configuración reproducible |
| research/ | Fuentes, evidencia curada y revisión de literatura |
| experiments/ | Protocolos, scripts, análisis y resultados revisados |
| docs/ | Arquitectura, ADR, producto, seguridad y desarrollo |
| project/ | Alcance, decisiones, requisitos, hitos y trazabilidad |
| tests/ | Pruebas de repositorio e integración |
| scripts/ | Utilidades de desarrollo sin despliegue |

## Reglas esenciales

- La tesis original aprobada y el laboratorio de investigación anterior se conservan sin cambios.
- El repositorio es público por decisión del propietario, pero no se concede una licencia open source. La distribución gratuita de binarios es una decisión independiente. Publicar únicamente material expresamente autorizado; mantener el manuscrito inédito y evidencias privadas fuera de Git.
- Nunca introducir claves, contraseñas, tokens, documentos con datos sensibles o material cuya redistribución no esté autorizada.
- No se contratarán servicios, se ejecutarán Actors de pago ni se desplegarán recursos sin autorización.
- La tesis debe distinguir evidencia medida, documentación de terceros, propuestas y resultados pendientes.

La siguiente actividad es inventariar de forma privada el trabajo existente y proponer una migración selectiva y autorizada y validar con el asesor los nuevos objetivos científicos.
