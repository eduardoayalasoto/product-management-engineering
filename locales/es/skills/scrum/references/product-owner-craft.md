# El oficio del product owner ágil

Propósito: los métodos de trabajo de un product owner que alimenta a un equipo Scrum: orden del backlog, desglose de épicas, filtros de preparación, insumos de planificación del sprint limitados por capacidad y los números que muestran la calidad del backlog.
Úsalo cuando: eres dueño de un backlog o lo apoyas, preparas una planificación, desglosas una épica o necesitas decir que no a un elemento que no está listo. Redacción de historias y criterios: `references/user-story-patterns.md`. Marcos de estrategia y priorización más allá del nivel de sprint: `/pm:strategy` y `/pm:definition`.

## Qué distingue a la buena práctica

- La capacidad sale de la velocidad y la disponibilidad, no de la esperanza.
- Los criterios de aceptación crecen con el tamaño de la historia.
- La priorización usa pesos explícitos y estables para que los intercambios sean visibles.
- Las épicas se dividen con técnicas con nombre, nunca por intuición.
- Cada historia pasa una revisión de calidad antes de comprometerse.

## Ordenar el backlog

Puntuación ponderada para ordenar a nivel de sprint (ajusta los pesos al contexto y escríbelos):

| Factor | Peso | Preguntas |
|---|---|---|
| Valor de negocio | 40% | ¿Efecto en ingresos o costos? ¿Demanda? ¿Encaje estratégico? |
| Impacto en el usuario | 30% | ¿Cuántos usuarios, con qué frecuencia lo usan? |
| Riesgo y dependencias | 15% | ¿Riesgo técnico? ¿Espera a otros? ¿Valor de aprendizaje? |
| Esfuerzo | 15% | Tamaño, complejidad, incertidumbre (más pequeño puntúa más alto) |

Puntúa cada factor de 1 a 5 y toma la suma ponderada. Para elementos más grandes usa costo de demora sobre duración (weighted shortest job first): el costo de demora es la suma de valor para el usuario, criticidad en el tiempo y reducción de riesgo, cada uno en 1, 2, 3, 5, 8, 13, 20; divide entre la duración del trabajo. Ejemplo: A tiene costo de demora 13 y duración 5, lo que da 2.6; B tiene 8 y 2, lo que da 4.0, así que B va primero. La puntuación por alcance, impacto, confianza y esfuerzo es la alternativa a nivel de hoja de ruta (`/pm:strategy`).

Atajo de prioridad: crítica (bloquea a los usuarios, seguridad, pérdida de datos) va de inmediato; alta en este sprint; media en dos o tres sprints; baja se queda en el backlog.

## Desglose de épicas

1. Define el alcance de la épica y los criterios de éxito.
2. Lista las personas afectadas y las capacidades que cada una necesita.
3. Agrupa las capacidades en historias; verifica que cada una tenga 8 puntos o menos.
4. Encuentra las dependencias entre historias; secuencia para obtener valor incremental e independiente.
5. Verifica que las historias juntas cubran la épica y que cada una entregue valor por sí sola.

Técnicas de división:

| Técnica | Úsala cuando | Ejemplo |
|---|---|---|
| Por paso del flujo | Proceso lineal | El pago se divide en agregar al carrito, ingresar el pago, confirmar el pedido |
| Por persona | Varios tipos de usuario | El tablero se divide en vista de administrador y vista de miembro |
| Por tipo de dato | Varias entradas | La importación se divide en tipo de archivo uno y tipo de archivo dos |
| Por operación | Crear, leer, actualizar, eliminar | Gestionar usuarios se divide en crear, editar, eliminar |
| Por plataforma | Varios destinos | El soporte móvil se divide en una historia por plataforma |
| Primero el camino feliz | Reducir riesgo | La funcionalidad se divide en flujo básico, manejo de errores, casos límite |

Resultado de ejemplo: una épica de cerca de 34 puntos se convierte en ocho historias de 3 a 5 puntos más un habilitador, cada una con una persona. Genera un borrador con `scripts/story_generator.py` y luego reescribe a mano (`references/scripts.md`).

## Filtro de preparación (definición de listo)

Una historia entra al alcance comprometido solo si todas las casillas son verdaderas; si no, va a refinamiento, no al sprint:

- [ ] Actor, acción y resultado claros, y pasa la revisión INVEST
- [ ] Criterios de aceptación escritos y comprobables
- [ ] Estimada por el equipo, no solo por quien planifica
- [ ] Dependencias identificadas y resueltas o programadas (`/pm:dependencies`)
- [ ] Lo bastante pequeña para terminarse dentro del sprint
- [ ] Insumos de diseño o de datos disponibles donde el trabajo los necesite

Las excepciones se listan con una razón al final de la planificación; ninguna es la meta.

## Plan de sprint limitado por capacidad

Fase 1, aritmética de capacidad (muéstrala): la capacidad bruta es personas por días laborales por un factor de enfoque (por defecto 0.7; pregunta si se desconoce). Resta feriados y ausencias, guardia o rotación de soporte, eventos (cerca del 10 por ciento) e interrupciones conocidas, línea por línea. Contrasta con el promedio de los puntos completados en los últimos tres sprints; si la capacidad calculada lo excede en más del 15 por ciento, planifica con la velocidad histórica y dilo. Produce una fila: bruta, deducciones, neta, velocidad histórica, número de planificación.

Fase 2, primero el arrastre: lista cada elemento no terminado al cierre del sprint; reestima el esfuerzo restante (nunca arrastres la estimación anterior); el arrastre consume capacidad antes que el alcance nuevo; por encima de cerca del 30 por ciento de la capacidad significa sobrecompromiso sistemático, así que compromete menos, no con más fuerza.

Fase 3, filtro de preparación por historia (arriba).

Fase 4, salida: objetivo del sprint (una frase), tabla de capacidad, arrastre listado primero, alcance comprometido dentro del número de planificación, alcance extra (stretch) claramente separado, riesgos y dependencias con responsables con nombre, excepciones de preparación con sus razones.

Antes de la planificación, uno o dos días antes: los primeros elementos refinados y estimados (cerca de una vez y media la capacidad listo), dependencias identificadas, disponibilidad confirmada, objetivo en borrador.

Campos del documento de planificación: número y fechas del sprint, objetivo, roles de scrum master y product owner, capacidad por persona (disponible sobre el total de días, notas), velocidad histórica y planeada, elementos seleccionados (título, puntos, responsable, prioridad must, should o nice), dependencias (elemento que bloquea, responsable, estatus, fecha límite), riesgos (impacto, probabilidad, mitigación), definición de terminado, calendario de eventos. El registro: `/pm:work-system-setup`.

## Sesiones de trabajo

| Sesión | Pasos | Salida |
|---|---|---|
| Desglose de épica (2 a 4 h por épica) | Definir la épica, listar personas, dividir, validar, ordenar | De 8 a 15 historias con criterios y un mapa de dependencias |
| Refinamiento (1 a 2 h semanales) | Clasificar, dimensionar, ordenar, refinar lo más alto, archivar elementos obsoletos | Cerca de 20 elementos totalmente definidos y ordenados |
| Taller de historias (1 a 2 h) | Personas, escribir juntos, agregar criterios, revisión INVEST, estimar en equipo | Un conjunto de historias listas con estimaciones |

## Medidas de éxito

| Área | Medida | Meta |
|---|---|---|
| Calidad del backlog | Candidatos al sprint que cumplen la preparación | Más del 80% |
| | Historias de más de 13 puntos | Menos del 5% |
| | Historias con criterios comprobables | 100% |
| Ejecución | Objetivos del sprint cumplidos | Más del 85% |
| | Variación de velocidad de un sprint a otro | Menos del 20% |
| | Cambio de alcance después de la planificación | Menos del 10% |
| | Elementos comprometidos completados | Más del 90% |
| Valor | Cada sprint entrega algo que un usuario puede ver | Sí |
| | Tiempo de ciclo por historia | Menos de 5 días |
| | Retroalimentación de los interesados en la revisión | Más de 4 de 5 |

## Antipatrones

Historias de solución («construir la pantalla»); historias compuestas (crear, editar y eliminar juntas); el dueño imponiendo estimaciones; un backlog de 300 elementos que nadie lee; prioridades cambiadas por quien más grita; aceptar elementos sin verificar los criterios; saltarse la conversación de la revisión.

## Cómo saber que funcionó

- Cada historia comprometida pasó el filtro de preparación, y las excepciones tienen razones por escrito.
- El número de planificación se deriva en papel de la capacidad y la velocidad histórica, con el arrastre tomado primero.
- Los pesos de orden están escritos y un interesado puede ver por qué el elemento A está por encima de B.
- La zona de listos contiene cerca de dos sprints de elementos, cada uno de 8 puntos como máximo.
