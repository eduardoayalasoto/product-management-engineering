# Acta de proyecto en la definición

Propósito: mostrar cómo el acta alimenta los artefactos de definición. El acta en sí, sus doce secciones, el bloque de aprobación y la línea base del alcance viven en `/pm:project-management` (acta y línea base del alcance). No mantengas aquí una segunda lista de secciones.

Úsalo cuando: ya existe un acta o se está redactando y vas a convertir su alcance y sus criterios de éxito en historias y en una definición de terminado.

## Qué toma la definición del acta

| Contenido del acta | Se convierte en la definición | Regla |
|---|---|---|
| Criterios de éxito (métrica, línea base, meta, fecha) | El resultado que cada épica o conjunto de historias debe mover; la parte medible de la definición de terminado | Una historia que no mueve ningún criterio de éxito se cuestiona antes de planearse |
| Elementos dentro del alcance, cada uno con un criterio de aceptación | Épicas e historias; el criterio de aceptación se vuelve los criterios de aceptación de la historia | Un elemento dentro del alcance puede dividirse en varias historias, nunca en ninguna |
| Lista de fuera de alcance | La línea de «no incluido» de cada épica y la razón por la que una solicitud nueva se rechaza o se envía a control de cambios | Una solicitud que coincide con una línea de fuera de alcance va a `/pm:capacity-changes`, no al backlog |

## Proceso

1. Lee el acta aprobada; si no hay ninguna, pídela a `/pm:project-management` antes de definir.
2. Lista cada criterio de éxito y etiqueta las épicas que lo atienden.
3. Copia cada criterio de aceptación del alcance en la historia correspondiente y en la definición de terminado compartida.
4. Registra las líneas de fuera de alcance en el backlog como una lista de rechazos.
5. Cuando cambie la versión del acta, revisa de nuevo las etiquetas y la lista de rechazos.

## Cómo saber que funcionó

- Cada elemento dentro del alcance del acta corresponde al menos a una épica o historia.
- Cada criterio de éxito es atendido por una épica etiquetada, o está marcado como aún no cubierto.
- La definición de terminado hace referencia a la versión del acta a partir de la cual se construyó.
