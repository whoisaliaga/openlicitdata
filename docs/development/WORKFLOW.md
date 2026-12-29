# Flujo de trabajo compartido

GitHub es la fuente central de verdad del material aprobado para publicación. El manuscrito inédito, los datos privados y las credenciales se conservan fuera del repositorio; no introducirlos en ramas, commits, PR ni issues. ChatGPT apoya dirección científica, redacción y arquitectura; Gentle Shell/Codex implementan, prueban y documentan dentro del repositorio; el investigador y su coautor/asesor aprueban alcance y resultados.

## Git

```bash
git status
git fetch origin
git switch main
git pull --ff-only
git switch -c docs/import-inventory
```

Si el árbol tiene cambios sin confirmar, no descartarlos ni sobrescribirlos. Trabajar en una rama nueva a partir del estado acordado. Evitar force-push. Después de revisar el diff y ejecutar las pruebas, realizar commits pequeños y abrir PR; el propietario revisa e integra. No asumir que las reglas de protección de GitHub estén activadas: el propietario debe configurarlas y verificarlas.

## Antes de entregar

```bash
python3 scripts/check_workspace.py
python3 -m unittest discover -s tests -v
git diff --check
git status --short
```

La compilación de la tesis exige TeX instalado. Las pruebas vivas y despliegues NO son parte del control por defecto.

## Convención de fuentes

Documentos de gestión y tesis en español, rutas y código en inglés. Identificadores estables OE-xx, REQ-xxx, ADR-xxx, EXP-xxx y EVID-xxx para trazabilidad. Rutas existentes tienen prioridad sobre propuestas.
