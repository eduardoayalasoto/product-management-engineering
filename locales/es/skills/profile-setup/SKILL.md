---
name: profile-setup
description: "Úsala al iniciar el plugin en un producto o proyecto nuevo, o cuando el perfil del proyecto falta o está desactualizado. Hace una entrevista corta en cinco bloques (producto y etapa, equipo y cadencia, cliente y gobierno, reglas y límites, voz y tono) y crea <project>/.pm/profile.json y <project>/.pm/profile.md, que leen todas las demás skills de pm. Puede generar la estructura de carpetas de un producto nuevo."
---

# Perfil del proyecto

Un perfil es lo que hace que el plugin sea específico de un producto. Vive en el proyecto y tiene dos archivos:

- **`<project>/.pm/profile.json`**: datos que lee el diagnóstico (rutas, etapa, hitos, calendario, horizontes).
- **`<project>/.pm/profile.md`**: reglas propias del proyecto que se leen y se aplican (gobierno del cliente, voz, límites de carpetas, ceremonias específicas, piezas derivadas que hay que regenerar).

Un perfil no repite el método; solo lo ajusta o lo completa. Donde el perfil y una skill difieren, gana el perfil.

## Modo de inicio: crear el perfil

Entrevista corta, con un máximo de cuatro preguntas por bloque. No preguntes lo que ya está en la conversación o en los archivos.

**Bloque 1 · Producto y etapa:** nombre; para quién es; etapa actual (`/pm:discovery`, `/pm:definition`); fecha del hito final y quién lo confirma; tamaño (pequeño, mediano, grande).

**Bloque 2 · Equipo y cadencia:** áreas o roles; días de las ceremonias; herramienta para tareas y para notas de reunión; calendario (feriados, pausas); dónde se reporta el avance (`/pm:cadence`).

**Bloque 3 · Cliente y gobierno:** ¿hay un cliente o una infraestructura que pertenece a alguien más? Si es así, haz las ocho preguntas de `/pm:client-governance`. Plazos contractuales.

**Bloque 4 · Reglas y límites:** carpetas donde se permite escribir; qué no se toca nunca; voz de documentación y voz de comunicación; si se permiten nombres de personas; qué documentos ya existen (plan, registros, índices) para no duplicar nada.

**Bloque 5 · Voz y tono:** corre la entrevista de voz y tono de `/pm:writing`: idiomas y configuración regional por audiencia, luego el equipo interno, el producto y los interesados. Registra el resultado en `.pm/voice.md` y las configuraciones regionales en `languages`.

Después:

1. Crea `.pm/profile.json` y `.pm/profile.md` a partir de `assets/profile.example.json` y `assets/profile.md`.
2. Propón una estructura de carpetas o mapea los documentos que ya existen; no muevas nada sin aprobación. Para un producto nuevo, `/pm:profile-setup` puede generar una estructura de carpetas con `scripts/scaffold.py`.
3. Siembra los registros (riesgos, dependencias, supuestos, decisiones, cambios) con lo que ya se sabe, citando fuentes; marca como pendiente lo que falte (`/pm:records`).
4. Lee el perfil de vuelta y confirma que se interpreta bien y que las rutas se resuelven.

## Campos de `profile.json`

| Campo | Uso |
|---|---|
| `name`, `product` | Identificación |
| `current_stage`, `parallel_stages` | Punto de partida del diagnóstico |
| `anticipation_horizon_days` | Ventana para "se acerca" (por defecto 14) |
| `paths.risks`, `.dependencies`, `.assumptions`, `.changes`, `.decisions` | Registros vivos, relativos a la raíz del producto |
| `paths.plan`, `.ssot`, `.hours_log` | Documentos base |
| `paths.meetings_dir` | Carpeta de notas de reunión (Markdown o texto) |
| `paths.progress_boards` | Lista de rutas de tablas en Markdown o CSV con una columna de estado |
| `paths.deliverables_matrix` | Tabla de entregables en Markdown o CSV |
| `paths.budget` | Registro de presupuesto (`/pm:budget`); lo leen `budget_summary` y el diagnóstico |
| `paths.sprints` | Registro de sprints (capacidad, comprometido, completado); lo lee `sprint_metrics` |
| `paths.impediments` | Registro de impedimentos; el diagnóstico marca los abiertos sin escalamiento |
| `paths.voice` | Guía de voz y tono (`/pm:writing`); por defecto `.pm/voice.md` |
| `languages` | Códigos de configuración regional `{internal, product, stakeholders}`, como `en-US` o `es-MX` |
| `paths.queue` | Cola de ejecución del orquestador (`/pm:orchestration`); la leen `queue_next` y `audit_queue` |
| `orchestration` | `{wip_limit, stale_days}`: elementos que pueden estar en ejecución a la vez (por defecto 3) y días antes de marcar como estancado un elemento en ejecución (por defecto 3) |
| `paths.raci` | Matriz RACI y directorio de contactos; lo leen `raci_check` y `raci_who` |
| `timeline` | `{start, end, currency}`: fechas del proyecto y moneda, usadas para comparar el gasto con el tiempo transcurrido |
| `ceremonies.planning_dir`, `.review_dir`, `.index`, `.extra_indexes` | Dónde viven las ceremonias y sus índices |
| `ceremonies.planning_day`, `.review_day` | Números de día de la semana (0 = lunes) |
| `ceremonies.sprint_weeks` | 1 o 2; el diagnóstico espera una planeación solo en la primera semana de un sprint y una revisión solo en su última semana. Las semanas anteriores a `timeline.start` se ignoran |
| `ceremonies.planning_pattern`, `.review_pattern` | Expresión regular con el grupo de la fecha |
| `calendar.holidays` | Lista de fechas `YYYY-MM-DD` |
| `calendar.breaks` | Lista de `{name, start, end}` |
| `milestones` | Lista de `{name, date, confirms, done}` |
| `limits.writable_paths` | Dónde se permite escribir |

Las fechas son `YYYY-MM-DD`. Las rutas son relativas a la raíz del producto. Los valores desconocidos se dejan vacíos o en `null`, nunca se inventan.

## Cómo saber que funcionó

- `.pm/profile.json` se interpreta sin errores y cada ruta que contiene existe o está marcada como por crear.
- `.pm/profile.md` no repite lo que las skills ya dicen.
- Cada documento existente del proyecto está mapeado a un registro o a una carpeta.
- No se movió ni se escribió nada fuera de `limits.writable_paths`.
