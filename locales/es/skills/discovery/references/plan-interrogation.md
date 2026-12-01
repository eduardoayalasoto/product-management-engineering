# Interrogatorio de un plan: una pregunta obligada a la vez

Propósito: cuestionar un plan de producto difuso hasta que queden fijadas las decisiones que definen su resultado, antes de que empiece cualquier análisis, documento o construcción.
Úsalo cuando: alguien entrega un plan, roadmap, idea de funcionalidad o estrategia y intuyes que no se ha contrastado con la disciplina básica. Complementa `references/red-team.md`, que ataca afirmaciones ya escritas; este saca del dueño las decisiones que faltan.

## Reglas de la sesión

1. **Una pregunta por turno.** Nunca una lista.
2. **Ofrece una respuesta recomendada** con su razón, para que el dueño pueda confirmar o corregir rápido.
3. **Mira antes de preguntar.** Si el espacio de trabajo ya responde una pregunta (un archivo de árbol, un registro de discovery, un backlog puntuado), léelo y no preguntes.
4. **Recorre el árbol en profundidad.** Termina una rama antes de abrir la siguiente; anota qué respuestas desbloquean qué preguntas.
5. **Lleva un libro de registro** de las preguntas respondidas, corregidas y abiertas, con fechas.
6. **No ejecutes nada todavía.** Ningún análisis, documento ni ciclo hasta que las ramas que definen el resultado estén resueltas o el dueño diga de forma explícita que se continúe con las brechas señaladas.

## El árbol de decisiones

| Rama | Pregunta obligada | Respuesta recomendada | Si el dueño no puede responder |
|---|---|---|---|
| 1. Resultado | ¿A qué único resultado medible sirve esto, con un número y una fecha? | Escríbelo como la raíz del árbol de oportunidades antes que cualquier otra cosa | Detente: el plan no tiene meta; ve a `/pm:strategy` o `references/problem-statement-and-framing.md` |
| 2. Evidencia | ¿Qué supuesto probado dice que esto va a funcionar y cuántos participantes independientes lo respaldan? | Enlaza la prueba que sobrevivió; un participante es una anécdota | Corre primero la prueba más barata (`references/ideas-and-experiments.md`) |
| 3. Estructura | ¿El árbol pasa su revisión de estructura: oportunidades como necesidades, dos o más soluciones en la oportunidad elegida, cada solución con una prueba? | Corre `scripts/ost_lint.py` y corrige las violaciones antes de que cualquier roadmap cite el árbol | Reconstruye el árbol (`references/opportunity-solution-tree.md`) |
| 4. Priorización | ¿Retrasar cualquier elemento un trimestre erosionaría su valor? | Si es así, agrega una vista de costo de retraso junto al puntaje (abajo) y señala los cambios de orden cuando una estimación cambia un paso | Usa la priorización de `/pm:definition` y di qué marco y por qué |
| 5. Medición | ¿La métrica principal es una medida adelantada del valor entregado, con métricas de entrada debajo, o es ingreso o un conteo de vanidad? | Una métrica de valor adelantada con un árbol de entradas; cada veredicto de etapa necesita un umbral | Método de north star de `/pm:go-to-market` y `/pm:analytics` |
| 6. Funcionalidades probabilísticas | Si alguna funcionalidad da resultados inciertos, ¿dónde está la evaluación: un conjunto dorado de casos, una rúbrica de puntaje y límites de protección? | Escribe la evaluación en los requisitos antes de construir; un lanzamiento juzgado a ojo sale sin pruebas | `/pm:ai-in-product` |

### Costo de retraso en un párrafo

Puntúa cada candidato en tres aspectos, cada uno de 1 a 10 en relación con los demás: valor para el usuario o el negocio, criticidad en el tiempo (el valor decae o hay una fecha fija) y reducción de riesgo o habilitación de oportunidad. Súmalos para obtener el costo de retraso, divídelo entre el tamaño del trabajo y ordena por el resultado (primero el trabajo ponderado más corto). Favorece los elementos pequeños y urgentes y solo es tan bueno como las estimaciones relativas, así que muestra el orden con su sensibilidad: si mover una estimación un paso cambia el orden, dilo.

## Formato por turno

```
Question i of n: <precise question>
Recommended: <answer and the reason>
Confirm, or override?
```

## Condiciones de cierre

| Condición | Siguiente paso |
|---|---|
| Todas las ramas resueltas | Pasa las decisiones fijadas, incluidas en el texto, a la siguiente skill (`/pm:definition`, `/pm:analytics` o el ciclo semanal de `references/discovery-sprint-and-cadence.md`) |
| El dueño dice «deja de preguntar, solo córrelo» | Continúa, y enumera cada rama sin resolver al inicio del resultado |
| Sesión abandonada | Guarda el libro de registro parcial con su fecha para poder retomarlo |

## Resultado tras la sesión

Un libro de registro de decisiones de media página: resultado (número y fecha), evidencia (pruebas y conteos de participantes), estado del árbol, método de priorización y resultado, métrica principal y entradas, plan de evaluación si aplica, y los pendientes con responsables. Registra las decisiones duraderas en `/pm:records`.

## Cómo saber que funcionó

- Cada rama termina con una respuesta registrada, una corrección con su razón o un pendiente con un responsable.
- No empezó ningún análisis ni construcción mientras las ramas de resultado y evidencia estaban abiertas, salvo que el dueño lo dispensara por escrito.
- El libro de registro nombra el resultado como un número con una fecha.
