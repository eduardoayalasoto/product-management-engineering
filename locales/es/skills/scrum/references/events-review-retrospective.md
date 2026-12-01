# Eventos 2: revisión del sprint y retrospectiva

Propósito: cerrar cada sprint inspeccionando el producto (revisión) y luego la forma de trabajar (retrospectiva), con duración máxima, entradas, salidas, facilitación y las fallas comunes.
Úsalo cuando: preparas o corriges una revisión del sprint o una retrospectiva. Planificación, daily y refinamiento: `references/events-planning-daily-refinement.md`. Formatos de retrospectiva: `references/retro-formats.md`. Plantillas de revisión y retrospectiva en la cadencia de este plugin: `/pm:cadence`.

## Revisión del sprint

Propósito: inspeccionar el resultado del sprint con los interesados y adaptar el product backlog. Una sesión de trabajo, no una presentación.

Duración máxima: cuatro horas para un sprint de un mes; cerca de una hora para dos semanas.

Asistentes: todo el equipo más los interesados que invite el product owner (usuarios, patrocinador, personas que dependen del resultado).

Entradas: el objetivo del sprint, el incremento (solo los elementos que cumplen la definición de terminado), el backlog del sprint con lo que se terminó y lo que no, el product backlog y el objetivo del producto y, cuando aplique, pronósticos a partir de los datos de velocidad (`references/velocity-forecasting.md`).

Guía de facilitación (una hora):

| Tiempo | Paso | Lidera |
|---|---|---|
| 0:00 a 0:05 | Objetivo del sprint y si se cumplió | Product owner |
| 0:05 a 0:40 | Demostrar el trabajo completado en un entorno similar a producción, desde el punto de vista del usuario | Desarrolladores |
| 0:40 a 0:50 | Retroalimentación de los interesados, preguntas, necesidades nuevas | Interesados |
| 0:50 a 1:00 | Actualización del backlog y del pronóstico: qué sube, qué se agrega, probable siguiente objetivo | Product owner |

Lista de verificación de la demo: solo se muestran elementos terminados; usa un entorno y datos realistas; muestra la tarea del usuario, no el código; registra cada retroalimentación como candidato a elemento del backlog con su fuente; agradece al equipo por lo que se entregó.

Salidas: un product backlog revisado, una visión de los probables siguientes pasos, retroalimentación registrada, una decisión sobre el lanzamiento si corresponde (`/pm:quality-launch`) y cualquier cambio de cronograma, presupuesto o capacidad que se derive (`/pm:capacity-changes`).

La revisión de una entrega que toca a un cliente o patrocinador también alimenta el informe semanal; usa `/pm:stakeholders` para la voz.

Antipatrones: demostrar trabajo que no está terminado; diapositivas en lugar del producto; interesados ausentes, de modo que la retroalimentación llega tarde; la revisión usada como puerta de aprobación; ningún cambio al backlog después; el equipo defendiendo decisiones en lugar de escuchar.

## Retrospectiva del sprint

Propósito: planear formas de aumentar la calidad y la efectividad. Sigue a la revisión y precede a la siguiente planificación.

Duración máxima: tres horas para un sprint de un mes; cerca de 90 minutos para dos semanas.

Asistentes: solo el equipo Scrum. Lo que se diga se queda en la sala, salvo que el equipo acuerde compartirlo.

Entradas: métricas del sprint (`references/sprint-health-and-metrics.md`), la línea de tiempo de eventos del sprint, el registro de impedimentos, las acciones de la retrospectiva anterior y su estado, y cualquier retroalimentación anónima reunida antes de la sesión.

Estructura (cualquier formato cabe en ella):

| Fase | Tiempo (90 min) | Meta |
|---|---|---|
| Preparar el ambiente | 5 | Seguridad: recuerda el acuerdo de trabajo, lee la directriz principal (todos hicieron el mejor trabajo posible dado lo que sabían, sus habilidades, los recursos y la situación) |
| Reunir datos | 20 | Primero escritura en silencio para que la primera voz no fije la agenda; agrupa los elementos similares |
| Generar comprensión | 25 | Separa síntomas de causas; mira patrones y correlaciones con los eventos del sprint |
| Decidir qué hacer | 20 | Vota y luego elige como máximo dos o tres mejoras |
| Cerrar | 10 | Cada acción con responsable, fecha y una señal de que funcionó; agradece al equipo; califica la retrospectiva |

Antes de la sesión: revisa las acciones de la retrospectiva anterior, reúne las métricas, elige el formato según el ánimo del equipo, prepara un espacio donde todos puedan escribir. Durante: limita cada discusión a su tiempo, mantén la energía, concéntrate en lo que el equipo controla, mantén las acciones específicas («las acciones vagas no se cumplen»). Después: escribe el resultado el mismo día, pon cada acción en el backlog o en el plan para que compita por capacidad, y abre la siguiente retrospectiva revisándolas.

Límite: de una a tres acciones nuevas. Si se cumplió menos del 60 por ciento de las acciones pasadas, toma menos, no más. Ejecuta `scripts/retro_analyzer.py` para ver las tasas de cumplimiento y los temas persistentes (`references/scripts.md`).

Señales de alerta y respuestas:

| Señal | Causa probable | Respuesta |
|---|---|---|
| El mismo problema en cada retrospectiva | Las acciones tratan síntomas; la causa está fuera del equipo | Escálalo como impedimento, o cambia el formato y pregunta «¿por qué?» cinco veces |
| No sale ninguna acción | Equipo desconectado o sin seguridad | Pregunta qué no se está diciendo; usa aportes anónimos |
| Culpas en la sala | Poca seguridad | Reinicia el acuerdo de trabajo; habla con las personas de una en una; concéntrate en los sistemas |
| Las acciones nunca se cumplen | No están en el plan, sin responsable | Pon las acciones en el backlog del sprint; limítalas a dos |
| El facilitador habla la mayor parte del tiempo | Confusión de roles | Rota al facilitador; haz preguntas en lugar de responder |
| La asistencia baja | La retrospectiva se ve como inútil | Muestra qué cambió gracias a la anterior |

Rota los formatos cada dos o tres sprints, deja que el equipo elija a veces y cambia cuando las respuestas empiecen a repetirse. Para una retrospectiva después de un incidente o cuando las emociones están altas, usa un formato con un registro emocional. Para un hito o un lanzamiento, usa línea de tiempo o velero.

## Entre sprints

Tras la retrospectiva el sprint termina; el siguiente empieza de inmediato. Registra en el registro de sprints: comprometido, completado, arrastrado, salud y notas (`/pm:work-system-setup`). El arrastre se reestima por lo que falta, se lista primero en la siguiente planificación, y más del 30 por ciento de la capacidad indica un sobrecompromiso sistemático.

## Cómo saber que funcionó

- La revisión demostró solo elementos que cumplen la definición de terminado, y el product backlog cambió después con la retroalimentación rastreada hasta su fuente.
- La retrospectiva produjo de una a tres acciones, cada una con responsable, fecha y señal de éxito, y están en el plan del siguiente sprint.
- Las acciones de la retrospectiva anterior se revisaron al inicio de esta, con un hecho o no hecho honesto.
- Ambos eventos se mantuvieron dentro de su duración máxima.
