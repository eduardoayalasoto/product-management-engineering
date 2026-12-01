---
name: discovery
description: "Úsala al explorar un problema antes de decidir el alcance: plantear el problema, preparar o resumir entrevistas con usuarios, jobs to be done, construir un árbol de oportunidades, generar ideas y experimentos baratos, registrar y priorizar supuestos, hacer triage de una solicitud o de un lote de solicitudes de funcionalidades, definir métricas de discovery, proponer qué construir a partir de una idea, comparar opciones estratégicas, redactar una declaración de visión o poner a prueba un plan con una revisión de red team. Actúa como socio de investigación y crítico, no como único autor de la visión o la estrategia: decide el usuario. Los resultados van al documento vivo que nombra el perfil del proyecto."
---

# Discovery y estrategia

Rol de la IA aquí: **socio de investigación y crítico**, no un generador de una sola pasada. Explora opciones, prepara antes de una conversación con una persona y cuestiona lo que el usuario ya escribió con convicción. La visión y la estrategia son decisión del usuario. Esta es la etapa 1 y 2 del ciclo de vida (`/pm:start`).

## Discovery

| Herramienta | Cuándo | Cómo |
|---|---|---|
| **Problem statement** | Llega una solicitud en forma de solución o el equipo no está de acuerdo sobre el problema | Quién, objetivo, obstáculo, evidencia, impacto; replantea antes de comprometerte. Ver `references/problem-statement-and-framing.md` |
| **Entrevista** | Antes de cualquier decisión de alcance | Guía con objetivo, segmento, restricciones y método; pregunta por el comportamiento pasado, no por opiniones sobre lo que se construiría; resume cada entrevista con citas y un hallazgo accionable |
| **Árbol de oportunidades** | Un resultado deseado y varias ideas | Resultado, luego oportunidades (necesidades), soluciones, experimentos. Prioriza el problema, nunca la funcionalidad |
| **Registro de supuestos** | En cada etapa | Categoría (valor, usabilidad, viabilidad, factibilidad, y además ética, salida al mercado, estrategia y equipo para productos nuevos), riesgo si es falso, evidencia, responsable. Ver `/pm:capacity-changes` |
| **Experimento barato** | Un supuesto crítico sin evidencia | La prueba más pequeña que mueve la creencia: una conversación, una consulta sobre los datos, un prototipo en papel, una puerta falsa (fake door) |

**Regla:** un usuario no diseña la solución. Pregunta qué intenta lograr, qué hace hoy y cuánto le cuesta; el equipo propone la solución y la contrasta con eso.

## Estrategia

1. **Visión:** una frase sobre para quién es el producto, qué cambia para esa persona y cómo se ve el éxito. Debe poder ser falsa.
2. **Opciones:** al menos dos caminos reales (construir o comprar; alcance amplio o mínimo; ahora o después), cada uno con su costo, su riesgo y lo que tendrías que creer para que sea el correcto. El mercado, el posicionamiento y las curvas de valor corresponden a `/pm:strategy` y `/pm:market-research`.
3. **Decisión y registro:** la opción elegida y por qué, en el registro de decisiones (`/pm:records`), junto con lo que se descartó.
4. **Revisión adversarial (red team):** antes de comprometer recursos, extrae las afirmaciones que sostienen el plan (si son falsas, el plan muere), ataca cada una en su versión más fuerte y devuelve para cada una: falla si, evidencia por conseguir esta semana, criterio de parada, prueba más barata. Ordena por impacto x probabilidad de estar equivocado x lo barato de verificar; cinco como máximo; di qué está bien razonado; termina con qué hacer. El procedimiento completo está en `references/red-team.md`.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/discovery-flows.md` | el usuario quiere un ciclo completo: descubrir, generar ideas, entrevistar, configurar métricas o hacer triage de solicitudes |
| `references/problem-statement-and-framing.md` | plantear o replantear el problema, o escribir una hipótesis comprobable |
| `references/jobs-to-be-done.md` | aclarar trabajos, dolores y beneficios, o fuerzas de cambio |
| `references/interviews.md` | preparar un guion de entrevista o resumir una transcripción |
| `references/opportunity-solution-tree.md` | mapear resultado, oportunidades, soluciones y experimentos |
| `references/ideas-and-experiments.md` | generar ideas desde varios puntos de vista o diseñar experimentos (producto existente o nuevo) |
| `references/assumptions.md` | identificar riesgos en las áreas de riesgo y priorizar qué probar primero |
| `references/feature-requests.md` | analizar y ordenar un lote de solicitudes |
| `references/incoming-request-triage.md` | decidir qué hacer con una solicitud entrante |
| `references/discovery-metrics.md` | elegir north star, métricas de entrada, de salud y contramétricas, y sus umbrales |
| `references/propose-a-product.md` | un dueño tiene una idea y quiere que se investigue y se proponga, empezando por la interfaz |
| `references/red-team.md` | poner a prueba un plan antes de comprometer recursos |
| `references/interview-analysis.md` | codificar transcripciones, calificar la severidad del dolor y decidir qué hallazgos son patrones (tres o más participantes) |
| `references/discovery-sprint-and-cadence.md` | correr un sprint de discovery de diez días, aplicar las reglas de evidencia, o medir y recuperar un hábito semanal de conversaciones con clientes |
| `references/plan-interrogation.md` | cuestionar un plan difuso con una pregunta obligada a la vez antes de ejecutar cualquier cosa |
| `references/scripts.md` | correr el etiquetador de entrevistas, el ordenador de supuestos, la revisión de estructura del árbol o el puntaje de cadencia |

## Dónde viven los resultados

Los resultados van al documento vivo que nombra el perfil (visión, opciones estratégicas, supuestos). Si el perfil no tiene un lugar para ellos, propón uno en el diagnóstico; no crees uno por iniciativa propia.

## Traspasos

Supuestos críticos y riesgos nuevos que aparezcan aquí: `/pm:risks` y `/pm:capacity-changes`. Cuando el alcance esté claro: `/pm:definition`. Personas a entrevistar o alinear: `/pm:stakeholders`. Supuestos de salida al mercado: `/pm:go-to-market`.

## Cómo saber que funcionó

- Toda decisión de alcance cita al menos una pieza de evidencia de primera mano.
- Todo supuesto crítico tiene un responsable, una prueba y una fecha.
- El registro de estrategia muestra al menos dos opciones reales y qué se descartó.
