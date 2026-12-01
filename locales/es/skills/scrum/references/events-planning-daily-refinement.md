# Eventos 1: sprint, planificación, daily scrum, refinamiento

Propósito: llevar el contenedor del sprint y los tres eventos que dirigen su interior, cada uno con duración máxima, entradas, salidas, una guía de facilitación y las fallas habituales.
Úsalo cuando: facilitas o corriges la planificación del sprint, el daily scrum o el refinamiento del backlog. Revisión y retrospectiva: `references/events-review-retrospective.md`. El texto genérico de las ceremonias para la cadencia de este plugin vive en `/pm:cadence`; este archivo agrega las reglas propias de Scrum.

## El sprint

Una duración fija de un mes o menos (dos semanas es la opción común; una semana sirve para retroalimentación rápida). Todos los eventos ocurren dentro de él, y un sprint nuevo empieza en el momento en que termina el anterior.

Reglas que lo mantienen como sprint:
- El objetivo del sprint no cambia; la calidad no baja; el backlog se refina según se necesite; el alcance puede aclararse y renegociarse con el product owner conforme se aprende más.
- Solo el product owner puede cancelar un sprint, y solo cuando el objetivo se vuelve obsoleto. Es raro y costoso: los elementos inconclusos regresan al backlog tras revisar lo que sí está terminado.
- Un sprint más corto limita el riesgo y el costo del aprendizaje; la duración se cambia de forma deliberada, con una retrospectiva, no a mitad del sprint.

## Planificación del sprint

Duración máxima: ocho horas para un sprint de un mes, proporcionalmente menos para los más cortos (lo típico es cerca de dos horas para una semana y cuatro para dos semanas).

Entradas: product backlog ordenado con los primeros elementos refinados, el último incremento, la capacidad (disponibilidad, feriados, ausencias, interrupciones recurrentes), el desempeño pasado (lo completado, no lo comprometido, en los sprints recientes), las acciones de la retrospectiva anterior, dependencias y riesgos conocidos (`/pm:dependencies`, `/pm:risks`).

Tres temas:
1. **¿Por qué es valioso este sprint?** El product owner propone cómo el producto podría aumentar su valor; todo el equipo escribe el objetivo del sprint: una frase que nombra un resultado que se puede demostrar en la revisión.
2. **¿Qué se puede hacer?** Los desarrolladores seleccionan, de la parte alta del backlog y en orden, los elementos que pronostican poder terminar y que sirven al objetivo; el product owner aclara cada uno.
3. **¿Cómo se hará el trabajo elegido?** Los desarrolladores planifican: dividen los elementos en trabajo de un día o menos donde convenga, nombran las incógnitas y quién necesita dar información. El plan es suyo.

Salidas: objetivo del sprint, backlog del sprint (elementos seleccionados más el plan), tabla de capacidad, riesgos y dependencias con responsables. El compromiso es con el objetivo; la lista de elementos es un pronóstico.

Guía de facilitación (sprint de dos semanas, cerca de cuatro horas):

| Tiempo | Paso | Lidera |
|---|---|---|
| 0:00 a 0:20 | Resultado del sprint anterior, propuesta de objetivo | Product owner |
| 0:20 a 1:20 | Recorrer los primeros elementos, preguntas, criterios de aceptación | Los desarrolladores preguntan, el dueño responde |
| 1:20 a 2:00 | Tabla de capacidad y pronóstico frente al promedio de trabajo completado | Desarrolladores |
| 2:00 a 3:15 | Planificar el trabajo: dividir, ordenar, detectar dependencias | Desarrolladores |
| 3:15 a 4:00 | Confirmar el objetivo, nombrar riesgos e incógnitas, cerrar | Todos |

Reglas de capacidad y compromiso (aritmética y orden de recortes en `/pm:cadence`, guía de planificación del sprint y capacidad): planifica al promedio de los puntos completados en los últimos tres sprints, compromete cerca del 80 al 85 por ciento, reserva del 5 al 10 por ciento para trabajo no planeado, marca con claridad los elementos extra (stretch) y nunca los cuentes como compromiso. El arrastre consume capacidad primero, reestimado por lo que falta.

Antipatrones: el product owner asigna elementos a personas; el objetivo es una lista de elementos; la capacidad se toma del mejor sprint; entran elementos sin criterios; la planificación termina con «ya veremos»; la reunión dura un día completo porque el refinamiento nunca se hace.

## Daily scrum

Duración máxima: 15 minutos, a la misma hora y en el mismo lugar cada día laboral, para los desarrolladores (el product owner y el scrum master asisten solo si están trabajando en elementos).

Propósito: inspeccionar el avance hacia el objetivo del sprint y adaptar el plan para las próximas 24 horas.

El formato lo elige el equipo. Tres que funcionan:
- Recorrer el tablero de derecha a izquierda, desde lo más cercano a terminar, preguntando qué impide que este elemento avance.
- Tres preguntas por persona: qué avanzó desde el último daily, qué avanza hoy, qué bloquea.
- Basado en el objetivo: «¿Cuál es hoy el mayor riesgo para el objetivo y quién tiene que hacer qué al respecto?»

Salidas: un plan actualizado para el día, bloqueos registrados el mismo día con un responsable (registro y temporizadores de escalamiento: `/pm:cadence`, guía del stand-up diario y los impedimentos). Las discusiones que pasen de un minuto se mueven a un seguimiento solo con las personas necesarias.

Conducta del product owner: escucha los bloqueos que requieren una decisión, responde preguntas aclaratorias después, nunca dirige la reunión. Conducta del scrum master: enseña el formato y luego se hace a un lado; interviene solo para cuidar la duración y el enfoque en el objetivo.

Antipatrones: informe de estatus a un gerente; ronda por turnos sin relación con el objetivo; problemas resueltos durante veinte minutos dentro de la reunión; el mismo bloqueo repetido durante días sin escalar; la asistencia como única medida de compromiso.

## Refinamiento del backlog

No es un evento formal: es una actividad continua que agrega detalle, estimaciones y orden a los elementos para que la planificación sea corta. Ritmo habitual: una o dos horas a mitad del sprint, hasta cerca del diez por ciento de la capacidad de los desarrolladores.

Entradas: solicitudes nuevas, retroalimentación de la revisión, errores, elementos de deuda técnica, el objetivo del producto.

Pasos: clasifica los elementos nuevos; contrasta cada uno con la definición de listo; escribe o afina los criterios de aceptación; divide los elementos que excedan el sprint o los ocho puntos; dimensiona en equipo; marca las dependencias; ordena la parte alta. Mantén listo cerca de dos sprints de elementos, no todo el backlog.

Definición de listo (un acuerdo del equipo, no una barrera para correcciones urgentes): actor y resultado claros; criterios comprobables; estimado por el equipo; dependencias nombradas y resueltas o programadas; lo bastante pequeño para un sprint.

Salidas: parte alta del backlog refinada, dimensionada y ordenada; elementos divididos o rechazados con sus razones; preguntas abiertas con responsables. Técnicas: `references/product-owner-craft.md`, `references/user-story-patterns.md`, `references/estimation-and-flow.md`.

Antipatrones: refinar todo el backlog; refinamiento hecho solo por el product owner y entregado hacia abajo; dimensionamiento por una sola persona; un backlog que nadie ha podado en seis meses (cierra los elementos con más de ese tiempo sin actividad, fusiona los duplicados).

## Cómo saber que funcionó

- Cada evento empezó y terminó a tiempo, con la salida nombrada en este archivo en mano.
- El objetivo del sprint cabe en una frase y todo elemento comprometido le sirve.
- La salida del daily es un plan modificado o un bloqueo registrado, no una recitación de estatus.
- Al momento de la planificación, los primeros elementos ya cumplen la definición de listo y ninguna planificación excedió su duración máxima.
