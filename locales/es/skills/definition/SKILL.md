---
name: definition
description: "Úsala al definir o priorizar qué construir: redactar un documento de requisitos, alcance y fuera de alcance, criterios de éxito medibles, historias de usuario, job stories o elementos porqué-qué-aceptación con criterios de aceptación, story mapping, épicas como hipótesis comprobables, dividir historias demasiado grandes, refinamiento del backlog, metas (OKR), hitos que indican qué se demuestra y quién lo confirma, ruta crítica, criterios de «Terminado cuando», escenarios de prueba, planeación de sprint, datos de muestra, puntaje de oportunidades (puntaje de oportunidad, ICE, RICE, matriz ponderada, MoSCoW), votación grupal independiente y roadmaps basados en resultados. Prioriza el problema, no la funcionalidad."
---

# Definición y priorización

Etapas 2 y 3 del ciclo de vida (`/pm:start`). El resultado va en los documentos vivos que nombra el perfil del proyecto (`paths.plan`, `paths.deliverables_matrix`, artefactos de área).

## Qué se define y en qué orden

| Artefacto | Qué responde | Regla |
|---|---|---|
| Alcance y fuera de alcance | Qué entra y qué no, como una lista cerrada | El "fuera de alcance" se escribe y se acuerda; sin él no hay control de cambios |
| Criterios de éxito | Cómo sabremos que funcionó | Medibles, con fuente de datos y fecha de medición |
| Casos de uso o historias | Qué hace la persona que usa el producto | Una historia = un resultado verificable; criterios de aceptación como dado / cuando / entonces |
| Metas (OKR) | A qué resultado contribuye el trabajo | Resultados, no tareas; un conjunto por producto salvo que el perfil indique otra cosa |
| Hitos | Qué debe funcionar y para cuándo | Cada hito dice **qué se demuestra** y **quién lo confirma**, no solo la fecha (perfil `milestones[].confirms`) |
| Ruta crítica | Qué cadena de dependencias fija la fecha final | Dibújala una vez y revísala antes de mover cualquier fecha |

**Documento de requisitos, sí o no.** Es opcional. Si el perfil dice que el producto se define mediante otros artefactos (artefactos de área o especificaciones), no vuelvas a crear uno. Lo que no puede faltar es que el alcance, el éxito y los casos de uso estén escritos en algún documento vivo. Cuando se quiera uno, mantenlo ligero (`references/create-prd.md`).

## Cómo escribir un buen criterio de "Terminado cuando"

1. Describe lo que cualquier integrante del equipo puede **hacer y ver** al final, no lo que se construyó.
2. Nombra el ambiente (local, desarrollo, producción) y los datos (reales, de prueba).
3. Se demuestra el día de la revisión; si no se puede, reescríbelo en la planeación.
4. "Terminado" sin una demostración es "en curso".

## Historias bien divididas

Si una historia no cabe en una semana o no se puede demostrar sola, divídela. Patrones: por paso del flujo de trabajo, por regla de negocio, por tipo de usuario, por variante de datos, por camino feliz y luego excepciones, el caso más simple primero. Cada parte conserva valor para quien la usa. La lista completa está en `references/epic-hypothesis-and-breakdown.md`.

## Priorización

Prioriza **el problema**, no la funcionalidad. Puntaje de oportunidad = importancia x (1 - satisfacción), ambas de 0 a 1. ICE = impacto x confianza x facilidad. RICE = (alcance x impacto x confianza) / esfuerzo. Matriz ponderada para consenso con varios criterios. MoSCoW solo para recortar un alcance cerrado. **Votación independiente:** reúne los votos antes de la discusión para que la opinión más senior no sesgue a las demás. Fórmulas, guía de selección y el panorama de los nueve marcos: `references/prioritization-frameworks.md`.

## Roadmap de resultados

> Permitir que **<segmento>** logre **<resultado>** para que **<impacto de negocio>**.

Cada resultado lleva su métrica, sus dependencias y una ventana (un periodo, no una fecha exacta), salvo que sea un hito comprometido con un tercero. Procedimiento: `references/outcome-roadmap.md`.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/create-prd.md` | escribir o revisar un documento de requisitos ligero con propuestas de valor de seis partes |
| `references/user-stories.md` | escribir historias y elegir entre los tres formatos; descomponer una funcionalidad |
| `references/job-stories.md` | la situación importa más que el rol |
| `references/wwas.md` | cada elemento debe llevar su razón estratégica (porqué, qué, aceptación) |
| `references/user-story-mapping.md` | el backlog necesita una vista de todo el recorrido o cortes de versiones |
| `references/epic-hypothesis-and-breakdown.md` | plantear una iniciativa grande como una apuesta comprobable o dividir un elemento demasiado grande |
| `references/backlog-refinement.md` | los elementos no están listos, las estimaciones divergen, la planeación se alarga |
| `references/okrs.md` | definir objetivos y resultados clave |
| `references/outcome-roadmap.md` | convertir un roadmap de funcionalidades en resultados |
| `references/prioritization-frameworks.md` | calificar y ordenar problemas o iniciativas |
| `references/sprint-plan.md` | planear una iteración: capacidad, selección, riesgos, definición de terminado |
| `references/project-charter.md` | convertir los criterios de éxito, el alcance y la lista de fuera de alcance del acta en historias y en la definición de terminado (el acta en sí está en `/pm:project-management`) |
| `references/test-scenarios.md` | convertir criterios en pruebas ejecutables |
| `references/sample-data.md` | producir datos falsos para desarrollo, pruebas o demos |
| `references/prd-formats.md` | elegir entre un documento completo, una página, un resumen de funcionalidad o una épica, y correr el ciclo de revisión |
| `references/prd-from-code.md` | escribir requisitos a partir de una base de código existente, pantalla por pantalla, en lenguaje de negocio |
| `references/rice-and-capacity.md` | puntuar con escalas RICE fijas, poner a prueba el orden, equilibrar el portafolio y ajustar a la capacidad |
| `references/roadmap-communication.md` | presentar un roadmap o sus cambios a directivos, ingenieros y clientes; anuncios y borradores de cambios |
| `references/scripts.md` | correr el calculador de RICE, el mapa de código o el redactor de changelog |

La revisión de red team de un plan vive en `/pm:discovery` (`red-team`).

## Traspasos

Dependencias descubiertas durante la planeación: `/pm:dependencies`. Cambios de capacidad y de alcance: `/pm:capacity-changes`. Riesgos del plan: `/pm:risks`. Ejecución semanal del plan: `/pm:cadence`. Control de la liberación: `/pm:quality-launch`.

## Cómo saber que funcionó

- Cada entregable tiene un criterio de "Terminado cuando" demostrable.
- Cada hito nombra quién lo confirma.
- La lista de fuera de alcance está escrita y acordada.
