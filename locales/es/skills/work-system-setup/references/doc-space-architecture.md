# Arquitectura del espacio de documentación

Patrones para dividir los documentos en espacios, dar forma al árbol de páginas, nombrar, etiquetar, enlazar, archivar y definir permisos, según el tamaño de la organización. Amplía `references/documentation-space.md`.

Úsalo cuando: eliges cuántos espacios necesita un proyecto u organización, las páginas no se encuentran, o un espacio está rebasando su estructura. Los bloques de construcción de páginas están en `references/doc-components.md`.

## Tres formas de dividir los espacios

| Patrón | Distribución | Fortalezas | Debilidades | Ideal para |
|---|---|---|---|---|
| Por equipo | Un espacio por equipo o función | Responsabilidad clara, límites naturales de permisos | Contenido entre equipos duplicado, silos, difícil ver un proyecto de punta a punta | Equipos estables con departamentos claros |
| Por proyecto | Un espacio por proyecto o producto | Todo en un solo lugar, incorporación sencilla, archivo limpio al terminar | Conocimiento del equipo disperso, proliferación de espacios, sin lugar claro para el trabajo continuo | Organizaciones por proyectos, agencias |
| Híbrido | Wiki compartida, estándares de equipo, especificaciones de producto, espacios de proyectos entre equipos, archivo | Equilibra ambos, el conocimiento compartido tiene hogar, ruta de archivo clara | Más configuración, requiere gobernanza, algo de duda sobre dónde ubicar | Organizaciones en crecimiento con varios proyectos simultáneos |

## Árbol de páginas

- Máximo cuatro niveles; tres es lo ideal. Más allá, usa etiquetas.
- Árbol estándar:

```
Space home (purpose, quick links, recent updates)
  Getting started   (onboarding, tool setup, key contacts)
  Projects          (one branch per project: overview, requirements, design, meeting notes)
  Processes         (workflow, release process, on-call runbook)
  References        (decisions, interface docs, glossary)
  Archive           (closed projects, deprecated processes)
```

- `scripts/space_structure_generator.py` propone un árbol, etiquetas y sugerencias de permisos a partir de la descripción de un equipo (`references/scripts.md`).

## Página de inicio

1. El propósito en un párrafo.
2. De cinco a siete enlaces rápidos.
3. Una lista de actualizados recientemente del espacio.
4. Un enlace de primeros pasos.
5. Responsable del espacio y colaboradores.

## Nomenclatura

Títulos descriptivos y claros, sin abreviaturas; una fecha en las páginas con vigencia limitada («2026-Q1 planning»); prefijo con fecha para las reuniones; un solo estilo de mayúsculas; sin caracteres que rompan enlaces. La forma compacta para nombres de archivo está en `references/documentation-space.md`.

## Taxonomía de etiquetas

| Categoría | Ejemplos |
|---|---|
| Tipo de contenido | meeting-notes, decision, specification, runbook, retrospective |
| Estado | draft, in-review, approved, deprecated, archived |
| Equipo | team-engineering, team-product, team-design |
| Proyecto | project-alpha, project-beta |
| Prioridad | high-priority, p1, critical |

Reglas: minúsculas con guiones; un vocabulario documentado; de tres a cinco etiquetas por página; audita cada trimestre y elimina las que no se usen o sean inconsistentes. Combina las etiquetas con consultas del espacio, por ejemplo todas las páginas con la etiqueta meeting-notes en un espacio, especificaciones aprobadas, o decisiones modificadas en los últimos 30 días.

## Enlaces

| Situación | Haz |
|---|---|
| Una sola fuente de verdad | Enlaza a ella |
| El contenido debe verse en varios lugares | Incrusta la página completa |
| Solo se necesita una parte de una página en otro lugar | Incrusta un extracto marcado |

Usa títulos completos en los enlaces, explica por qué importa un enlace, haz que toda página sea alcanzable desde la navegación y termina las páginas de contenido con una lista de páginas relacionadas.

## Archivo

Archiva cuando un proyecto cerró hace más de 90 días, un proceso quedó obsoleto, una página no se actualizó en 12 meses, o una página más nueva la reemplaza.

1. Agrega la etiqueta archived.
2. Muévela a la sección de archivo o a un espacio de archivo dedicado.
3. Agrega una nota arriba: archivada en una fecha, reemplazada por un enlace.
4. Corrige los enlaces entrantes.
5. No la elimines; las páginas archivadas guardan la historia.

Un espacio de archivo dedicado funciona bien: mueve árboles completos de proyectos al cerrarlos, ponlo en solo lectura y revísalo cada año para ver qué contenido por fin puede eliminarse.

## Patrones de permisos

| Patrón | Regla | Ideal para |
|---|---|---|
| Abierto por defecto | Todos leen, los miembros editan, los responsables administran | Organizaciones centradas en la transparencia |
| Restringido por defecto | Solo grupos nombrados, acceso por solicitud | Trabajo regulado o confidencial |
| Por niveles | Nivel público (wiki compartida), nivel de equipo, nivel restringido (personas, finanzas, legal) | La mayoría de las organizaciones |

Usa grupos, alinéalos con los grupos del sistema de identidad, audita cada trimestre, escribe el modelo en la página de inicio y usa restricciones a nivel de página con moderación porque rompen la herencia y son difíciles de auditar (`references/access-and-permissions.md`).

## Escala

| Tamaño de la organización | Espacios | Patrón | Gobernanza |
|---|---|---|---|
| Menos de 50 | 3 a 5 | Por equipo | Ligera |
| 50 a 200 | 10 a 20 | Híbrido | Taxonomía de etiquetas, revisiones de contenido trimestrales |
| Más de 200 | 20 a 50 o más | Híbrido completo | Responsables de espacio, custodios de contenido, archivo automatizado, revisión anual de la estructura |

## Cómo saber que funcionó

- Cada espacio declara su propósito y su responsable en su página de inicio, y el árbol tiene como máximo cuatro niveles de profundidad.
- Un miembro nuevo encuentra el plan vigente, la última decisión y la página de incorporación en dos minutos sin preguntar.
- Las páginas archivadas llevan la etiqueta, la fecha y un enlace a su reemplazo.
