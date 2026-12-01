---
name: scrum
description: "Úsala cuando un equipo trabaja en sprints y necesita aplicar bien Scrum: la teoría, los valores y las tres responsabilidades (product owner, scrum master, desarrolladores); cada evento (sprint, planificación, daily scrum, revisión, retrospectiva, refinamiento) con su duración máxima, entradas, salidas, facilitación y antipatrones; los artefactos y compromisos (objetivo del producto, objetivo del sprint, definición de terminado); estimación y métricas de flujo; pronósticos de velocidad con bandas de confianza; puntuación de salud del sprint; formatos de retrospectiva; desarrollo del equipo, seguridad y conflicto; impedimentos, coaching y escalamiento; y el oficio del product owner con el backlog, las historias y la preparación. Incluye cuatro scripts de Python sin conexión."
---

# Scrum

Scrum es un marco de trabajo pequeño: un equipo, un objetivo del producto, ciclos cortos de duración fija, tres artefactos ligados cada uno a un compromiso y cinco eventos que hacen inspeccionable el avance para que el equipo se adapte. Esta skill contiene todo, de la teoría a los números, y lo ubica en el ritmo semanal y los registros de este plugin para que nada se ejecute dos veces.

El texto genérico de las ceremonias, los registros y el semáforo se quedan en `/pm:cadence`; esta skill agrega las reglas de Scrum, la profundidad y los scripts, y `references/scrum-vs-this-plugin.md` muestra dónde cae cada pieza.

## Empieza aquí: ¿qué necesitas?

| Situación | Ve a |
|---|---|
| Explicar o implantar Scrum, aclarar quién decide qué | `references/theory-values-roles.md` |
| Planificar, llevar el daily, refinar el backlog | `references/events-planning-daily-refinement.md` |
| Llevar una revisión o una retrospectiva | `references/events-review-retrospective.md`, `references/retro-formats.md` |
| Escribir un objetivo, un backlog, definir terminado | `references/artifacts-and-commitments.md` |
| Dimensionar el trabajo, o medir flujo en lugar de puntos | `references/estimation-and-flow.md` |
| «¿Cuándo estará listo?» | `references/velocity-forecasting.md` |
| ¿El equipo está sano? ¿Dónde intervenir? | `references/sprint-health-and-metrics.md` |
| El equipo se comporta mal o está estancado | `references/team-dynamics.md`, `references/team-safety-and-conflict.md` |
| Bloqueo, postura de coaching, varios equipos | `references/impediments-coaching-scaling.md` |
| Ser dueño de un backlog, escribir historias | `references/product-owner-craft.md`, `references/user-story-patterns.md` |
| Encajar Scrum en la cadencia y los registros | `references/scrum-vs-this-plugin.md` |
| Ejecutar un script | `references/scripts.md` |

## La teoría en cuatro líneas

Empirismo: decidir a partir de lo observado. Tres pilares: transparencia, inspección, adaptación. Cinco valores: compromiso, enfoque, apertura, respeto, coraje. Scrum es un todo: quitar una parte (sin retrospectiva, sin definición de terminado, sin objetivo del sprint) oculta el problema que esa parte estaba para exponer.

## Responsabilidades

| Rol | Responsable de |
|---|---|
| Product owner | El valor del producto: objetivo del producto, orden y claridad del backlog, aceptación. Una sola persona |
| Scrum master | La efectividad del equipo y que Scrum se entienda: coaching, facilitación, remover impedimentos, ayudar a la organización |
| Desarrolladores | Un incremento utilizable en cada sprint: plan del sprint, definición de terminado (definition of done), adaptación diaria. Todos los que construyen, sea cual sea su disciplina |

Juntos forman un equipo multifuncional y autogestionado, típicamente de diez personas o menos.

## Eventos de un vistazo

Duraciones máximas para un sprint de un mes; redúcelas proporcionalmente para sprints más cortos.

| Evento | Duración máxima | Propósito | Salida |
|---|---|---|---|
| Sprint | 1 mes o menos | Contenedor de todo el trabajo y los eventos | Un incremento utilizable |
| Planificación del sprint | 8 horas | Por qué, qué y cómo del sprint | Objetivo del sprint, backlog del sprint, tabla de capacidad |
| Daily scrum | 15 minutos | Avance hacia el objetivo; planear el día siguiente | Plan actualizado, bloqueos registrados |
| Revisión del sprint | 4 horas | Inspeccionar el resultado con los interesados | Backlog y pronóstico actualizados |
| Retrospectiva | 3 horas | Mejorar la calidad y la efectividad | Una a tres acciones con responsable y fecha |
| Refinamiento | Cerca del 10% de la capacidad | Agregar detalle, tamaño y orden | Cerca de dos sprints de elementos listos |

## Artefactos y compromisos

| Artefacto | Compromiso | Regla práctica |
|---|---|---|
| Product backlog | Objetivo del producto | Ordenado por valor, riesgo, dependencia y aprendizaje; poda lo que no sirve al objetivo |
| Backlog del sprint | Objetivo del sprint | Una frase, un resultado demostrable en la revisión, estable durante el sprint |
| Incremento | Definición de terminado | Se aplica a cada elemento; solo se endurece; el trabajo inconcluso no se cuenta ni se muestra |

## Números y reglas que conviene recordar

| Tema | Regla |
|---|---|
| Capacidad | Promedio de lo completado (no de lo comprometido) en los últimos tres sprints, por la disponibilidad |
| Compromiso | Cerca del 80 al 85 por ciento de la capacidad; extra opcional (stretch) del 10 al 15 por ciento; colchón del 5 al 10 por ciento |
| Tamaño del elemento | Máximo 8 puntos o un sprint; por encima, se divide |
| Arrastre | Reestima lo que queda; por encima de cerca del 30 por ciento de la capacidad indica sobrecompromiso |
| Acciones de la retrospectiva | Una a tres; menos si se cumplió menos del 60 por ciento la vez anterior |
| Velocidad | Ayuda de planificación para un solo equipo; nunca una meta, nunca se compara entre equipos |
| Pronóstico | Un rango con niveles de confianza, a partir de al menos seis sprints |
| Bloqueos | Se registran el mismo día; se escalan con un temporizador; se resuelven en menos de tres días |
| Metas de salud | Global por encima de 80, seguridad por encima de 4.0 de 5, cambio de alcance por debajo de 15 por ciento, cumplimiento del compromiso por encima de 85 por ciento |

## Flujos de trabajo

**Abrir un sprint.** Revisa el anterior (`references/events-review-retrospective.md`), calcula la capacidad y el número de planificación, verifica que los primeros elementos estén listos, escribe el objetivo, registra el plan en el registro de sprints (`/pm:work-system-setup`) y lleva la planificación en `/pm:cadence`. Redacta borradores de historias para una épica nueva con `scripts/story_generator.py`.

**Llevar el sprint.** Daily scrum centrado en el objetivo; los bloqueos van al registro de impedimentos con un responsable; los cambios de alcance pasan por el product owner; refina a mitad del sprint.

**Cerrar un sprint.** La revisión muestra solo lo terminado; actualiza el registro de sprints; ejecuta `scripts/sprint_health_scorer.py` y `scripts/velocity_analyzer.py` sobre los registros; abre la retrospectiva con la dimensión de menor puntuación y las acciones de la retrospectiva anterior; ejecuta `scripts/retro_analyzer.py` para ver el seguimiento; escribe de una a tres acciones en el siguiente plan. La ruta completa está en `/pm:start` (flujo de salud del sprint).

**Responder «¿cuándo estará listo?».** Indica el tamaño del backlog, el promedio de tres sprints, las bandas del 70 y del 85 por ciento y la probabilidad de la fecha objetivo; no des un solo número (`references/velocity-forecasting.md`).

## Voz y límites

Facilita y asesora; deciden el equipo, el product owner y el patrocinador. Usa roles, no nombres, en registros e informes. Los informes y pronósticos son borradores hasta que la persona responsable los confirma; la voz ejecutiva semanal está en `/pm:stakeholders`. Cuando un equipo no encaja con sprints (flujo continuo, proyectos únicos de alcance fijo), dilo y remite a `references/estimation-and-flow.md` o a `/pm:project-management` en lugar de forzar Scrum. Los riesgos que sobreviven a un sprint van a `/pm:risks`, las dependencias de otros equipos a `/pm:dependencies` y los cambios en el tamaño del equipo a `/pm:capacity-changes`.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/theory-values-roles.md` | Enseñas Scrum, resuelves dudas de roles o contrastas la práctica con la teoría |
| `references/events-planning-daily-refinement.md` | Planificación, daily scrum y refinamiento: duración, entradas, salidas, agenda, antipatrones |
| `references/events-review-retrospective.md` | Facilitación de la revisión y la retrospectiva, señales de alerta y respuestas |
| `references/retro-formats.md` | Elegir y llevar uno de ocho formatos de retrospectiva |
| `references/artifacts-and-commitments.md` | Objetivo del producto, objetivo del sprint, incremento, definición de terminado, patrones de burndown |
| `references/estimation-and-flow.md` | Story points, planning poker, métricas de flujo, factores de capacidad, pronósticos por conteo |
| `references/velocity-forecasting.md` | Pronósticos Monte Carlo, bandas de confianza, bandas de riesgo, calibración |
| `references/sprint-health-and-metrics.md` | Puntuación de salud de seis dimensiones, metas e informe del sprint |
| `references/team-dynamics.md` | Etapas del equipo, estilo del scrum master e intervenciones por etapa |
| `references/team-safety-and-conflict.md` | Escala de seguridad psicológica, chequeo de salud de nueve dimensiones, conflicto y crisis |
| `references/impediments-coaching-scaling.md` | Manejo de impedimentos, posturas de coaching, antipatrones, notas de escalamiento |
| `references/product-owner-craft.md` | Orden, desglose de épicas, filtro de preparación, plan de sprint limitado por capacidad |
| `references/user-story-patterns.md` | Plantillas de historias, criterios de aceptación, INVEST, antipatrones |
| `references/scrum-vs-this-plugin.md` | Mapeo de eventos y artefactos a `/pm:cadence` y a los registros |
| `references/scripts.md` | Ejecución de los cuatro scripts, formato de entrada, límites |
| `scripts/velocity_analyzer.py` | Tendencia, volatilidad y un pronóstico a partir del historial de sprints |
| `scripts/sprint_health_scorer.py` | Puntuación de salud ponderada y orden de intervención |
| `scripts/retro_analyzer.py` | Seguimiento de acciones, temas, madurez |
| `scripts/story_generator.py` | Borradores de historias a partir de una épica y carga de un sprint hasta la capacidad |

## Cómo saber que funcionó

- Cada evento del sprint ocurrió dentro de su duración máxima y produjo la salida indicada arriba, y el sprint tiene un objetivo de una frase y una definición de terminado escrita.
- La capacidad, el compromiso y cualquier pronóstico que se muestre a otros se derivan de los últimos tres sprints, con la aritmética o las bandas de confianza adjuntas.
- Los bloqueos están en el registro de impedimentos con responsables, y cada retrospectiva termina con una a tres acciones que aparecen en el siguiente plan.
- Los scripts se ejecutaron con datos tomados de los registros, y cualquier hueco en los datos se nombró en lugar de rellenarse.
