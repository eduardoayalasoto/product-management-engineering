# Teoría, valores y roles de Scrum

Propósito: los cimientos en los que descansa cada evento y artefacto, y quién es responsable de qué.
Úsalo cuando: arrancas un equipo con Scrum, zanjas una discusión de «¿quién decide esto?» o revisas si la práctica sigue coincidiendo con el marco.

## Qué es Scrum

Un marco ligero en el que un equipo pequeño entrega valor en ciclos cortos y se adapta mediante inspección repetida. Deja deliberadamente abierta la técnica: define los roles, los eventos, los artefactos y las reglas que los unen, y nada sobre cómo construir.

## Teoría: empirismo y pensamiento lean

El conocimiento viene de la experiencia, y las decisiones se apoyan en lo observado. Tres pilares:

| Pilar | Significado | Qué lo rompe |
|---|---|---|
| Transparencia | El trabajo y el proceso son visibles para quienes lo hacen y para quienes lo reciben, y se describen con términos compartidos | Trabajo oculto, herramientas de seguimiento privadas, «terminado» con significados distintos para personas distintas |
| Inspección | El avance hacia el objetivo y los artefactos se examinan con la frecuencia suficiente para detectar variaciones indeseadas | Eventos omitidos, métricas que nadie lee, inspeccionar solo al final |
| Adaptación | Cuando la inspección muestra una desviación, el proceso o el trabajo se ajustan de inmediato | Acciones de la retrospectiva que nunca se cumplen, planes tratados como contratos |

El pensamiento lean agrega: reducir el desperdicio, enfocarse en lo esencial, trabajar en pocas cosas a la vez, terminar antes de empezar.

## Valores

Compromiso (con el objetivo y entre nosotros), enfoque (en el trabajo del sprint), apertura (sobre el trabajo y los retos), respeto (por la capacidad y la independencia), coraje (para hacer lo correcto y enfrentar problemas difíciles). Cuando están presentes, los pilares se sostienen; cuando faltan, los eventos se vuelven teatro.

## El equipo Scrum

Un equipo, no tres subgrupos: un grupo pequeño (típicamente de diez o menos) que es multifuncional (tiene todas las habilidades para entregar valor en cada sprint), autogestionado (decide quién hace qué, cuándo y cómo) y responsable de un incremento valioso y útil en cada sprint. Un equipo que crece más allá de lo que puede coordinar se divide en varios equipos que comparten un objetivo del producto, un backlog y un product owner.

## Responsabilidades

| Rol | Responsable de | No hace |
|---|---|---|
| Product owner | Maximizar el valor del producto: el objetivo del producto, ordenar el backlog, hacer claros los elementos, ser la voz única sobre la prioridad | Dictar cómo se hace el trabajo; delegar la responsabilidad (las tareas se pueden delegar, la responsabilidad no) |
| Scrum master | La efectividad del equipo y que Scrum se entienda y se practique: coaching, facilitación, remover impedimentos, ayudar a la organización a adoptar Scrum | Actuar como gerente de proyecto, asignar trabajo ni aprobar alcance |
| Desarrolladores | Crear un incremento utilizable en cada sprint: el plan del sprint, la definición de terminado, adaptarse a diario, responsabilizarse mutuamente | Esperar instrucciones ni entregar la calidad a otro grupo |

«Desarrolladores» significa todos los que construyen el incremento, sea cual sea la disciplina (análisis, diseño, datos, pruebas, redacción). El product owner es una persona, no un comité; la organización respeta sus decisiones, que son visibles en el orden del backlog y en la revisión.

### El product owner en la práctica

- Es dueño del objetivo del producto y mantiene el backlog lo bastante corto para que tenga sentido, ordenado por valor, riesgo, dependencia y aprendizaje.
- Está disponible durante el sprint para aclarar elementos, y no cambia el objetivo del sprint; el alcance puede renegociarse con los desarrolladores mientras el objetivo no esté en riesgo.
- Acepta o rechaza el trabajo según la definición de terminado y los criterios de aceptación; detalles del oficio en `references/product-owner-craft.md`.
- Lleva a los interesados a la revisión y devuelve su retroalimentación al backlog.

### El scrum master en la práctica

Servicios al equipo: hacer coaching de autogestión y multifuncionalidad, ayudarlo a enfocarse en incrementos de alto valor, remover impedimentos (o ayudar al equipo a hacerlo), asegurar que los eventos ocurran y se mantengan dentro de su duración máxima. Servicios al product owner: técnicas de backlog, objetivos del producto claros, colaboración con los interesados. Servicios a la organización: liderar la adopción, planificar los despliegues, ayudar a los interesados a entender el trabajo empírico de producto, remover las barreras entre los interesados y los equipos. Manejo de impedimentos y posturas de coaching: `references/impediments-coaching-scaling.md`.

### Los desarrolladores en la práctica

Planifican el sprint, se comprometen con el objetivo del sprint, son dueños de la definición de terminado y replanifican a diario hacia el objetivo. Nadie fuera del equipo les dice cómo convertir los elementos en incrementos; sin títulos dentro del equipo, sin subequipos por disciplina.

## Scrum es un todo

Quitar una parte oculta problemas: sin retrospectiva no hay adaptación; sin definición de terminado no hay transparencia sobre la calidad; sin objetivo del sprint no hay enfoque. Agregar prácticas encima está bien; quitar el núcleo ya no es Scrum. Los equipos que adoptan solo el vocabulario (stand-ups, puntos, un tablero) y mantienen el mando y control muestran los síntomas habituales: arrastre en cada sprint, un daily que es un informe de estatus, una retrospectiva sin acciones, un product owner que en realidad es un escribano de requisitos.

## Cómo se encuentran los roles con los eventos

| Evento | Product owner | Scrum master | Desarrolladores |
|---|---|---|---|
| Planificación del sprint | Propone el objetivo, explica los elementos | Asegura que el evento ocurra y se limite en tiempo | Pronostican qué cabe, elaboran el plan |
| Daily scrum | Invitado opcional, disponible | Asegura que ocurra si se le pide, no es el dueño | Son dueños, inspeccionan el avance hacia el objetivo |
| Revisión del sprint | Anfitrión, invita a los interesados, discute el backlog | Facilita si hace falta | Demuestran el incremento, responden preguntas |
| Retrospectiva | Participa como integrante del equipo | Participa, asegura que sea positiva y productiva | Participan, se comprometen con las mejoras |
| Refinamiento | Aporta los elementos y el orden | Facilita si hace falta | Aclaran, dividen y dimensionan |

Detalles de cada evento: `references/events-planning-daily-refinement.md` y `references/events-review-retrospective.md`.

## Verificar que la práctica coincide con la teoría

Pregunta: ¿hay algo oculto para las personas que necesitan verlo (transparencia)? ¿Cuándo fue la última vez que miramos el estado real y cambiamos algo a partir de eso (inspección, adaptación)? ¿Puede el product owner decir el objetivo del producto en una frase? ¿Puede cualquier desarrollador explicar la definición de terminado? Si alguna respuesta es no, empieza por ahí, no con otra reunión.

## Cómo saber que funcionó

- Todos los integrantes pueden enunciar el objetivo del producto, el objetivo del sprint en curso y qué significa «terminado», y las respuestas coinciden.
- El product owner es un rol con nombre, y los cambios en el orden del backlog se rastrean hasta él.
- Ninguna decisión sobre cómo construir viene de fuera de los desarrolladores, y no existe un subequipo por disciplina dentro del equipo.
- Cada evento del último sprint ocurrió dentro de su duración máxima y produjo su salida.
