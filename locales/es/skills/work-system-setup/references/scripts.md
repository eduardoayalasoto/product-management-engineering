# Scripts

Seis verificadores y generadores pequeños para el sistema de trabajo. Todos son Python 3.9 o posterior con solo la biblioteca estándar, funcionan sin conexión, leen un archivo local e imprimen un reporte; ninguno escribe en una herramienta.

Úsalo cuando: quieres revisar un flujo de trabajo antes de construirlo, convertir una frase en un filtro, planear un espacio de documentación, auditar contenido o permisos, o crear un archivo de plantilla.

Ejecuta cada script como `python -I scripts/<name>.py`. Todos tienen `--help`; todos salvo el constructor de filtros y el generador de plantillas también tienen `--sample`, que imprime un archivo de entrada listo (hay copias en `assets/samples/`).

| Script | Entrada | Salida | Código de salida |
|---|---|---|---|
| `workflow_validator.py` | `assets/samples/workflow.json` | Puntaje, hallazgos | 1 si hay algún error |
| `filter_builder.py` | Una frase | Una expresión de filtro | 1 si no se reconoce nada |
| `space_structure_generator.py` | `assets/samples/team.json` | Árbol de páginas, etiquetas, permisos, plan de creación | 0 |
| `content_audit.py` | `assets/samples/pages.json` | Puntaje de salud, listas de archivo y de actualización | 0 |
| `permission_audit.py` | `assets/samples/permission-grants.json` o `assets/samples/permissions.json` | Hallazgos de riesgo | 1 si hay algún hallazgo crítico |
| `template_scaffolder.py` | Un tipo o una lista de secciones | Una plantilla Markdown | 2 si el tipo es desconocido |

## workflow_validator.py

```
python -I scripts/workflow_validator.py assets/samples/workflow.json
python -I scripts/workflow_validator.py my-workflow.json --format json
```

Entrada: `states` (lista), `transitions` (lista de name, from, to), `initial_state` y `terminal_states` opcionales. Nombres terminales reconocidos por defecto: done, closed, resolved, completed, released, cancelled.

Reglas: cantidad de estados (advertencia por encima de 10, error por encima de 15), callejón sin salida, estado inalcanzable, sin estado terminal, nombres de transición duplicados, referencia a un estado no definido, sin ruta hacia un estado terminal, transición a sí mismo. El puntaje es 100 menos 20 por error, 10 por advertencia, 3 por info; calificaciones: excelente desde 90, buena desde 75, regular desde 55. Las reglas de diseño detrás de esto: `references/workflow-patterns.md`.

## filter_builder.py

```
python -I scripts/filter_builder.py "high priority bugs assigned to me"
python -I scripts/filter_builder.py "overdue stories in payments" --format json
python -I scripts/filter_builder.py --patterns
```

Las frases exactas se asignan a una biblioteca de filtros con nombre; las solicitudes más largas se construyen a partir de palabras clave (tipo, prioridad, responsable, fechas, estado, etiqueta, área, sprint, bloqueado). El resultado usa la sintaxis neutral de `references/filter-expressions.md`. Lee el resultado antes de usarlo: una palabra desconocida puede interpretarse como un área (el script lo indica en una nota).

## space_structure_generator.py

```
python -I scripts/space_structure_generator.py assets/samples/team.json
python -I scripts/space_structure_generator.py team.json --format plan
```

Entrada: `name`, `size`, `type` (engineering, product, marketing, support, operations o project) y `projects`. La salida incluye etiquetas por página, sugerencias de permisos y notas de dimensionamiento. El formato `plan` lista pasos ordenados de crear bajo un padre. Patrones: `references/doc-space-architecture.md`.

## content_audit.py

```
python -I scripts/content_audit.py assets/samples/pages.json --today 2026-06-01
```

Entrada: lista de páginas con `title`, `last_modified`, `view_count`, `author`, `labels`, `word_count`. Valores por defecto: desactualizada tras 90 días, obsoleta tras 180, interés bajo con menos de 5 vistas, sobredimensionada por encima de 5,000 palabras, subdimensionada por debajo de 50. Los pesos están en `references/doc-content-governance.md`. Pasa `--today` para que una ejecución sea reproducible.

## permission_audit.py

```
python -I scripts/permission_audit.py assets/samples/permission-grants.json
python -I scripts/permission_audit.py assets/samples/permissions.json --format json
```

Entrada: una lista de esquemas con permisos otorgados, o un documento de esquema que expande roles a grupos. Las reglas y el puntaje están en `references/permission-schemes.md`.

## template_scaffolder.py

```
python -I scripts/template_scaffolder.py --list
python -I scripts/template_scaffolder.py meeting-notes --out templates/meeting-notes.md
python -I scripts/template_scaffolder.py custom --title "Workshop" --sections "Overview,Goals,Action items"
```

Tipos: meeting-notes, decision-record, runbook, project-kickoff, retrospective, how-to-guide, status-report. Cada archivo empieza con un encabezado de responsable, versión, estado, creación y última revisión, una lista de contenido cuando tiene cuatro o más secciones, y termina con un historial de cambios, como exige `references/template-governance.md`. Los marcadores de posición son `{{PROJECT_NAME}}`, `{{DATE}}` y `{{OWNER}}`.

## Seguridad

- Los scripts leen solo el archivo que nombras y escriben solo con `--out`.
- Nunca pongas nombres reales, credenciales ni datos personales en los archivos de entrada; usa roles y nombres de grupo.
- Un reporte limpio es evidencia, no prueba: aun así prueba el flujo de trabajo, el filtro o el permiso con un usuario de ejemplo.

## Cómo saber que funcionó

- `python -I scripts/<name>.py --help` imprime el uso de cada script y cada entrada de ejemplo se ejecuta sin errores.
- El ejemplo de flujo de trabajo obtiene 100 y el ejemplo de permisos otorgados informa un hallazgo crítico con código de salida 1.
- Un reporte de tu propia entrada lleva a una decisión registrada por cada hallazgo.
