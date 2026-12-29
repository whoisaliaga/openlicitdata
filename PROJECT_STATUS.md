# Estado del proyecto

Base pública de coordinación. Solo se registran aquí avances autorizados; el trabajo académico privado se conserva fuera de Git.

## Alcance vigente

- Primera versión: Colombia, Paraguay, Uruguay y Perú.
- Chile y Ecuador: integraciones futuras, fuera del MVP inicial.
- Producto: escritorio gratuito como objetivo; código publicado sin licencia open source; cuotas de IA por definir.
- Investigación: arquitectura de nube híbrida y procesamiento documental inteligente; plataforma cliente como caso de aplicación.

## Estado de partida

| Área | Estado | Acción |
|---|---|---|
| Tesis original | Conservada fuera del repositorio | Inventariar de forma privada |
| Investigación de fuentes | Trabajo previo pendiente de revisión | Auditar evidencia y derechos de publicación |
| Fuentes de cuatro países | Seleccionadas como candidatas; cobertura no certificada aquí | Validar APIs, documentos, licencias y sincronización |
| Tesis de título | Reformulación propuesta | Definir pregunta, objetivos y contribución con el asesor |
| PRD / arquitectura | Pendientes | Preparar requisitos, alternativas y ADR |
| Aplicación / Cloud / IA | Material previo importado como referencia en `legacy/licitdata/` | No comenzar despliegues sin ADR y autorización |
| Evaluación | Pendiente | Acordar protocolo, recursos y límites |

## P0-01 — Inventario de material previo

- **Estado:** inventario privado generado en modo lectura, fuera de Git (directorio local ignorado).
- **Repositorio previo inspeccionado:** 624 archivos clasificados; revisión y hashes conservados en el inventario privado fuera de Git.
- **Documentos de tesis:** manuscrito editable `.docx` y versión `.pdf` identificados y conservados fuera de Git; no se copió contenido al repositorio.
- **Nombres sensibles:** 7 rutas detectadas por nombre (contenido no leído) y excluidas de publicación por defecto.
- **Licencia del repo previo:** propietaria / "All rights reserved"; publicación requiere autorización expresa del propietario.
- **Listado autorizado:** aprobado por el propietario el 2026-12-29: todo el material rastreado del repositorio previo salvo lo excluido por `.gitignore`.
- **Importación:** 621 archivos rastreados copiados fielmente a `legacy/licitdata/` (sin `.git/` ni `.atl/`; hashes verificados). El manuscrito, el inventario privado y los directorios locales ignorados permanecen fuera de Git.
- **Verificación:** `legacy/licitdata/scripts/verificar_secretos.py --arbol` → “sin hallazgos” (exit 0).
- **Alcance:** material de referencia; no constituye stack aprobado ni servicio desplegado.
- **Plan:** ver [project/PHASE_PLAN.md](project/PHASE_PLAN.md).

Mantener credenciales, originales, ubicaciones privadas y resultados inéditos fuera del repositorio público. La privacidad, licencias, financiación y permisos son condiciones de publicación, no logros ya verificados.
