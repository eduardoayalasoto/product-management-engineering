# Seguimiento de beneficios

Propósito: después del lanzamiento, verificar en fechas fijas si se están cumpliendo los criterios de éxito del acta constitutiva, y actuar cuando no es así.

Úsalo cuando: cierra un proyecto, un lanzamiento tiene metas como adopción o calidad, o se acerca la fecha de una revisión posterior al lanzamiento.

## Preparación (antes del cierre)

Copia cada criterio de éxito del acta constitutiva (acta constitutiva del proyecto en `/pm:definition`) en la tabla siguiente. Confirma que la fuente de datos existe y quién puede extraerla.

| ID | Métrica | Línea base | Meta | Medición (cómo, de dónde) | Dueño | 30 días | 60 días | 90 días | Estatus |
|---|---|---|---|---|---|---|---|---|---|
| BT-001 | Ejemplo: proporción de usuarios activos que usan la nueva funcionalidad | 0% | 80% al día 90 | Eventos de uso, exportación semanal | Product owner | | | | Abierto |

Valores de estatus: Abierto, En meta, En riesgo, No cumplido, Cumplido.

## Fechas de revisión

| Revisión | Fecha | Pregunta |
|---|---|---|
| Día 30 | lanzamiento + 30 | ¿La tendencia apunta a la meta? ¿Algún problema de calidad? |
| Día 60 | lanzamiento + 60 | ¿Se están cerrando las brechas? ¿Funcionan las acciones? |
| Día 90 | lanzamiento + 90 | ¿Se cumplió la meta? Decide: mantener, mejorar o detener |

Fija metas intermedias (por ejemplo 40%, 65%, 80%) para que el día 30 se juzgue contra algo. Registra la fecha en que se tomó cada medición y su fuente.

## Cómo leer los resultados

| Resultado | Nivel | Reacción |
|---|---|---|
| En la meta intermedia o por encima | En meta | Continúa; anota qué funcionó |
| A menos del 10% de la meta | En riesgo | El dueño propone una acción con fecha |
| Más del 10% por debajo, o en caída | No cumplido | Sigue los pasos de abajo |

## Si no se cumple una meta

1. Revisa primero la medición: definición, calidad de los datos, periodo.
2. Encuentra la causa: habla con quienes no lo usan, revisa los pasos del embudo, revisa la calidad y los tickets de soporte (`references/adoption-and-launch-metrics.md`).
3. Lista opciones: arreglar el producto, mejorar la capacitación o la comunicación, cambiar la meta (con aprobación), aceptar y detener.
4. Abre un elemento de mejora por el canal de ingreso normal (`/pm:definition`, `/pm:capacity-changes`) y dale un dueño y una fecha.
5. Reporta el incumplimiento con la causa primero (reporte ejecutivo en `/pm:stakeholders`). Registra las decisiones en `/pm:records`.
6. Vuelve a medir en la siguiente revisión.

## Cerrar el seguimiento

Al día 90 (o en la última revisión), escribe la lectura final por métrica, la decisión tomada y quién es dueño del monitoreo continuo. Las métricas continuas pasan a operaciones (`/pm:measure-operate`); las lecciones van a la tabla de lecciones aprendidas (`references/project-closure.md`).

## Cómo saber que funcionó

- Cada criterio del acta constitutiva tiene una fila de seguimiento con línea base, meta, dueño y tres fechas.
- Cada revisión tiene una lectura con fecha y un estatus.
- Cada meta no cumplida tiene una causa, una acción y un dueño.
- Existe una decisión final por métrica al día 90.
