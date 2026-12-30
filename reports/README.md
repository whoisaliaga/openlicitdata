# Informes de progreso — OpenLicitData

Este directorio contiene únicamente informes sanitizados y documentación de seguimiento autorizada para revisión técnica. Los informes completos con información privada permanecen fuera de Git, en `~/workspace/private/reports/`.

## Estructura

```text
reports/
├── README.md
├── LATEST.md
├── infrastructure/
├── development/
├── testing/
├── research/
├── experiments/
└── security/
```

| Directorio | Contenido |
|---|---|
| `infrastructure/` | Entorno, despliegue, recursos, redes, contenedores y operación. |
| `development/` | Configuración de desarrollo, herramientas, dependencias y flujos. |
| `testing/` | Pruebas unitarias, integración, E2E y cobertura. |
| `research/` | Evidencia de fuentes, licencias y metodología de investigación. |
| `experiments/` | Protocolos y resultados experimentales autorizados. |
| `security/` | Revisiones de seguridad y publicación sanitizadas. |

## Separación privado/publicable

1. El informe privado completo se conserva en `~/workspace/private/reports/`.
2. Solo una versión sanitizada y autorizada se incorpora a `reports/`.
3. Nunca se publican credenciales, tokens, claves, `.env` reales, datos personales, configuraciones institucionales sensibles, manuscritos privados ni evidencias no autorizadas.
4. La sanitización debe eliminar direcciones internas, hostnames privados, rutas de red y cualquier detalle cuya publicación no esté autorizada.
5. El informe privado original no se modifica al preparar la versión pública.

## Formato obligatorio

Cada informe debe incluir: identificador de fase; fecha y hora; objetivo; rama y commit inicial; actividades realizadas; archivos creados o modificados; comandos relevantes sanitizados; resultados verificados; resultados de pruebas; métricas obtenidas; decisiones técnicas; riesgos; bloqueos; actividades pendientes; criterios de aceptación; próximos pasos propuestos; y referencias a evidencias reproducibles.

Las afirmaciones se clasifican como **VERIFIED**, **DOCUMENTED**, **PARTIAL**, **NOT_VERIFIED**, **BLOCKED** o **PROPOSED**. Las estimaciones no se presentan como mediciones.

## Estado más reciente

`reports/LATEST.md` es el punto de entrada para identificar la última fase ejecutada, su estado, rama, informe asociado, resumen, bloqueos y siguiente actividad propuesta.

## Publicación

- Los informes se preparan en la rama `reports/progress`, creada desde una base remota autorizada (`origin/main`) en un worktree separado.
- La rama de desarrollo con historial pendiente de remediación no se fusiona en `reports/progress`.
- No se hace cherry-pick de commits que incluyan archivos no autorizados.
- Antes del push se ejecuta `python3 scripts/check_publication_safety.py` cuando esté disponible en la copia de trabajo, se revisa el diff, los objetos nuevos y el historial que sería publicado.
- Un escaneo sin secretos no constituye por sí solo autorización: ante cualquier duda de seguridad o derechos de publicación, se detiene el push y se presenta el bloqueo.
- Solo se publican ramas y contenidos expresamente autorizados. No se hace force push, reescritura de historial, merge a `main` ni cambio de visibilidad.

## Informes publicados

| Fase | Informe | Estado |
|---|---|---|
| INF-03.0 | [INF-03.0-REPORT.md](infrastructure/INF-03.0-REPORT.md) | Revisado por ChatGPT; base de la autorización de INF-03.1 |
| INF-03.1 | [INF-03.1-REPORT.md](infrastructure/INF-03.1-REPORT.md) | Completado; revisado por ChatGPT (base de autorización de INF-03.2) |
| INF-03.2 | [INF-03.2-REPORT.md](infrastructure/INF-03.2-REPORT.md) | Completado estáticamente; no desplegado; pendiente de revisión de ChatGPT |
