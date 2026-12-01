# Scripts de discovery

Propósito: pequeños ayudantes de línea de comandos para las rutinas de discovery de esta skill. Cada uno es Python 3.9 o posterior sin dependencias (solo biblioteca estándar), sin red, y no escribe nada en disco.
Úsalo cuando: quieres una primera pasada rápida y repetible; el resultado apoya tu criterio y nunca reemplaza la lectura de la evidencia.

Corre cada uno con `python -I <script> --help`. Todos tienen una muestra integrada para que veas primero la forma del resultado.

| Script | Qué hace | Llamada típica | Códigos de salida |
|---|---|---|---|
| `scripts/interview_analyzer.py` | Etiqueta transcripciones por dolor, deleite, pedidos, trabajos, números, rivales; reporta los temas planteados por 3 o más participantes | `python -I scripts/interview_analyzer.py p1.txt p2.txt p3.txt --competitors "name a,name b"` | 0 |
| `scripts/assumption_mapper.py` | Ordena los supuestos por riesgo x (1 - certeza), nombra el cuadrante y sugiere un tipo de prueba | `python -I scripts/assumption_mapper.py assumptions.csv --top 10` | 0, 2 entrada inválida |
| `scripts/ost_lint.py` | Revisa un árbol de oportunidades guardado como JSON contra cinco reglas de estructura | `python -I scripts/ost_lint.py tree.json` | 0 limpio, 2 violaciones, 3 ilegible |
| `scripts/discovery_cadence.py` | Puntúa el hábito de conversaciones semanales a partir de un registro en JSON | `python -I scripts/discovery_cadence.py log.json --as-of 2026-06-02` | 0, 2 ilegible, 5 muy pocas entrevistas |

## Formas de entrada

- **CSV de supuestos:** columnas `assumption,category,risk,certainty`; riesgo y certeza entre 0 y 1; categorías desirability, viability, feasibility, usability (las demás reciben una prueba genérica).
- **JSON del árbol:** `outcome` con `statement` y `metric`; `opportunities` con `statement`, `target` opcional, `children` y `solutions`; cada solución tiene `statement` y `tests` (una lista de `assumption` y `type`); las `solutions` en el nivel superior son huérfanas.
- **JSON del registro de cadencia:** `outcome`, `interviews` (date, participant, outcome_linked, assumptions_tested) y `assumption_tests` (date, assumption, result con valor validated, invalidated o inconclusive).

## Límites que conviene recordar

- El etiquetador de entrevistas empareja palabras, no significado; no detecta la ironía ni el contexto. Revisa cada línea marcada.
- Los puntajes de prioridad son tan buenos como el riesgo y la certeza que asignes; asígnalos en grupo, primero de forma independiente (regla de puntuación en grupo en `/pm:definition`).
- El puntaje de cadencia mide el hábito, no la calidad del aprendizaje. Un puntaje saludable sin decisiones que hayan cambiado significa que las conversaciones no alimentan el árbol.
- No pegues datos personales en archivos compartidos; usa ids de participantes y sigue las reglas de consentimiento del proyecto (`/pm:legal-privacy`).

Método detrás de cada herramienta: `references/interview-analysis.md`, `references/assumptions.md`, `references/opportunity-solution-tree.md`, `references/discovery-sprint-and-cadence.md`.

## Cómo saber que funcionó

- Cada script corre con `python -I <script> --help` y con su `--sample` sin errores.
- Los resultados que guardas en un registro citan el archivo de entrada y su fecha.
- Un hallazgo marcado se comparó con el texto fuente antes de entrar a una decisión.
