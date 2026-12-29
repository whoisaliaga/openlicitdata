# Manuscrito de titulación (borrador)

Este directorio contiene únicamente una base LaTeX provisional, no una versión aprobada ni una reproducción de la tesis original. Confirmar formato institucional y fuente editable con asesor/coautor; preservar el original completo fuera de Git. Este directorio público contiene solo plantillas y contenido autorizado.

## Compilación local

```bash
cd thesis
latexmk -pdf main.tex
latexmk -c
```

El PDF generado no se versiona. Mantener texto por capítulos, bibliografía verificable y figuras con fuente. No introducir resultados sin vincularlos a protocolos/evidencia. Los cuatro capítulos actuales son una propuesta estructural pendiente de aprobación.
