# Instrucciones maestras para agentes — OpenLicitData

Aplica a todo el repositorio. Las instrucciones de subdirectorios complementan estas reglas.

## Misión y alcance

Desarrollar una tesis de titulación rigurosa sobre infraestructura Cloud para procesamiento documental e IA, con OpenLicitData como caso de aplicación. El producto futuro es un cliente de escritorio gratuito que consume un backend central, inicialmente para Colombia (SECOP II), Paraguay (DNCP), Uruguay (ARCE) y Perú (OECE/SEACE). Chile y Ecuador quedan fuera de la primera versión y no bloquean la tesis.

Priorizar la titulación y la validez experimental sobre el número de funcionalidades. Mantener las redes y la nube híbrida como base; no confundir una propuesta con una implementación aprobada.

## Antes de trabajar

1. Leer README.md, PROJECT_STATUS.md y project/ROADMAP.md.
2. Inspeccionar el estado de Git: rama, cambios locales y archivos afectados.
3. Leer docs/development/WORKFLOW.md, el ámbito técnico correspondiente y los ADR aceptados.
4. Seleccionar una tarea del backlog. Definir objetivo, criterios de aceptación, pruebas y archivos a modificar. Trabajar en una rama propia.
5. Si existe una decisión no aprobada, documentarla como propuesta; no resolver unilateralmente cambios de alcance.

## Código y operación

- Mantener cambios pequeños, coherentes, probados y revisables; reutilizar el trabajo existente.
- No imponer lenguajes, frameworks, Kubernetes, LLM local o servicios cloud antes de justificar y aceptar el ADR.
- No desplegar, comprar recursos, ejecutar servicios de pago, activar procesos prolongados ni enviar comunicaciones externas sin autorización explícita.
- No tocar otros repositorios. Las migraciones de material previo requieren confirmación de ruta y alcance, inspección de solo lectura y revisión antes de copiar.
- Respetar los límites, licencias y condiciones de acceso de los organismos. No evadir controles de acceso, CAPTCHA, WAF ni autenticación. Las pruebas contra fuentes externas son acotadas y opt-in.
- No ejecutar archivos descargados, macros ni contenido activo. Validar firmas, MIME, tamaño y archivos comprimidos; imponer límites y eliminar descargas incompletas.
- No guardar credenciales ni valores reales en Git, logs, fixtures ni documentos. Usar variables de entorno o gestor de secretos. Mantener la información personal fuera de evidencia publicada.
- Este repositorio y sus ramas, PR, issues y logs son públicos. No publicar código, datos, manuscritos inéditos o binarios sin autorización de sus titulares; mantener la tesis original, material de investigación no autorizado y configuraciones privadas fuera de Git, incluso en ramas temporales. Revisar el diff antes de cada push.

## Rigor académico

- Mantener el original aprobado intacto y el manuscrito nuevo separado.
- Toda afirmación empírica se vincula a un objetivo, protocolo, configuración, commit, dataset, resultado e incertidumbre.
- Distinguir VERIFIED (medido y reproducible), DOCUMENTED (fuente oficial), THIRD_PARTY_CLAIM, PARTIAL, BLOCKED, NOT_VERIFIED, NOT_APPLICABLE y PROPOSED.
- No inventar citas, resultados ni disponibilidad de campos. No extrapolar una muestra a producción sin justificación.
- Evitar contabilizar duplicados, referencias RSS o descargas omitidas como procedimientos distintos o exitosos.
- Conservar datos originales y procedencia en almacenamiento autorizado; Git contiene únicamente evidencia curada y manifiestos sin secretos.
- Escribir tesis en español académico; mantener nombres técnicos e identificadores claros. No modificar objetivos aprobados sin consulta.

## Finalizar cada tarea

1. Ejecutar los controles del repositorio y las pruebas pertinentes; indicar qué no se ejecutó.
2. Actualizar PROJECT_STATUS.md, CHANGELOG.md y/o ADR, requisitos o matriz de trazabilidad pertinentes.
3. Revisar diff, secretos y datos sensibles. No agregar todo indiscriminadamente.
4. Crear commit descriptivo y rama/PR según autorización. No hacer push a main, merge, publicación o cambios de visibilidad sin permiso.
5. Reportar resultado, archivos, comandos, pruebas, limitaciones, bloqueos y siguiente paso.
