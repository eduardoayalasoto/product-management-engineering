# Patrones de flujo de trabajo

Reglas para diseñar la máquina de estados detrás de un elemento de trabajo: estados, transiciones, quién puede mover un elemento, qué debe cumplirse antes y qué ocurre después. Amplía la tabla de estados de `references/tracker-design.md`.

Úsalo cuando: se diseña o repara un flujo de trabajo, la gente discute qué significa un estado, o los elementos se atoran o se saltan puertas de control.

## Principios de diseño

1. Refleja el proceso real; no fuerces estados artificiales.
2. Un estado existe solo donde el elemento espera una acción distinta o a una persona distinta.
3. Cada estado tiene un responsable evidente.
4. Ofrece siempre una ruta de regreso para los elementos rechazados o reabiertos.
5. Separa esperar de trabajar: "In review" (cola) no es "Reviewing" (activo). Elige uno y di cuál.
6. Empieza con cinco estados; agrega uno solo cuando un problema recurrente demuestre que hace falta.

## Categorías de estado

Asigna cada estado a una de tres categorías para que los tableros, filtros y métricas funcionen entre flujos de trabajo.

| Categoría | Significado | Ejemplos |
|---|---|---|
| To do | Sin empezar | Backlog, Open, New |
| In progress | Trabajo activo o en cola | In progress, In review, Testing |
| Done | Terminado | Done, Closed, Released |

Evita una categoría «indefinida»: un estado que nadie puede clasificar es un estado por eliminar.

## Conjuntos de estados por tipo de equipo

| Equipo | Estados |
|---|---|
| Ingeniería | Backlog, Ready, In progress, Code review, QA, Done |
| Soporte | New, Triaged, In progress, Waiting on customer, Resolved, Closed |
| Diseño | Backlog, Research, Design, Review, Approved, Handoff |
| Seguimiento de errores | Open, In progress, Fixed, Verified, Closed (Reopened regresa a Open) |
| Mínimo | Open, In progress, Done |

## Transiciones

Una transición es la acción que mueve un elemento entre dos estados. Nómbrala con un verbo («Start work»), no con el estado de destino.

| Propiedad | Significado |
|---|---|
| Nombre | La etiqueta de la acción |
| Formulario | Datos que se recogen durante el movimiento, solo cuando hagan falta |
| Condiciones | Quién puede dispararla |
| Validadores | Qué debe cumplirse antes de que se ejecute |
| Posacciones | Qué hace el sistema después de que se ejecuta |

### Patrones

| Transición | Condición | Validador | Posacción |
|---|---|---|---|
| Start work | Solo el responsable asignado | El elemento tiene un responsable asignado | Borrar cualquier resolución previa |
| Submit for review | Responsable asignado o líder del proyecto | Todos los elementos hijos están terminados | Comentar «enviado a revisión» |
| Approve | Miembro del grupo de revisores | Hay un comentario | Definir la resolución, notificar |
| Reject | Revisor | Hay un comentario | Regresar a In progress, notificar al responsable |
| Release | Responsable del lanzamiento | La versión del lanzamiento está definida | Notificar a los interesados |
| Close | Líder del proyecto | Tiempo o esfuerzo registrado donde el equipo lo da seguimiento | Definir la resolución |

## Condiciones

| Condición | Úsala cuando |
|---|---|
| Solo el responsable asignado / solo quien reportó | Importa la propiedad |
| Tiene permiso | Un permiso ya modela el derecho |
| En grupo o en rol | Una puerta de control del equipo, por ejemplo los revisores |
| Hijos resueltos | El padre debe esperar a los subelementos |
| Viene del estado X | No se debe saltar un paso |

Combinación: varias condiciones en una transición deben cumplirse todas (AND). Para OR, crea transiciones paralelas con condiciones distintas.

## Validadores

| Validador | Verifica |
|---|---|
| Campo obligatorio | Un campo está lleno |
| El campo cambió | El campo cambió durante el movimiento |
| Coincidencia de patrón | Un campo sigue un formato |
| Tiene permiso | El actor posee un derecho |
| Estado previo | El elemento viene de un estado requerido |

Ejemplos: comentario obligatorio en Reject; versión de lanzamiento obligatoria en Release; esfuerzo registrado antes de Close.

## Posacciones y orden

Acciones típicas: definir un campo, agregar un comentario, asignar al líder o a quien reportó, borrar un campo, copiar un valor del padre, notificar. El orden importa:

1. Define el estado (siempre primero).
2. Agrega el comentario.
3. Actualiza los campos.
4. Escribe el historial de cambios (casi siempre al final).
5. Notifica (al final, para que el mensaje muestre los valores finales).

## Asignación de tipos de elemento a flujos de trabajo

Un conjunto de flujos de trabajo por proyecto; cada tipo de elemento apunta a un flujo.

```
Project: <name>
  Bug       -> bug-tracking workflow
  Story     -> development workflow
  Task      -> minimal workflow
  Epic      -> epic workflow
  Sub-task  -> follows its parent
```

## Precauciones

- Una transición «cancelar desde cualquier estado» es cómoda y se salta todas las puertas de control; restringe quién puede usarla.
- Las pantallas o formularios en una transición frenan a la gente; úsalos solo cuando el dato no pueda capturarse antes.
- Prueba con usuarios reales en un elemento de ejemplo; un diagrama que se ve bien aún puede confundir.
- Describe cada estado y transición en una línea para que alguien nuevo pueda leer el flujo de trabajo.
- Audita cada trimestre: elimina los estados usados por menos del 5% de los elementos.
- Revisa el diseño antes de construirlo: `scripts/workflow_validator.py` encuentra callejones sin salida, estados inalcanzables, falta de estado terminal y bucles que no pueden terminar (`references/scripts.md`).

## Cómo saber que funcionó

- El validador no informa ningún error en el archivo de flujo de trabajo, y cada estado tiene un significado de una línea.
- Un elemento de ejemplo completa todas las transiciones, incluyendo un rechazo y una reapertura.
- Cada puerta de control (revisor, lanzamiento, cierre) tiene un validador que bloquea el movimiento cuando falta su insumo.
