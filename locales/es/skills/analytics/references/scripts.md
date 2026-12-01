# Scripts de analytics

Propósito: dos pequeños ayudantes de línea de comandos, uno para el tamaño de muestra y otro para tablas de retención, cohortes y embudo. Python 3.9 o posterior sin dependencias (solo biblioteca estándar), sin red, solo lectura.
Úsalo cuando: quieres un número rápido y reproducible para contrastar con tu almacén de datos o con tu herramienta de analítica de producto; guarda el comando y el rango de fechas de entrada junto con el resultado.

| Script | Qué hace | Llamada típica | Códigos de salida |
|---|---|---|---|
| `scripts/sample_size.py` | Muestra por variante y total para una prueba de dos tasas; días a partir del tráfico; muestra el costo de reducir el MDE a la mitad | `python -I scripts/sample_size.py --baseline 0.12 --mde 0.02 --mde-type absolute --daily-traffic 4000` | 0, 2 entrada inválida |
| `scripts/metrics_calc.py` | Retención del día N, tablas de cohortes por semana o mes y conversión del embudo a partir de un CSV de eventos | `python -I scripts/metrics_calc.py cohort events.csv --grain month --max-age 6` | 0, 2 entrada inválida |

Corre `python -I <script> --help` para ver las opciones; `--sample` corre cada uno con datos integrados.

## Formas de entrada

- **Retención y cohortes:** columnas `user_id,cohort_date,activity_date` (fechas como YYYY-MM-DD); los nombres de columna se pueden reasignar. Usa identificadores seudónimos, nunca nombres ni datos de contacto (`/pm:legal-privacy`).
- **Embudo:** columnas `user_id,stage`, una fila por etapa alcanzada; indica el orden de las etapas con `--stages`; `--strict` cuenta a un usuario en una etapa solo si alcanzó todas las anteriores.

## Definiciones y límites

- La retención aquí es «activo exactamente el día N»; la retención móvil o «dentro de N días» es más alta, así que indica cuál citas.
- Las cohortes de menos de cinco usuarios se marcan como pequeñas; no interpretes sus tasas.
- El tamaño de muestra usa la aproximación normal para dos proporciones, una métrica primaria y un horizonte fijo. Otros diseños (varias variantes, miradas repetidas, métricas continuas) necesitan otros métodos.
- Nada de esto revisa la calidad de los datos: busca primero duplicados, zonas horarias y días faltantes (`references/usage-data-investigation.md`).

Conceptos: `references/experiment-statistics.md`, `references/metric-frameworks.md`, `references/cohort-analysis.md`.

## Cómo saber que funcionó

- Cada script corre con `--help` y `--sample` sin errores.
- Un número citado lleva su comando, su archivo de entrada y su rango de fechas.
- Las cohortes pequeñas y la definición de retención se indican junto a cualquier cifra compartida.
