# Medidas de flujo y pronóstico probabilístico

Propósito: medir cómo se mueve el trabajo (trabajo en curso, rendimiento, tiempo de ciclo, antigüedad), fijar una expectativa de nivel de servicio y responder «¿cuándo estará listo?» con un rango y una confianza, no con una fecha.
Úsalo cuando: se pida una fecha, el equipo reporte velocidad o puntos de historia como pronóstico, o la entrega se sienta lenta y se desconozca la causa.

Un script calcula todo lo de abajo a partir de una exportación de tareas: `references/scripts.md` (`flow_metrics.py`). Las medidas a nivel de sprint (velocidad, ceremonias) están en `/pm:scrum`.

## Las cuatro medidas de flujo

| Medida | Definición | Por qué importa |
|---|---|---|
| Trabajo en curso (WIP) | Elementos iniciados y no terminados | Demasiado WIP alarga todo |
| Rendimiento (throughput) | Elementos terminados por unidad de tiempo (semana) | La entrada del pronóstico |
| Tiempo de ciclo | Tiempo transcurrido desde que empieza hasta que termina | Cuánto tarda un elemento |
| Antigüedad del elemento | Tiempo transcurrido de los elementos iniciados y no terminados | La alerta más temprana de un retraso |

Además, una **expectativa de nivel de servicio (SLE)**: «los elementos de este tipo terminan en N días, X por ciento de las veces». Por defecto: N = el percentil 85 del tiempo de ciclo. Mide cuántos elementos terminados cayeron dentro de ella (cumplimiento).

La antigüedad es un indicador adelantado: un elemento en curso más viejo que el percentil 85 ya está fuera de la expectativa. El tiempo de ciclo solo te lo dice después. Donde falta la marca de tiempo de inicio, el tiempo de ciclo medido de creado a terminado lo sobrestima; dilo junto al número.

## Percentiles, no promedios

Los tiempos de ciclo están sesgados, así que el promedio engaña. Reporta los percentiles 50, 85 y 95. Comprométete externamente en el 85, planea internamente en el 50 y usa el 95 como margen para el riesgo de cola.

## Pronóstico Monte Carlo

Para responder «cuándo estarán terminados N elementos»:
1. Toma el conteo semanal de elementos terminados durante todo el periodo observado, incluidas las semanas con cero (son observaciones reales; omitirlas vuelve optimista el pronóstico).
2. Repite 10,000 veces: elige al azar una semana del historial, réstale su conteo a N y cuenta las semanas hasta que N llegue a cero.
3. Lee los percentiles 50, 70, 85 y 95 de las semanas.

Reglas:
- Rehúsa pronosticar con menos de 10 elementos terminados o menos de 4 semanas observadas: un historial escaso da un sinsentido con aire de seguridad.
- Usa una semilla aleatoria fija para que los mismos datos den la misma respuesta (rastro de auditoría).
- Responde como un rango con una confianza: «85 por ciento de probabilidad de terminar en 10 semanas», nunca una sola fecha.
- Vuelve a ejecutarlo cada semana; un pronóstico es un número vivo. Para un pronóstico por fecha («para esta fecha, ¿cuántos elementos?») aplica el mismo método hacia adelante.
- Divide primero los elementos a un tamaño parecido; tamaños muy dispares debilitan el método (`/pm:definition`).

## Medidas de resultado por encima del flujo

El flujo dice si la entrega es fluida, no si es valiosa. Combínalo con: resultados de entrega (estabilidad, tiempo de entrega, fallas y recuperación), las cuatro vistas de valor de `references/portfolio-kpis.md` y un abanico que abarque satisfacción, desempeño, actividad, comunicación y eficiencia (un conjunto hecho solo de conteos de actividad es el antipatrón conocido). Donde las herramientas o los agentes aumentan la producción individual, verifica que también haya subido la entrega a nivel de equipo; amplifican las fortalezas y debilidades existentes de un equipo.

## Leer los números

| Patrón | Causa probable | Primera acción |
|---|---|---|
| WIP alto, rendimiento bajo | Se empieza demasiado | Limita el WIP; termina antes de empezar |
| Elementos viejos que se acumulan | Trabajo bloqueado o poco claro | Concentra al equipo en el más viejo; divídelo o descártalo |
| Brecha amplia entre el percentil 50 y el 95 | Tamaños mezclados o esperas ocultas | Divide; mapea las etapas de espera |
| Rendimiento estable, fechas aún incumplidas | Fecha prometida en el percentil 50 | Replantea en el 85 con supuestos |

## Cómo saber que funcionó

- Todo pronóstico es un rango con un nivel de confianza, producido con al menos 10 elementos terminados, con la semilla y la ventana de datos anotadas.
- La antigüedad de los elementos se revisa cada semana y los elementos más viejos que el percentil 85 tienen una respuesta con nombre.
- La SLE y su cumplimiento aparecen en el reporte semanal, y los compromisos de fecha citan el percentil 85.
