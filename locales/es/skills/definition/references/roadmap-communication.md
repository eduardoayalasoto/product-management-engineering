# Comunicación del roadmap

Propósito: presentar un roadmap y sus cambios a directivos, ingenieros y clientes con el formato y el tono adecuados, sin falsa precisión.
Úsalo cuando: necesitas compartir planes, anunciar una funcionalidad, enviar una actualización a las partes interesadas o convertir un historial de cambios en un borrador de notas. Para construir el roadmap mismo usa `references/outcome-roadmap.md`; las notas de versión para usuarios de una versión ya lanzada viven en `/pm:cadence`.

## 1. Elige el formato

| Formato | Mejor para | Costo |
|---|---|---|
| Ahora / siguiente / después | Incertidumbre y flexibilidad estratégica; dirección sin falsa precisión | No puede responder «qué día» |
| Línea de tiempo | Compromisos con fecha fija y coordinación de lanzamientos | Requiere gestión activa de riesgos y dependencias |
| Por temas | Planeación guiada por resultados y alineación entre equipos; iniciativas agrupadas por espacio del problema u objetivo | Requiere un responsable claro por tema |
| Alineado a metas | Mostrar cómo el trabajo sirve a los objetivos | Cada elemento debe asignarse a un resultado clave |

**Plantilla ahora / siguiente / después**

- **Ahora (este periodo):** trabajo comprometido en curso, con responsable, medida de éxito, dependencias y riesgos conocidos.
- **Siguiente (uno a dos periodos):** apuestas priorizadas con un nivel de confianza, discovery que aún se necesita antes de comprometerse, supuestos de recursos.
- **Después (más adelante):** temas estratégicos y dirección, rotulados como no compromiso.

**Tabla trimestral:** periodo, tema, iniciativas clave, medidas de éxito, riesgos (una fila por periodo).
**Tabla por temas:** tema, planteamiento del problema, iniciativas, medida vinculada, responsable (por ejemplo activación, retención, expansión).
**Tabla alineada a metas:** objetivo, resultado clave, iniciativa, hito, equipo. Todo elemento que no se asigne a ningún objetivo ni resultado clave es candidato a eliminarse.

## 2. Adapta a la audiencia

| Audiencia | Empieza con | Incluye | Deja fuera |
|---|---|---|---|
| Consejo y directivos | Resultados, avance frente a las metas estratégicas, riesgo | Concesiones y las decisiones que se necesitan de ellos | Detalle de implementación |
| Ingeniería | Alcance, secuenciación, dependencias | Estado, bloqueos, consecuencias para los recursos | Lenguaje de marketing |
| Clientes | Valor y una ventana de tiempo | Lo que está disponible ahora y lo que viene | Nombres clave internos, fechas que no puedes cumplir |
| Equipos comerciales y de soporte | Qué cambia para las personas a las que atienden | Puntos de conversación, límites conocidos, a quién preguntar | Elementos del roadmap que aún están en discovery |

Usa ventanas (un trimestre, «más adelante este año»), no fechas, salvo que una fecha esté comprometida con un tercero; di qué elementos son compromisos y cuáles son intenciones.

## 3. Actualización a las partes interesadas (periódica)

```
Subject: Product update, <period>
Progress against the plan:
Movement in the measures that matter:
Risks and blockers (cause first, then effect):
Decisions needed (what, from whom, by when):
Focus for the next period:
```

Mantén los términos consistentes en todos los documentos; nunca ocultes una dependencia ni un riesgo; cada siguiente acción tiene un responsable.

## 4. Anuncio de una funcionalidad (seis partes)

1. El problema que tenía la gente. 2. Qué es nuevo. 3. Por qué importa. 4. Quién se beneficia más. 5. Cómo empezar. 6. Cómo dar retroalimentación.
Escribe un titular de resultado, no el nombre de una funcionalidad.

## 5. Notas de versión en dos capas

| Capa | Lector | Contenido |
|---|---|---|
| Para usuarios | Personas que usan el producto | Aspectos destacados; nuevo; mejorado; corregido; límites conocidos. Empieza con el valor, agrupa por trabajo, indica de forma explícita los cambios de comportamiento y los pasos de migración |
| Interna | Equipos que lo operan | Alcance y rango de los cambios, plan de despliegue, revisiones de monitoreo, criterios de reversión, problemas conocidos y mitigaciones |

## 6. Changelog a partir del historial de commits

Usa el ayudante de agrupación por asunto de commit (`scripts/changelog_from_commits.py`, ver `references/scripts.md`) para redactar un borrador de la capa interna: agrupa por prefijo (funcionalidades, correcciones, desempeño, documentación, refactorizaciones, etcétera) y lista primero los cambios incompatibles. El borrador es materia prima; reescribe cada línea en lenguaje de usuario antes de que pase a las notas para usuarios, y descarta los cambios sin efecto visible.

## 7. Revisión de calidad antes de enviar

- La audiencia está indicada y el enfoque le corresponde.
- Los resultados y las concesiones son explícitos, no solo una lista de funcionalidades.
- Los términos coinciden con la comunicación anterior.
- Los riesgos y las dependencias son visibles.
- Las siguientes acciones tienen responsables y fechas o ventanas.
- Nada en ello es un compromiso que no puedas cumplir.

## Cómo saber que funcionó

- Cada versión del roadmap nombra su audiencia y separa los compromisos de las intenciones.
- Cada actualización indica las decisiones que se necesitan, con responsable y fecha, o dice que no se necesita ninguna.
- Ningún elemento de una versión para clientes tiene una fecha más precisa que el compromiso que la respalda.
