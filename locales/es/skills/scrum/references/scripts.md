# Scripts de Scrum

Propósito: cómo ejecutar los cuatro scripts de Python incluidos, qué entrada necesita cada uno, qué producen y qué no pueden decirte.
Úsalo cuando: quieres números detrás de una planificación, un pronóstico, una revisión de salud o una retrospectiva. Todos los scripts son Python 3.9 o posterior con biblioteca estándar, funcionan sin conexión y reciben JSON.

Ejecútalos en modo aislado, por ejemplo `python -I scripts/velocity_analyzer.py scripts/sample_sprint_data.json`. Cada uno admite `--help`. Muestras: `scripts/sample_sprint_data.json` (seis sprints, cinco retrospectivas) y `scripts/sample_epic.json`.

## Entrada

Un archivo JSON con `sprints` y `retrospectives`; constrúyelo a partir del registro de sprints y del registro de impedimentos (`references/scrum-vs-this-plugin.md`).

```json
{
  "team_info": {"size": 5},
  "sprints": [
    {"sprint_number": 1, "planned_points": 23, "completed_points": 18,
     "added_points": 3, "removed_points": 2, "carry_over_points": 5,
     "stories": [{"points": 5, "status": "done", "blocked_days": 0}],
     "blockers": [{"resolution_days": 2}],
     "ceremonies": {"daily": {"attendance_rate": 0.92, "engagement_score": 0.85}}}
  ],
  "retrospectives": [
    {"sprint_number": 1, "attendees": 5, "went_well": ["..."], "to_improve": ["..."],
     "action_items": [{"description": "...", "owner": "role", "priority": "high",
                       "status": "done", "completed_sprint": 2}]}
  ]
}
```

Usa roles, no nombres de personas, en los responsables. Exporta desde tu herramienta de seguimiento y asigna los campos; un script nunca llama a una herramienta de seguimiento.

## velocity_analyzer.py

Promedios móviles (3 y 5), volatilidad (coeficiente de variación), tendencia de seis sprints, valores atípicos más allá de dos desviaciones estándar, precisión del compromiso y un pronóstico Monte Carlo.

Opciones: `--format text|json`, `--sprints-ahead 6`, `--target 110` (probabilidad de alcanzar un total), `--method normal|bootstrap`, `--iterations 10000`, `--seed 7` (fija la semilla para que las ejecuciones se repitan).
Necesita 3 sprints o más; seis o más para bandas creíbles. Lee las bandas como «X por ciento de confianza de al menos N puntos». Método y salvedades: `references/velocity-forecasting.md`.

## sprint_health_scorer.py

Seis dimensiones ponderadas hasta una puntuación de 0 a 100, una calificación, una tendencia por sprint y un orden de intervención. Necesita 2 sprints o más con los campos de cada dimensión; las que no puede puntuar se listan y los pesos se renormalizan. Definiciones: `references/sprint-health-and-metrics.md`.

## retro_analyzer.py

Cumplimiento de acciones (global, por prioridad, por responsable, sprints para terminar), temas recurrentes, temas persistentes, un balance de sentimiento por palabras clave, una etapa de madurez y una recomendación de cuántas acciones nuevas tomar (como máximo tres cuando el cumplimiento está por debajo del 60 por ciento). Necesita 3 retrospectivas o más para tendencias y madurez; con menos entrega conteos y temas. Los temas y el sentimiento por palabras clave son toscos: úsalos para abrir una conversación. Contexto: `references/events-review-retrospective.md`, `references/team-dynamics.md`.

## story_generator.py

Genera borradores de historias a partir de un archivo de épica (`--sample` imprime uno): un criterio Dado-Cuando-Entonces más extras según el tamaño, una estimación de puntos, una estimación de prioridad y una revisión INVEST; habilitadores para requisitos técnicos. Con `--capacity N` carga un sprint: comprometido hasta el 85 por ciento de la capacidad, extra (stretch) hasta el 100 por ciento, y los elementos de más de 8 puntos marcados como «split first». Son borradores: reescribe cada historia y deja que el equipo la dimensione. Patrones: `references/user-story-patterns.md`, `references/product-owner-craft.md`.

## Límites

- Las muestras pequeñas dan resultados amplios e inestables; los scripts lo indican, pero no impiden ejecutarlos.
- Las métricas no capturan el contexto: cambios en el equipo, feriados, dependencias. Léelas junto con tus notas.
- Nunca publiques una puntuación o un pronóstico sin los datos que los respaldan, y nunca uses un número para clasificar a personas o equipos.
- La salida es un borrador para que el equipo la discuta; el product owner o el scrum master decide qué entra en un informe.

## Cómo saber que funcionó

- Cada script se ejecuta con `python -I <script> --help` y con su archivo de muestra sin errores.
- Un pronóstico o puntuación compartido con otros nombra el archivo de entrada, la cantidad de sprints usados y cualquier dimensión sin puntuar.
- Menos sprints que el mínimo produjeron un mensaje de error claro en lugar de un número.
- El archivo de entrada se construyó a partir de los registros y contiene roles, no nombres.
