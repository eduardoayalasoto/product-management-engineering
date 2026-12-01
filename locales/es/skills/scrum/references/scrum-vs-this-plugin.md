# Scrum frente a la cadencia y los registros de este plugin

Propósito: mostrar dónde cae en este plugin cada evento, artefacto y responsabilidad de Scrum, para que un equipo Scrum use `/pm:cadence` y los registros sin duplicarlos, y un equipo con ritmo semanal pueda tomar prestadas las reglas de Scrum.
Úsalo cuando: adoptas Scrum dentro de un proyecto que ya funciona con `/pm:cadence`, o te preguntas qué skill es dueña de una ceremonia. El texto genérico de las ceremonias se queda en `/pm:cadence`; este archivo solo mapea y anota las diferencias.

## Ritmo

`/pm:cadence` supone una planificación al inicio de la semana, un daily en los días laborales, una revisión al final de la semana y un informe semanal después. La unidad de Scrum es el sprint, de una a cuatro semanas. Un sprint de una semana se mapea uno a uno; para un sprint de dos semanas, trata la planificación y la revisión como los eventos del sprint y conserva el informe semanal y la revisión semanal de riesgos y dependencias en la otra semana. Los días de ritual y las carpetas vienen del perfil del proyecto; define ahí la duración del sprint y el día de inicio (`/pm:profile-setup`).

## Eventos

| Scrum | En este plugin | Agrega de Scrum |
|---|---|---|
| Sprint | El periodo entre la planificación y la revisión | Duración fija, objetivo estable, solo el product owner puede cancelarlo |
| Planificación del sprint | `/pm:cadence`, Planificación, y su guía de planificación del sprint y capacidad | Tres temas (por qué, qué, cómo), pronóstico y no promesa, el objetivo como compromiso, primero el arrastre (`references/events-planning-daily-refinement.md`) |
| Daily scrum | `/pm:cadence`, Daily, con el registro de impedimentos y la escalera de escalamiento | Lo llevan los desarrolladores; su propósito es el avance hacia el objetivo del sprint; formatos (`references/events-planning-daily-refinement.md`) |
| Revisión del sprint | `/pm:cadence`, Revisión, y su guía de revisión del sprint | Sesión de trabajo con interesados; backlog y pronóstico actualizados en la sala (`references/events-review-retrospective.md`) |
| Retrospectiva | `/pm:cadence`, Retrospectiva, y la guía de la retrospectiva a la mejora | Ocho formatos, señales de alerta, límites de acciones (`references/retro-formats.md`) |
| Refinamiento del backlog | Sin ceremonia: `/pm:definition` (criterios, «Terminado cuando») y `/pm:strategy` (orden) | Sesión semanal, filtro de preparación, cerca de dos sprints listos (`references/product-owner-craft.md`) |

No son eventos de Scrum y se conservan de este plugin: el informe ejecutivo semanal (voz y reglas en `/pm:stakeholders`), la nota de traspaso y las minutas de reunión. Rodean al sprint, no están dentro de él.

## Artefactos y compromisos

| Scrum | En este plugin |
|---|---|
| Objetivo del producto | La estrategia y los objetivos del producto (`/pm:strategy`) en una frase |
| Product backlog | Los entregables del plan y el backlog que usa el equipo; los elementos siguen `/pm:definition` |
| Objetivo del sprint | Las metas de la semana en `/pm:cadence`, Planificación, escritas como un solo resultado |
| Backlog del sprint | El plan de actividades con responsable y día, y las tareas en tu herramienta de seguimiento |
| Incremento | Lo que se demostró en la revisión; «terminado» solo si se mostró funcionando |
| Definición de terminado | El criterio «Terminado cuando» de cada entregable, más la definición de todo el equipo (`references/artifacts-and-commitments.md`) |
| Definición de listo | La verificación de factibilidad en la planificación más el filtro de preparación (`references/product-owner-craft.md`) |

## Registros

| Necesidad de Scrum | Registro | Notas |
|---|---|---|
| Historial de sprints | Registro de sprints en `/pm:work-system-setup` | Columnas: sprint, objetivo, inicio, fin, capacidad, comprometido, completado, arrastrado, salud, notas |
| Impedimentos | Registro de impedimentos en `/pm:work-system-setup` | Una fila por bloqueo el día en que se plantea |
| Riesgos | `/pm:risks` | Los impedimentos que amenazan sprints posteriores se vuelven riesgos |
| Necesidades externas | `/pm:dependencies` | Elementos en espera de otros equipos |
| Decisiones, cambios de alcance | `/pm:records` | Un cambio de alcance a mitad del sprint va en el registro de cambios |
| Cambios en el tamaño del equipo | `/pm:capacity-changes` | Reinicia la línea base de velocidad |

Mapeo de la entrada de los scripts a los registros (`references/scripts.md`):

| Campo del script | Columna del registro |
|---|---|
| planned_points | Comprometido |
| completed_points | Completado |
| carry_over_points | Arrastrado |
| added_points más removed_points | Cambio de alcance, anotado en Notas |
| capacidad del equipo (si se registra) | Capacidad |
| blockers: resolution_days | Registro de impedimentos: Planteado el a Resuelto el |

Conserva los registros como fuente y construye la entrada de los scripts a partir de ellos; no mantengas un segundo registro.

## Responsabilidades

| Scrum | En este plugin |
|---|---|
| Product owner | La persona que decide la prioridad y la aceptación; decisiones registradas mediante `/pm:records` |
| Scrum master | Quien facilita la cadencia y remueve bloqueos; la escalera de escalamiento nombra el siguiente peldaño |
| Desarrolladores | El equipo en los responsables de actividades del plan, por rol y no por persona |
| Interesados | `/pm:stakeholders` y, para un cliente, `/pm:client-governance` |

## Semáforo y salud del sprint

`/pm:cadence` propone verde, amarillo o rojo con un criterio escrito. La puntuación de salud de Scrum (`references/sprint-health-and-metrics.md`) es un instrumento más fino: usa la regla de rojo, amarillo y verde para el informe semanal y la puntuación de seis dimensiones para la retrospectiva del propio equipo. Cuando discrepen, explica la diferencia en lugar de promediar.

## Donde Scrum y este plugin se separan

| Tema | Scrum dice | Valor por defecto del plugin | Resolución |
|---|---|---|---|
| Quién asiste a la revisión | Interesados invitados por el product owner | Usuarios o patrocinadores | Igual; sigue las preguntas fijas del perfil |
| Cambios al plan a mitad del periodo | Alcance renegociado, objetivo fijo | Los cambios al plan se propagan a las piezas derivadas (`/pm:records`) | Renegocia el alcance y luego propaga |
| Acciones de la retrospectiva | Plan del siguiente sprint | Las acciones van al plan o al gestor de tareas | Igual |
| Estimación | Elección del equipo | Puntos o tallas en la guía de planificación del sprint | Igual |
| Roles | Tres responsabilidades | Líder del proyecto y responsables de rol | Mapea como en la tabla de arriba; no dupliques roles |

## Cómo saber que funcionó

- Cada evento de Scrum en el calendario de tu equipo nombra la sección de `/pm:cadence` que lo lleva y ninguno repite ese texto.
- El registro de sprints y el registro de impedimentos son el único lugar donde viven los números del sprint y los bloqueos, y la entrada de los scripts se construye a partir de ellos.
- Un cambio de alcance a mitad del sprint aparece en el registro de cambios y en las notas del registro de sprints.
- El informe semanal cita el criterio del semáforo de la cadencia, y la retrospectiva del equipo cita la puntuación de salud, sin dejar contradicciones sin explicar.
