# Investigación de fuentes de datos

Estado: **PROPOSED / consolidado para revisión**. Documento basado en el repositorio independiente de investigación de adquisición de datos (`research-repo`, rama `master`, commit `04acc5f5aba44c975473c33d460f042f9b879279`, 13 commits) fases 0.1, 0.2 y 0.3.

Las referencias `research-repo:<ruta>` apuntan a archivos de ese repositorio independiente, cuyo manifiesto privado de hashes está fuera de Git. No se copiaron evidencias brutas, muestras documentales ni resultados sin revisar a este monorepo.

## 1. Distinción crítica: fuente validada vs implementación en LicitData

| País | Validación experimental de la fuente (`research-repo`) | Implementación en LicitData previo (`legacy/licitdata/`) | Implementación en este monorepo |
|---|---|---|---|
| Colombia (CO) | **VERIFIED**: metadatos y documentos (muestra acotada) | **SÍ**: módulos `ingesta`, `documentos`, `ofertas` sobre SECOP II (`p6dx-8zbt`, `hgi6-6wh3`, archivos `dmgg-8hin` y anuales) | No implementada; el material previo es referencia |
| Paraguay (PY) | **VERIFIED**: metadatos y documentos (muestra acotada) | **NO**: sin código ni referencias DNCP en el material previo | No implementada; solo conector experimental en `research-repo` |
| Uruguay (UY) | **VERIFIED**: metadatos y documentos (muestra acotada) | **NO**: sin código ni referencias ARCE en el material previo | No implementada; solo conector experimental en `research-repo` |
| Perú (PE) | **VERIFIED**: metadatos y documentos (muestra acotada) | **NO**: sin código ni referencias OECE/SEACE en el material previo | No implementada; solo conector experimental en `research-repo` |
| Chile (CL) | **READY_METADATA**: OCDS anónimo verificado; documentos bloqueados por reCAPTCHA Enterprise | **NO** | No implementada; fuera del alcance inicial (ADR-002) |
| Ecuador (EC) | **BLOCKED**: hosts oficiales inaccesibles; solo espejo histórico OCP | **NO** | No implementada; fuera del alcance inicial (ADR-002) |

Conclusión: la evidencia experimental demuestra que las fuentes de CO, PY, UY y PE permiten obtener metadatos y documentos dentro de muestras definidas. Eso **no** equivale a tener conectores productivos en LicitData: solo Colombia está implementada en el material previo, y ningún país está implementado aún en el monorepo nuevo.

## 2. Consolidado por país (fases 0.1–0.3 del `research-repo`)

| País | Fuente primaria | Metadatos | Documentos | Sincronización incremental | Acceso / autenticación | Licencia de metadatos | Licencia de documentos | Readiness final |
|---|---|---|---|---|---|---|---|---|
| CO | datos.gov.co Socrata SECOP II: `p6dx-8zbt` (procesos), `jbjy-vk9h` (contratos), `dmgg-8hin` (archivos) | **VERIFIED** | **VERIFIED** (17/18 descargas válidas) | **VERIFIED** (watermark `fecha_carga`; segunda ejecución: 0 nuevas) | Anónimo; `X-App-Token` opcional; archivos con User-Agent de navegador; portal HTML con WAF+reCAPTCHA | CC BY-SA 4.0 | **NOT_VERIFIED** | `READY_DOCUMENTS` |
| PY | DNCP API v3 OCDS 1.1 (`/datos/api/v3/doc`) | **VERIFIED** | **VERIFIED** (17/18 descargas válidas; 202 URLs + 20 HTML de convocatoria excluidas) | **VERIFIED** (ventana `fecha_desde`/`fecha_hasta`; segunda ejecución idempotente) | Anónimo limitado a 15/min; aplicación OpenLicitData registrada en DNCP; credenciales y flujo OAuth aún no validados (token de 15 min) | CC BY 4.0 | **NOT_VERIFIED** | `READY_DOCUMENTS` |
| UY | ARCE OCDS: `/ocds/rss`, `/ocds/rss/{AAAA}/{MM}`, `/ocds/record/{idcompra}` + fusión de releases | **VERIFIED** | **VERIFIED** (9/9 descargas válidas; 9/20 procedimientos del RSS) | **PARTIAL**: ventana rodante de 500 releases + feed mensual; sin cursor; deduplicación `id_compra+release_id` | Anónimo | Licencia de Datos Abiertos – Uruguay v0.1 | **NOT_VERIFIED** | `READY_DOCUMENTS` |
| PE | OECE Contrataciones Abiertas OCDE/OCDS 1.1 (`/api/v1/releases`, `/api/v1/process`, `/api/v1/files`) + documentos Alfresco | **VERIFIED** | **VERIFIED** (23/25 descargas válidas; 33 docs en 20 procedimientos) | **VERIFIED** (orden reciente + watermark `publishedDate`; segunda ejecución: 0 nuevos) | Anónimo | CC BY 4.0 | **NOT_VERIFIED** (política de publicación disponible) | `READY_DOCUMENTS` |

Ningún país se declara `READY_FULL`: la licencia de los documentos originales es `NOT_VERIFIED` en CO, PY, UY y PE, y la campaña continua de 72 horas no se completó.

### Métricas medidas con denominadores declarados

| País | Procedimientos muestreados | Con documentos | URLs de archivo | Páginas HTML | Descargas intentadas | Descargas exitosas | Válidos/procesables | Con texto | Requieren OCR | Bytes descargados | Cobertura documental | Tasa de descarga |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CO | 20 | 20 | 337 | 0 | 18 | 17 | 17 | 9 | 7 | 50 411 564 | 100,0 % | 94,4 % |
| PY | 20 | 20 | 202 | 20 | 18 | 17 | 17 | 5 | 9 | 16 245 402 | 100,0 % | 94,4 % |
| UY | 20 | 9 | 9 | 0 | 9 | 9 | 9 | 5 | 4 | 5 572 611 | 45,0 % | 100,0 % |
| PE | 20 | 20 | 33 | 0 | 25 | 23 | 23 | 16 | 1 | 40 704 591 | 100,0 % | 92,0 % |

- Cobertura documental = procedimientos con documentos / procedimientos muestreados.
- Tasa de descarga = descargas exitosas / descargas de archivo intentadas (excluye omitidas por tamaño y páginas HTML).
- El inventario acumulado de `research-repo` tiene **601 referencias**: CO 337, PY 202 archivos + 20 páginas HTML, UY 9, PE 33.
- En total, 70 descargas de archivo intentadas, 66 procesables; 35 documentos con texto digital y 21 que requieren OCR; 112 934 168 bytes descargados (112,9 MB).
- CO: el total de 337 referencias incluye 60 de la fase 0.2 y 277 de las 20 convocatorias activas muestreadas en la fase 0.3 (mediana 3, mínimo 1, máximo 88 por convocatoria).
- Fuentes: `research-repo:reports/phase3/Final_Data_Acquisition_Report.md`, `Country_Readiness_Report.md`, `Methodological_Audit.md`, `results/phase3/document_inventory.csv` y `document_metrics.json`.

### Reconciliación de conceptos documentales

- **Referencias de inventario (601):** filas de `results/phase3/document_inventory.csv`; CO 337 archivos, PY 202 archivos + 20 páginas HTML de convocatoria, UY 9 archivos, PE 33 archivos.
- **Referencias de CO (337):** 60 de la muestra de fase 0.2 + 277 de las 20 convocatorias activas de fase 0.3 (`results/phase3/colombia_consolidation.json`); las 20 convocatorias tienen documento y la mediana es 3 por convocatoria.
- **Filas de pruebas de descarga (88):** 79 de fase 0.2 + 9 de fase 0.3 (`results/phase3/document_download_tests.csv`), que incluyen reintentos, páginas HTML, enlaces 404 y filas de otros tipos; no equivalen a 88 archivos.
- **Intentos de descarga consolidados (70):** descargas de archivo efectivamente intentadas en la síntesis de fase 0.3: CO 18, PY 18, UY 9, PE 25. 66 resultaron procesables; 2 fueron RAR descargados pero no procesables directamente y 2 no se descargaron (1 sin respuesta y 1 incompleto por timeout), según `Final_Data_Acquisition_Report.md`.
- **Descargas válidas por país:** CO 17/18, PY 17/18, UY 9/9, PE 23/25; no confundir con referencias localizadas ni con filas de prueba.
- **Documentos procesables (66):** 35 con texto digital y 21 que requieren OCR; 2 RAR descargados no son procesables directamente; se descargaron 112 934 168 bytes (112,9 MB).

## 3. Validaciones pendientes y bloqueos

1. **OAuth de Paraguay:** la aplicación **OpenLicitData ya fue registrada en DNCP**; **las credenciales y el flujo OAuth todavía no fueron validados** y no se ejecutaron llamadas con token en esta tarea. Sin OAuth el límite anónimo es de 15 llamadas/minuto; el token OAuth dura 15 minutos y se obtiene con `POST /datos/api/v3/doc/oauth/token`. Evidencia: `research-repo:reports/phase3/Authentication_Requirements.md` y `Human_Actions_Required.md`.
2. **Licencias documentales:** están `NOT_VERIFIED` para los documentos originales de CO, PY, UY y PE; las licencias de metadatos sí están verificadas. Requiere consulta a cada entidad / revisión de políticas de publicación. Evidencia: `research-repo:reports/phase3/Data_Licensing_Matrix.md`.
3. **Campaña continua de 72 horas:** **no completada**. Solo se ejecutó una prueba corta de 2 ciclos/2 exitosos con 10 peticiones HTTP, 89 procedimientos nuevos, 0 errores y 650 285 bytes. El script preparado es `research-repo:scripts/p3_campaign.py start --hours 72 --interval 1800`. Evidencia: `research-repo:reports/phase3/Continuous_Operation_Report.md`.
4. **Descargas y límites pendientes:** archivos masivos CSV/XLSX de Perú no probados; descarga de archivos > 6 MB de Paraguay no verificada; caché persistente y posible cursor de Uruguay pendientes de implementar; Colombia requiere User-Agent de navegador y tiene el portal HTML con WAF/reCAPTCHA; Chile y Ecuador requieren solicitudes institucionales (fuera del alcance inicial).
5. **Prueba pagada opcional de Apify:** no autorizada ni ejecutada; presupuesto máximo propuesto USD 1,62 (tope USD 5,00) para Ecuador. No aporta documentos.
6. **Textos legales:** faltan leer y registrar las políticas de publicación de PE y PY, la licencia por dataset de Colombia y la política de ARCE. Evidencia: `research-repo:docs/legal/legal_analysis.md`.

## 4. Evidencia, seguridad y límites de publicación

- Se revisaron los informes, código, pruebas y evidencia de las tres fases y se generó un manifiesto privado con hashes SHA-256 de los 1 424 archivos rastreados del `research-repo` (fuera de Git).
- Escaneo de credenciales en los archivos de texto del `research-repo`: 1 254 archivos escaneados, **0 coincidencias** con patrones de tokens/claves de alta confianza (GitHub, AWS, OpenAI-compatible, Slack, JWT, clave privada, Apify). Los archivos binarios y muestras descargadas no se escanearon como texto.
- Material **no** apto para migrar sin revisión: `samples/` (172 MB de documentos oficiales descargados), `evidence/` (125 MB de respuestas crudas, metadatos y logs), `.venv/`, `.atl/` y cachés. Pueden contener datos personales o documentos cuya redistribución no esté autorizada.
- El `research-repo` declara evidencias redactadas (`<redacted:Nchars>`), pero su `.gitignore` es insuficiente: solo incluye `.venv/`, `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `.ruff_cache/`, `dist/`, `build/`, `*.egg-info/`, `*.log` y `env.local`; no ignora `.env`, `.env.*`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, directorios de credenciales/secretos, `.DS_Store` ni archivos de base de datos locales. No se modificó ese repositorio sin autorización; se recomienda corregir su `.gitignore` antes de crear credenciales reales.
- No se ejecutaron pruebas externas ni despliegues en este monorepo. La copia de código reutilizable se propone en [docs/architecture/MIGRATION_PLAN.md](../../docs/architecture/MIGRATION_PLAN.md) y no fue ejecutada.

## 5. Inventario de reutilización

Ver [docs/architecture/MIGRATION_PLAN.md](../../docs/architecture/MIGRATION_PLAN.md) para conectores, modelos, mecanismos de sincronización, scripts, tests y secuencia de migración selectiva.
