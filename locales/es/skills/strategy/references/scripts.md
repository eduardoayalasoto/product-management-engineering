# Scripts de estrategia

Propósito: una revisión de línea de comandos para una cascada de objetivos y resultados clave. Python 3.9 o posterior sin dependencias (solo biblioteca estándar), sin red, nada se escribe en disco.
Úsalo cuando: tienes un conjunto de objetivos de la empresa, del producto y de los equipos y quieres ver vínculos rotos, huecos, sobrecarga y resultados clave mal redactados antes de la reunión de revisión.

| Script | Qué hace | Llamada típica | Códigos de salida |
|---|---|---|---|
| `scripts/okr_alignment.py` | Puntúa la alineación vertical, horizontal, de cobertura y de balance; revisa conteos de objetivos y resultados clave, responsables, líneas base, metas y resultados clave que parecen tareas | `python -I scripts/okr_alignment.py cascade.json` | 0 aprobado, 2 por debajo de 60 o con hallazgos de lint, 3 ilegible |

Corre `python -I scripts/okr_alignment.py --help`, o `--sample` para ver una cascada integrada con un vínculo roto a un padre.

## Forma de entrada

Un archivo JSON con `levels`: una lista ordenada desde el nivel superior (por ejemplo empresa, producto, equipo). Cada nivel tiene `name` y `objectives`. Cada objetivo tiene `id`, `title`, `owner`, `krs` (una lista con `title`, `baseline`, `target`); todo nivel por debajo del primero tiene `parent` (un id un nivel arriba); el nivel más bajo también tiene `team`. Los pesos, las metas y el significado de cada puntaje están en `references/okr-cascade.md`.

## Límites

- Los títulos se comparan como texto; una meta duplicada redactada de otra forma no se detecta.
- La prueba de «parece tarea» mira solo la primera palabra de un resultado clave.
- El puntaje revisa la estructura, no si las metas son las correctas. Un puntaje perfecto sobre una estrategia equivocada sigue estando equivocado (`references/strategy-types.md`).

## Cómo saber que funcionó

- El script corre con `--help` y `--sample` sin errores.
- Los hallazgos de una corrida real se corrigieron en la cascada, o se registraron con una razón, antes de la revisión.
