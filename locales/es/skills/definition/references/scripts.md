# Scripts de definición

Propósito: ayudantes de línea de comandos para ordenar un backlog, mapear una base de código existente y redactar un changelog. Python 3.9 o posterior sin dependencias (solo biblioteca estándar), sin red, nada se escribe en disco.
Úsalo cuando: quieres una primera pasada repetible para leer contra la evidencia; el resultado apoya una decisión y nunca la toma.

Corre cada uno con `python -I <script> --help`; todos los scripts tienen una muestra integrada.

| Script | Qué hace | Llamada típica | Códigos de salida |
|---|---|---|---|
| `scripts/rice_scoring.py` | Ordenamiento RICE con escalas fijas, clase de valor frente a esfuerzo, sensibilidad de un paso, plan del periodo con un colchón de capacidad | `python -I scripts/rice_scoring.py items.csv --capacity 12 --buffer 0.2` | 0, 2 entrada inválida |
| `scripts/code_inventory.py` | Mapa por patrones de una carpeta de código: pantallas, rutas, manejadores, llamadas salientes, enumeraciones, modelos, señales de datos simulados, marcadores de trabajo sin terminar | `python -I scripts/code_inventory.py ./project --json` | 0 |
| `scripts/changelog_from_commits.py` | Agrupa los asuntos de commit por prefijo convencional; primero los cambios incompatibles | `git log --pretty=format:%s v1.0..HEAD \| python -I scripts/changelog_from_commits.py --stdin` | 0, 2 git no disponible |

## Notas de entrada y salida

- **CSV de RICE:** columnas `name,reach,impact,confidence,effort`. El impacto acepta massive, high, medium, low, minimal o un número; la confianza acepta high, medium, low o un número (0-1 o 0-100); el esfuerzo acepta xs, s, m, l, xl o personas-mes. Los formatos de salida son texto, JSON y CSV. Un elemento «frágil» se mueve dos o más lugares cuando una entrada se mueve un paso.
- **Mapa de código:** lee archivos de texto mediante expresiones regulares. No detectará patrones inusuales y reportará algunas coincidencias falsas; cada fila es una invitación a abrir el archivo. Nunca ejecuta el código.
- **Changelog:** solo se ejecuta el log de git de solo lectura que solicitas, y solo con `--range`. El resultado es un borrador en lenguaje de commits, no notas de versión.

Método: `references/rice-and-capacity.md`, `references/prd-from-code.md`, `references/roadmap-communication.md`.

## Cómo saber que funcionó

- Cada script corre con `python -I <script> --help` y con su `--sample`.
- Un orden que compartes lista las escalas y los elementos frágiles junto a los puntajes.
- Cada fila de un mapa de código usado en un documento se confirmó contra el archivo fuente.
