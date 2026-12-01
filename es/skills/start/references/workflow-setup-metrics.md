# Flujo: setup-metrics (métrica estrella, métricas de insumo y de salud, alertas)

Propósito: definir la métrica única que captura el valor entregado, las palancas que la impulsan, las barreras que deben sostenerse y los umbrales que disparan una acción.
Úsalo cuando: un producto está en prelanzamiento o recién lanzado, la métrica actual "no se siente bien", los equipos necesitan alinearse o las metas necesitan insumos medibles.

## Pasos

| # | Paso | Skill | Salida |
|---|---|---|---|
| 1 | Pregunta: producto o área, etapa (prelanzamiento, reciente, maduro), metas de negocio, métricas existentes y qué está roto, herramientas de analítica | `/pm:measure-operate` | Contexto |
| 2 | Clasifica el juego de negocio: **atención** (tiempo e interacción), **transacción** (compras), **productividad** (mejoras de eficiencia). El juego decide qué tipo de métrica estrella encaja | `/pm:analytics` | Juego |
| 3 | Propón de 2 a 3 candidatas a métrica estrella; pon a prueba cada una contra siete criterios: expresa el valor entregado, anticipa los ingresos, es medible, la entiende todo el equipo, es accionable, no es una métrica de vanidad, no se puede manipular sin entregar valor. Recomienda una con su razón. Los ingresos por sí solos son un indicador rezagado; los usuarios activos diarios cuentan solo si el uso activo equivale a valor | `/pm:analytics` | Métrica estrella con fórmula, fuente, ventana de tiempo |
| 4 | Define de 3 a 5 métricas de insumo que la impulsen directamente, cada una con un equipo dueño, que en conjunto sean mutuamente excluyentes y colectivamente exhaustivas para explicar el movimiento | `/pm:measure-operate` | Tabla de insumos |
| 5 | Define de 3 a 5 métricas de salud que deben mantenerse estables (errores, latencia, volumen de soporte, satisfacción, cancelación) con rango saludable y umbral de deterioro | `/pm:measure-operate` | Tabla de salud |
| 6 | Define de 1 a 2 contramétricas que revelen que se está optimizando en la dirección equivocada (para usuarios diarios, calidad de la sesión) | `/pm:measure-operate` | Tabla de contramétricas |
| 7 | Fija umbrales por métrica: verde, amarillo (investigar), rojo (actuar ya, escalar) y la frecuencia de revisión | `/pm:measure-operate`, `/pm:risks` | Tabla de umbrales |
| 8 | Escribe la especificación del tablero y guárdala; registra la decisión | `/pm:records` | Archivo |

## Especificación del tablero

Métrica estrella (nombre, definición precisa, valor actual si se conoce, meta); tabla de insumos (métrica, definición, dueño, meta, actual); tabla de salud (métrica, rango saludable, amarillo, rojo); tabla de contramétricas (métrica, por qué importa, qué vigilar); árbol de métricas (métrica estrella, cada insumo con el equipo o la acción que lo impulsa, la contramétrica con su señal de deterioro); notas de implementación (fuente de datos por métrica, frecuencia de actualización, herramientas sugeridas); cadencia de revisión (vistazo diario a la métrica estrella y la salud, tendencias de insumos cada semana en la reunión del equipo, análisis profundo mensual de si los insumos mueven la métrica estrella, reevaluación trimestral del marco mismo).

Si solo se pide la métrica estrella, muestra también una tabla de validación (criterio, cumple sí o no, notas), una constelación (métrica estrella, insumos, acciones del equipo) y los antipatrones evitados, por ejemplo por qué no se eligieron los usuarios diarios ni los ingresos. Revisa cada año o cuando cambie el modelo de negocio.

## Reglas

- Prefiere pocas métricas bien instrumentadas a un tablero que nadie consulta.
- Cuando una métrica se vuelve una meta deja de ser una buena medida; las contramétricas protegen contra eso.
- Las métricas de prelanzamiento se definen ahora, pero las líneas base requieren calibración después del lanzamiento.
- Ofrece a continuación: consultas para calcular las métricas y las líneas base de cohortes (`references/workflow-analyze-data.md`), metas construidas sobre el marco (`references/workflow-plan-roadmap.md`), una revisión semanal de métricas en `/pm:cadence`.

## Cómo saber que funcionó

- La métrica estrella tiene fórmula, fuente de datos y ventana de tiempo, y cumple por escrito los siete criterios.
- Cada métrica tiene un dueño, una meta y umbrales verde, amarillo y rojo.
- Existe al menos una contramétrica, y cada métrica indica de dónde salen sus datos.
