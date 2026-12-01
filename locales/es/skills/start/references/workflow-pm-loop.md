# Flujo: pm-loop (llevar una meta de entrega a un cierre verificado)

Propósito: convertir una meta de entrega en un ciclo acotado en el que cada paso tiene evidencia y cuyo final es un estado nombrado, para que el trabajo cierre por verificación y no por optimismo.
Úsalo cuando: tengas una meta en lugar de una pregunta ("lograr que se acepte el paquete de revisión", "subir el puntaje de salud por encima de 70"), o una lista de tareas en la que los agentes ejecutarán pasos.

Método detrás: `/pm:project-management` (el manual del ciclo de PM, el pronóstico de flujo y el gobierno de entrega con agentes).

## Pasos (las compuertas bloquean: no avances sin pasarlas)

1. **Compuerta de entrada.** La meta debe nombrar un resultado observable y la verificación que lo prueba (un comando, un reporte guardado, un umbral). Si es vaga, corre primero el interrogatorio del plan (`references/workflow-grill-pm.md`), una pregunta por turno.
2. **Observa.** Lee el estado real: la exportación del gestor, los registros (`/pm:risks`, `/pm:dependencies`), el último reporte. Si una fuente no se puede leer, dilo y continúa con el resto; nunca llenes de memoria. Calcula medidas de flujo y salud con los scripts de project-management cuando exista una exportación de tareas o datos del proyecto.
3. **Planea.** Escribe la lista de tareas: id, título, responsable humano, quién ejecuta (persona o agente), revisor humano para las tareas de agentes, aceptación como un comando o un criterio numérico. Corre la compuerta del ciclo en modo de plan; corrige cada violación (responsable, revisor, aceptación verificable, evidencia) antes de ejecutar.
4. **Ejecuta una tarea a la vez.** Elige la tarea de mayor apalancamiento, haz un cambio acotado y reversible, registra la evidencia. Un reintento significa un enfoque cambiado; como máximo 3 intentos por tarea y 12 iteraciones por meta.
5. **Verifica.** Corre la verificación de aceptación de la tarea. Alguien o algo distinto de quien actuó juzga el resultado; nunca edites la verificación para que pase. Usa también las compuertas propias de la etapa (`/pm:quality-launch` para liberaciones, `/pm:cadence` para ceremonias).
6. **Cierra.** Corre la compuerta en modo de cierre. Si alguna tarea no está hecha ni exenta, el cierre se rechaza: termínala, escálala u obtén una exención de una persona con su razón. Luego reporta: tareas, estatus, evidencia, exenciones y las medidas antes y después.

## Estados de parada

| Estado | Significado | Siguiente |
|---|---|---|
| Éxito | Todas las tareas hechas o exentas con razones, la compuerta pasa | Reporta y registra en `/pm:records` |
| Sin operación limpia | No había nada que hacer | Registra y sal |
| Bloqueado | Una dependencia o una brecha de datos | Regístralo (`/pm:dependencies`), nombra al responsable |
| Requiere aprobación | Un paso destructivo o sujeto a autoridad | Pregunta al aprobador nombrado (`/pm:access-control`) |
| Agotado | Se usó el presupuesto con trabajo pendiente | Escala con la evidencia; nunca lo reportes como éxito |
| Estancado | Sin avance a lo largo de varias rondas | Cambia el enfoque o la meta; escala |

## Qué skill llama cada paso

| Paso | Skill |
|---|---|
| Observar, planear, cerrar | `/pm:project-management` |
| Ejecutar el trabajo del proyecto | `/pm:cadence`, `/pm:definition`, `/pm:capacity-changes` |
| Riesgos y bloqueos | `/pm:risks`, `/pm:dependencies` |
| Quién decide y a quién se informa | `/pm:stakeholders`, `/pm:project-management` (directorio RACI) |
| Trabajo ejecutado por agentes | `/pm:ai-in-product`, `/pm:delegation` |

## Reglas

- Los agentes contribuyen; una persona nombrada es dueña de cada tarea y revisa cada tarea de agente.
- Estado fresco antes de cada acción de consecuencia.
- Cada escalamiento nombra un rol y adjunta la bitácora de evidencia.
- Nada se escribe en archivos, se envía ni se publica sin la aprobación del usuario.

## Cómo saber que funcionó

- El plan pasó la compuerta antes de ejecutar, y la compuerta de cierre pasó (o un rechazo se reportó con honestidad).
- Cada tarea hecha tiene evidencia, y cada exención tiene una razón de una persona.
- La ejecución terminó en uno de los estados de parada nombrados, y toda ejecución agotada o estancada muestra un escalamiento.
