# Scripts para la gestión de proyectos

Propósito: qué hace cada script incluido, su entrada, sus códigos de salida y cómo ejecutarlo.
Úsalo cuando: quieras un número calculado siempre de la misma manera (puntaje de salud, exposición al riesgo, brecha de capacidad, medidas de flujo, puerta de ciclo) en lugar de a mano.

Todos los scripts son Python 3.9 o posterior de biblioteca estándar, leen un archivo JSON, no escriben nada en disco, no usan la red e imprimen los resultados en pantalla. Cada uno tiene `--help` y `--sample`, que imprime una entrada válida. Ejecútalos de forma aislada, desde la carpeta de la skill:

```
python -I scripts/<name>.py --help
python -I scripts/<name>.py --sample > input.json
python -I scripts/<name>.py input.json
```

El encabezado de cada uno dice: adaptado de un proyecto con licencia MIT; consulta el `NOTICE.md` del repositorio.

| Script | Qué hace | Claves de entrada | Códigos de salida | Referencia del método |
|---|---|---|---|---|
| `scripts/project_health.py` | Califica cronograma, presupuesto, alcance, calidad y riesgo (pesos 25, 25, 20, 20, 10), deriva verde, ámbar o rojo, el nivel de intervención, y marca los proyectos reportados más verdes de lo que se derivó | `projects[]`: fechas, presupuesto, funciones, defectos, cobertura, `risk_score`, `reported_rag` | 0 bien, 1 un proyecto en rojo o sandía, 2 entrada ilegible | `references/health-review.md` |
| `scripts/risk_analysis.py` | Puntaje ponderado, nivel, banda de respuesta, valor monetario esperado, exposición correlacionada del portafolio, valores de tres puntos y percentiles del cronograma con semilla; reporta los riesgos abiertos sin dueño o sin mitigación | `risks[]`, `correlations[]`, `schedule_tasks[]` | 0 bien, 1 falta un dueño o una mitigación o un puntaje supera 18, 2 entrada ilegible | `references/risk-quantification.md` |
| `scripts/capacity_plan.py` | Horas efectivas después de la carga indirecta, bandas de utilización, horas requeridas frente a asignación, candidatos por habilidad, escenarios hipotéticos | `people[]`, `work[]`, `scenarios[]`, `overhead` opcional | 0 bien, 1 alguien en nivel crítico o una brecha positiva, 2 entrada ilegible | `references/capacity-and-resources.md` |
| `scripts/flow_metrics.py` | Trabajo en curso, rendimiento, percentiles 50, 85 y 95 del tiempo de ciclo, antigüedad de los elementos con alertas, cumplimiento de la SLE, pronóstico Monte Carlo con semilla mediante `--forecast N` | lista de tareas con `created`, `started`, `resolved`, `status` | 0 bien, 2 entrada ilegible, 3 pronóstico rechazado por historial escaso | `references/flow-forecasting.md` |
| `scripts/loop_gate.py` | Verifica un plan de ciclo contra las puertas G1 a G6 en modo plan o cierre | `goal`, `budgets`, `tasks[]` | 0 pasa, 2 violaciones del plan, 3 entrada ilegible, 4 cierre rechazado | `references/agentic-delivery-governance.md` |

## Notas de uso

- Las fechas son `YYYY-MM-DD`. `project_health.py` acepta `--as-of` para obtener resultados repetibles; `flow_metrics.py` usa la fecha más reciente de los datos, nunca el reloj; las simulaciones usan una semilla fija (`--seed`).
- Los scripts calculan; no deciden. Un rojo o el rechazo de una puerta abre una conversación con el rol responsable final (`references/raci-and-contact-matrix.md`).
- El puntaje que imprime el script de riesgos es un puntaje de análisis ponderado; el registro de `/pm:risks` conserva su propio puntaje P x I sin ponderar. No los mezcles en una misma columna.
- La calidad de la entrada acota la calidad de la salida: si hay campos en blanco o inventados, dilo junto al resultado.

## Cómo saber que funcionó

- `python -I scripts/<name>.py --help` imprime el uso de cada script y `--sample` imprime un JSON que el script acepta.
- Ejecutar un script dos veces sobre el mismo archivo (mismo `--as-of` y `--seed`) imprime el mismo resultado.
- Un reporte que cita un número de un script nombra el script, el archivo de entrada y la fecha.
