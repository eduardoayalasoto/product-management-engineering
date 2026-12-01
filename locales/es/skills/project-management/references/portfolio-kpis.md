# KPI de portafolio y de entrega

Propósito: los indicadores que da seguimiento un gerente de proyecto o dueño de portafolio, cada uno con una fórmula y una meta, agrupados en entrega, calidad, salud del equipo, portafolio, valor estratégico y riesgo.
Úsalo cuando: elijas qué poner en un tablero, fijes metas o verifiques si un reporte confunde movimiento con valor.

Las metas son puntos de partida; calíbralas con tu historial durante el primer trimestre y escribe el valor calibrado junto a cada KPI.

## Entrega

| KPI | Fórmula | Meta |
|---|---|---|
| Velocidad | Trabajo completado por iteración | Estable dentro de 10 por ciento |
| Previsibilidad | Completado / comprometido x 100 | 80 por ciento o más |
| Tiempo de ciclo | Tiempo desde que empieza hasta que termina | Tendencia a la baja |
| Tiempo de entrega (lead time) | Tiempo desde que se solicita hasta que termina | Menos de 2 iteraciones |
| Rendimiento (throughput) | Elementos terminados por iteración o semana | Estable o en alza |

Medidas de flujo, percentiles y pronósticos: `references/flow-forecasting.md`. Métricas de iteración a fondo: `/pm:scrum`, `/pm:cadence`.

## Calidad

| KPI | Fórmula | Meta |
|---|---|---|
| Tasa de defectos que escapan | Defectos en producción / elementos entregados x 100 | Menos de 5 por ciento |
| Tasa de retrabajo | Reabiertos / completados x 100 | Menos de 10 por ciento |
| Cobertura de pruebas | Líneas cubiertas / líneas totales x 100 | Más de 80 por ciento |

## Salud del equipo

| KPI | Fórmula | Meta |
|---|---|---|
| Trabajo no planeado | No planeado / trabajo total x 100 | Menos de 20 por ciento |
| Tiempo bloqueado | Horas bloqueadas / horas totales x 100 | Menos de 10 por ciento |
| Incumplimientos del límite de trabajo en curso | Veces excedido / iteraciones x 100 | Menos de 15 por ciento |
| Utilización | Asignado / disponible x 100 | 70 a 85 por ciento (75 a 85 de promedio en un portafolio) |

## Portafolio

| KPI | Fórmula | Meta |
|---|---|---|
| Entrega a tiempo | Proyectos en cronograma / total (o dentro de 10 por ciento del plazo planeado) | Más de 80 a 85 por ciento |
| Variación de presupuesto | (Real - presupuesto) / presupuesto x 100 | Dentro de 5 a 10 por ciento |
| Puntaje de calidad | Calificación compuesta | Más de 85 |
| Alineación estratégica | Proyectos ligados a una meta / total, o inversión alineada con las prioridades | Más de 80 por ciento de los proyectos; más de 95 por ciento de la inversión |
| Cobertura de riesgos | Riesgos con un plan activo / total | Más de 90 por ciento |

## Valor estratégico

| KPI | Meta |
|---|---|
| Retorno logrado: proyectos que cumplen sus proyecciones dentro de 12 meses | Más de 90 por ciento |
| Balance de innovación (operar / crecer / transformar) | Cerca de 70 / 20 / 10 |
| Satisfacción de los interesados (promedio ejecutivo) | Más de 8.5 sobre 10 |
| Tiempo a valor después de la conclusión | Menos de 6 meses en promedio |

## Riesgo

| KPI | Meta |
|---|---|
| Exposición | Dentro del apetito aprobado (`references/risk-quantification.md`) |
| Tiempo de resolución | Menos de 30 días en medios, menos de 7 días en altos |
| Eficiencia de costo de la mitigación | Menos de 20 por ciento del EMV total |
| Exactitud de la probabilidad | Más de 70 por ciento de las evaluaciones resultaron acertadas |

## Leer los KPI con honestidad

- Combina un indicador de velocidad con uno de calidad y uno de valor; los conjuntos solo de actividad (tareas cerradas, horas registradas) muestran movimiento, no valor.
- Mira cuatro vistas del valor: valor actual (lo que los usuarios obtienen ahora), valor no realizado (lo que todavía es posible), tiempo de llegada al mercado, capacidad de innovar. La mayoría de los equipos mide solo el tiempo de llegada al mercado.
- Compara el estado derivado con el autorreportado; una brecha es lo primero que hay que investigar (`references/health-review.md`).
- Cada KPI tiene un dueño, una fuente, una fecha de revisión y una decisión a la que informa; un número sobre el que nadie actúa se elimina.

Mejora continua del portafolio: captura las lecciones de cada proyecto cerrado, actualiza probabilidades y estimaciones con los resultados, revisa si el modelo de priorización predijo bien, aplica una encuesta trimestral breve a interesados y equipos.

## Cómo saber que funcionó

- Cada KPI del tablero tiene una fórmula, una meta calibrada, un dueño y una fuente.
- El conjunto cubre entrega, calidad y valor, no solo actividad.
- La última revisión cambió al menos una decisión por causa de un KPI, o eliminó un KPI que nadie usaba.
