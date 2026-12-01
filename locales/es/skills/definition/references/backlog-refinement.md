# Refinamiento del backlog

Propósito: mantener la parte superior del backlog lista, ordenada y pequeña, para que la planeación sea una selección y no una sesión de discovery.
Úsalo cuando: las historias sean vagas, las estimaciones varíen mucho, la planeación se alargue o los elementos sigan regresando del sprint sin terminar.

## Ritmo

Refina de forma continua en sesiones cortas (cerca de una hora por semana para un sprint de una o dos semanas), con el product owner, un diseñador si es relevante y las personas que van a construir. Busca tener listos dos sprints de elementos antes de la planeación. El refinamiento no es planeación: prepara los elementos; la planeación se compromete (`references/sprint-plan.md`).

## Pasos de una sesión

1. **Revisa el orden.** Reconfirma la parte superior frente a las metas y la evidencia reciente (`references/prioritization-frameworks.md`). Elimina o archiva los elementos sin responsable o sin disparador para construirlos.
2. **Aclara.** Para cada elemento superior replantea el problema, el usuario y el resultado. Agrega o corrige los criterios de aceptación (`references/user-stories.md`).
3. **Divide.** Si un elemento no cabe en un sprint o no se puede demostrar solo, divídelo (`references/epic-hypothesis-and-breakdown.md`).
4. **Estima.** Usa la unidad del equipo (puntos u horas) o tallas S, M, L. Si las estimaciones difieren mucho, discute el supuesto detrás de los valores altos y bajos y vuelve a votar. Los votos se emiten de forma independiente antes de la discusión.
5. **Encuentra incógnitas.** Marca dependencias, necesidades de diseño, preguntas sobre datos y riesgos; crea spikes con un tiempo acotado y una decisión por producir (`/pm:dependencies`, `/pm:risks`).
6. **Verifica que estén listos** frente a la definición de listo.
7. **Registra.** Actualiza el orden, las estimaciones y las preguntas abiertas; asigna responsables y fechas a las preguntas.

## Definición de listo (adáptala al equipo)

- El problema y el resultado están enunciados en una frase.
- Los criterios de aceptación los puede probar alguien que no los escribió.
- Existen los insumos de diseño o de datos, o primero se programa un spike.
- Las dependencias están nombradas con sus responsables.
- Es lo bastante pequeño para un sprint y está estimado.
- El equipo puede decir qué demostraría en la revisión.

## Higiene del backlog

| Regla | Por qué |
|---|---|
| El detalle crece conforme un elemento sube: títulos al fondo, criterios cerca de la parte superior | Evita desperdicio en elementos que quizá nunca se construyan |
| Pon un tope a la cola de listos | Una cola larga de listos se queda obsoleta |
| Revisa toda la lista cada mes; elimina lo viejo sin evidencia | Un backlog grande esconde las prioridades reales |
| Mantén errores, deuda y solicitudes en una sola lista ordenada, etiquetada por tipo | Un orden, una negociación |
| Cada elemento se vincula con un resultado o una meta | Evita la deriva de funcionalidades |

## Señales de un mal backlog

Elementos que regresan del sprint a medias; estimaciones que difieren por un factor de tres; una planeación que se atora en aclaraciones; muchos elementos con más de un trimestre de antigüedad; nadie que pueda decir por qué el tercer elemento es el tercero.

## Cómo saber que funcionó

- Los elementos de los primeros dos sprints cumplen todos la definición de listo.
- La planeación selecciona elementos en lugar de discutir qué significan.
- Los elementos con más de un trimestre se revisan, se reprograman o se eliminan.
