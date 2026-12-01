# Ejemplos de filtros

Un catálogo de filtros listos en la sintaxis neutral del plugin, agrupados por pregunta. Reemplaza `ABC` por el proyecto o área, y los nombres de grupo por los tuyos.

Úsalo cuando: necesitas un filtro para un daily, un dashboard, un reporte o una condición de automatización. La sintaxis y las reglas de rendimiento están en `references/filter-expressions.md`.

## Sprint

| Pregunta | Filtro |
|---|---|
| Sprint actual | `sprint in open_sprints() ORDER BY rank` |
| Un sprint | `sprint = "Sprint 23" ORDER BY priority DESC` |
| Historias sin programar | `project = ABC AND type = story AND sprint is empty AND state != done ORDER BY priority DESC` |
| Arrastre | `sprint in closed_sprints() AND state != done ORDER BY created DESC` |
| Completado en un sprint | `sprint = "Sprint 23" AND state = done` (suma las estimaciones para la velocidad) |
| Agregado después del inicio del sprint | `sprint in open_sprints() AND sprint changed after start_of_week()` |

## Personas y equipos

| Pregunta | Filtro |
|---|---|
| Mi trabajo abierto | `owner = current_user() AND state != done ORDER BY priority DESC, created ASC` |
| Sin asignar | `project = ABC AND owner is empty AND state != done ORDER BY priority DESC` |
| Carga del equipo | `owner in members_of("team") AND state in ("In progress","In review") ORDER BY owner, priority DESC` |
| Lo reporté y sigue abierto | `reporter = current_user() AND state != done ORDER BY created DESC` |
| Donde comenté | `comment ~ current_user() AND state != done` |
| Mi prioridad alta | `owner = current_user() AND priority in (highest, high) AND state != done` |

## Fechas

| Pregunta | Filtro |
|---|---|
| Creados hoy | `created >= start_of_day()` |
| Actualizados en los últimos 7 días | `updated >= -7d ORDER BY updated DESC` |
| Creados este mes | `created >= start_of_month() AND created <= end_of_month()` |
| Sin tocar en 30 días | `state != done AND updated <= -30d ORDER BY updated ASC` |
| Resueltos ayer | `resolved >= start_of_day(-1d) AND resolved < start_of_day()` |
| Vencen esta semana | `due >= start_of_week() AND due <= end_of_week() AND state != done` |
| Vencidos | `due < now() AND state != done ORDER BY due ASC` |

## Estado y flujo

| Pregunta | Filtro |
|---|---|
| Bloqueados | `project = ABC AND label = blocked AND state != done` |
| En revisión, los más antiguos primero | `project = ABC AND state in ("Code review","QA","Pending approval") ORDER BY updated ASC` |
| Listos y sin programar | `project = ABC AND state = ready AND sprint is empty ORDER BY priority DESC` |
| Terminados en los últimos 7 días | `project = ABC AND state = done AND resolved >= -7d ORDER BY resolved DESC` |
| Cambiaron de estado hoy | `state changed after start_of_day() ORDER BY updated DESC` |
| Mucho tiempo en curso | `state = "In progress" AND state changed before -14d ORDER BY updated ASC` |
| Terminados esta semana | `state changed to done during (start_of_week(), now())` |
| Reabiertos | `state was done AND state != done ORDER BY updated DESC` |
| Pasaron por un estado | `state was "In progress" AND state = done AND state changed after start_of_week()` |

## Tipo y prioridad

| Pregunta | Filtro |
|---|---|
| Errores de prioridad alta | `type = bug AND priority in (highest, high) AND state != done ORDER BY priority DESC, created ASC` |
| Bloqueantes | `priority = highest AND state != done ORDER BY created ASC` |
| Grupos (épicas) | `type = epic ORDER BY state, priority DESC` |
| Historias sin criterios | `type = story AND "Acceptance criteria" is empty AND state = backlog` |
| Deuda técnica | `label = tech-debt AND state != done ORDER BY priority DESC` |
| Historias sin estimar | `type = story AND (estimate is empty OR estimate = 0) AND state != done` |
| Subelementos huérfanos | `type = sub-task AND parent is empty` |
| Prioridad alta, sin responsable | `priority in (highest, high) AND owner is empty AND state != done` |

## Vistas combinadas

| Vista | Filtro |
|---|---|
| Trabajo del sprint del equipo | `sprint in open_sprints() AND owner in members_of("team") AND state != done ORDER BY owner, priority DESC` |
| Errores de este mes, sin programar | `type = bug AND created >= start_of_month() AND sprint is empty AND state != done ORDER BY priority DESC, created DESC` |
| Requiere atención | `project = ABC AND priority in (highest, high) AND state in ("In progress","In review") AND updated <= -3d` |
| Estancados | `project = ABC AND state not in (done, cancelled) AND (owner is empty OR updated <= -30d) ORDER BY created ASC` |
| Avance de un grupo | `parent = ABC-123 ORDER BY state, rank` |

## Área y versión

| Pregunta | Filtro |
|---|---|
| En un área | `project = ABC AND area = "frontend" AND state != done` |
| Sin área | `project = ABC AND area is empty AND state != done` |
| Versión objetivo | `target_release = "v2.0" ORDER BY state, priority DESC` |
| Ya liberado | `target_release in released_versions() ORDER BY target_release DESC` |
| Vinculado a X | `item in linked_items("ABC-123") ORDER BY type` |
| Regresión | `type = bug AND affected_release in released_versions()` |

## Etiquetas y texto

| Pregunta | Filtro |
|---|---|
| Por etiqueta | `label = urgent AND state != done` |
| Dos etiquetas | `label in (frontend, bug) AND state != done` |
| Búsqueda en el título | `title ~ "authentication" ORDER BY created DESC` |
| Título o descripción | `text ~ "integration" ORDER BY created DESC` |
| Descripción vacía | `description is empty AND type = story` |

## Reportes

| Métrica | Filtro, luego calcula |
|---|---|
| Velocidad | `sprint = "Sprint 23" AND state = done` y luego suma las estimaciones |
| Tasa de errores | `type = bug AND created >= start_of_month()` y luego cuenta |
| Tiempo de ciclo | `resolved >= start_of_month() AND resolved <= end_of_month()` y luego los días desde el primer in-progress hasta done |
| Entregado este trimestre | `type = story AND resolved >= start_of_quarter()` |
| Capacidad | `owner in members_of("team") AND sprint in open_sprints()` y luego suma las estimaciones |
| Cambió de responsable | `owner changed by current_user() after -7d` |

## Filtros guardados que vale la pena conservar

| Nombre | Filtro |
|---|---|
| Daily | `owner = current_user() AND sprint in open_sprints() AND state != done ORDER BY priority DESC` |
| Tablero del equipo | `project = ABC AND sprint in open_sprints() ORDER BY rank` |
| Errores | `project = ABC AND type = bug AND state != done ORDER BY priority DESC, created ASC` |
| Backlog de deuda | `project = ABC AND label = tech-debt AND state = backlog ORDER BY priority DESC` |
| Triaje | `project = ABC AND state = "To triage" AND created >= -7d ORDER BY created ASC` |

`scripts/filter_builder.py` convierte frases simples como «overdue high priority bugs» en estas expresiones (`references/scripts.md`).

## Cómo saber que funcionó

- Cada filtro guardado tiene un nombre, un responsable y una pregunta que responde.
- Ejecutar los filtros del daily y del tablero del equipo en el standup muestra exactamente lo que el equipo acuerda que está vigente.
- El script constructor reproduce al menos tres filtros de este archivo a partir de sus frases.
