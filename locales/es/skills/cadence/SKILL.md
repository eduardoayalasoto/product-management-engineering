---
name: cadence
description: "Úsala al conducir o preparar los rituales semanales de un producto: planning, daily, review, reporte ejecutivo weekly, retrospectiva o handover de fin de sesión. Lee el plan, los registros, las notas de reuniones y las tareas abiertas, conduce cada ceremonia en un orden fijo, aplica criterios de semáforo (verde, amarillo, rojo) y deja un archivo con fecha por ceremonia. Los días de ritual, los patrones, las carpetas y las preguntas fijas de cada semana se configuran desde el perfil del proyecto. Todo lo que produce queda como borrador hasta que el usuario lo aprueba."
---

# Cadence: ceremonias semanales

Ritmo base: **planning al inicio de la semana, daily cada día hábil, review al final de la semana, reporte weekly después del review.** El perfil define los días y las carpetas reales: `ceremonies.planning_day`, `ceremonies.review_day`, `ceremonies.planning_dir`, `ceremonies.review_dir`, `ceremonies.planning_pattern`, `ceremonies.review_pattern` (patrones de nombre de archivo), `ceremonies.index` y `ceremonies.extra_indexes`. Sin perfil, asume lunes y viernes y pregunta dónde van los archivos. Respeta `calendar.holidays` y `calendar.breaks`: si un día de ritual no es hábil, propón el más cercano.

Cada ceremonia deja un archivo en la carpeta que indica el perfil. Antes de crear uno, busca el documento vivo al que pertenece.

## Preguntas fijas

El `.pm/profile.md` del perfil puede listar **preguntas fijas** para hacer en una ceremonia dada (por ejemplo, lo que se le pide al cliente cada semana, o la pregunta de cierre del daily). Léelas al inicio e inclúyelas en el paso que corresponde. Si no hay ninguna definida, usa las predeterminadas de abajo.

## Antes de cualquier ceremonia

1. Lee el plan (ceremonias, entregables de la semana, bloqueos y riesgos) y los planes por área si existen. Si un entregable difiere, mandan los planes por área.
2. Lee la última comunicación, la bitácora de horas (`paths.hours_log`) y el registro de decisiones.
3. Lee las tareas abiertas de tu gestor de tareas y las notas de reuniones de los últimos días (`meetings_scan` / `meetings_read` cuando `pm-registry` está disponible).
4. Ejecuta `pm_diagnose` (o lee los registros) para traer lo vencido y lo próximo a vencer.
5. Si hay una transcripción nueva, extrae decisiones, dueños y fechas con citas; lo que no se dijo entra como pregunta abierta.

## Planning

Orden:

1. **Arrastre:** lo que queda de la semana pasada y por qué (primero lo pendiente).
2. **Objetivos de la semana:** tomados del plan; cada objetivo se divide en entregables y cada entregable en actividades con un día y un rol responsable.
3. **Factibilidad:** ¿se puede demostrar el día del review? Si no, reescribe el "Terminado cuando" en el momento (`/pm:definition`). Marca las actividades que dependen de otros equipos (`/pm:dependencies`).
4. **Capacidad:** personas disponibles esta semana frente a la carga (`/pm:capacity-changes`). Si la carga excede la capacidad, recorta ahora, no el día del review.
5. **Riesgos y dependencias de la semana:** revisa los riesgos de mayor puntaje y las dependencias por vencer; cada uno sale con una acción y un dueño (`/pm:risks`).
6. **Preguntas fijas del perfil** (por defecto: qué necesitamos del cliente o de otros equipos esta semana, y para cuándo).
7. **Confirmación del equipo:** cada área confirma o corrige su parte.
8. **Cierre:** archivo de planning, borrador del plan de actividades para el cliente, tareas en el gestor de tareas.

Si el planning cambia el plan, aplica la propagación (`/pm:records`).

## Daily

Una guía corta, no un reporte: por área, qué se comprometió y qué se espera hoy; bloqueos abiertos con el insumo que falta; tareas de gestión que vencen hoy o ya vencieron; pregunta de cierre (por defecto: "¿Tienes alguna tarea o bloqueo de hoy?"). Después del daily, registra acuerdos, bloqueos nuevos y acciones con dueño y fecha, y cierra lo que ya se reportó.

## Review

1. Compara lo planeado contra lo **demostrado**. "Terminado" solo si el criterio "Terminado cuando" se mostró funcionando.
2. Resume por objetivo: terminado, en curso, bloqueado; primero la causa y después el impacto.
3. Cierra contra los artefactos: contrasta lo confirmado con los tableros de avance (`paths.progress_boards`, `progress_read`). Lo confirmado pero sin marcar se lista como "terminado en la realidad pero sin marcar"; lo marcado sin evidencia, pide la evidencia.
4. Revisa riesgos y dependencias: cierra los resueltos, sube el nivel de los que se movieron, registra los nuevos.
5. Lo que no cerró pasa al arrastre del siguiente planning, con su razón.

## Weekly (reporte ejecutivo)

Se alimenta del review. Estructura: saludo, titular de la semana, estatus por área con semáforo, riesgos con la causa primero, foco de la próxima semana, cierre cordial. La voz y las reglas están en `/pm:stakeholders`. Siempre queda como borrador. `weekly_data` entrega los datos crudos cuando está disponible.

**Semáforo:** la skill lo propone con un criterio escrito; el usuario decide.

| Color | Criterio |
|---|---|
| Verde | Hitos en fecha; ninguna dependencia crítica vencida; ningún riesgo de puntaje alto sin mitigación |
| Amarillo | Un hito en riesgo, o una dependencia crítica vencida con un plan B válido |
| Rojo | Se perdió o se perderá un hito comprometido sin ninguna acción posible dentro de lo acordado |

## Retrospectiva (cada dos semanas o al cerrar un hito)

Formatos: start-stop-continue; 4L (lo que gustó, lo aprendido, lo que faltó, lo que se anheló); velero (viento, ancla, rocas, isla). Antes de discutir, recoge los comentarios de forma anónima para que la primera voz no marque la agenda. Salen como máximo tres acciones, cada una con dueño, fecha y una señal de que funcionó; verifica si se cumplieron las acciones de la retro anterior. Las acciones van al plan o al gestor de tareas, no solo a la minuta.

## Handover (fin de sesión o de turno)

Una nota que la siguiente sesión lee primero.

1. **Concilia antes de escribir:** compara lo que se cree con lo que hay en disco: archivos cambiados, procesos en curso, estado del plan. Un reporte heredado es una afirmación.
2. **Contenido:** objetivo; dónde estamos (hecho, confirmado, pendiente de enviar); evidencia (qué se verificó y cómo); por hacer, en orden; decisiones abiertas con opciones, recomendación y quién decide; dónde vive cada cosa; siguiente acción concreta (nunca "continuar").
3. **Dónde vive:** en la convención del perfil; si no hay, en la sección de bitácora de trabajo de la fuente única de verdad (`paths.ssot`).

Más allá del ritmo semanal, esta skill también cubre sprint reviews con usuarios, talleres, minutas de reunión, notas de versión, votación anónima en una sala y un tablero de estado para trabajo largo o en paralelo. Cuando una retro sigue destapando la misma fricción, cambia la configuración de trabajo misma, no solo la minuta.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/retro.md` | Conduces una retrospectiva: formatos, temas, acciones, arrastre |
| `references/retro-to-improvement.md` | Una retro o sesión expuso fricción repetida y quieres una corrección duradera en plantillas, listas de verificación o automatización |
| `references/sprint-review.md` | Demuestras los resultados del periodo a usuarios o patrocinadores y recoges retroalimentación |
| `references/workshop-facilitation.md` | Diseñas y conduces una sesión de trabajo que debe terminar con decisiones |
| `references/summarize-meeting.md` | Conviertes una transcripción o notas en minuta con decisiones, dueños y fechas |
| `references/anonymous-input-and-voting.md` | Recoges aportes anónimos, votos independientes o preguntas de la audiencia, con o sin herramienta |
| `references/release-notes.md` | Escribes notas para el usuario sobre algo que se liberó |
| `references/handover.md` | Cierras una sesión o turno con una nota desde la cual pueda arrancar el siguiente |
| `references/status-board.md` | El trabajo corre por horas, cruza sesiones o frentes, o el dueño pregunta "¿dónde vamos?" |
| `references/sprint-planning-and-capacity.md` | Planeas un sprint: meta, capacidad a partir de la disponibilidad, revisión del compromiso, qué recortar |
| `references/daily-standup-and-impediments.md` | Conduces el daily, registras bloqueos, escalas con temporizadores y cierras el ciclo |
| `references/sprint-metrics.md` | Calculas velocidad, precisión del compromiso, arrastre, burndown y salud del sprint |
| `references/meeting-analysis.md` | Analizas transcripciones para detectar patrones de comunicación, efectividad de reuniones y tendencias entre reuniones |
| `references/meeting-quality-signals.md` | Consultas los umbrales, las listas de palabras y la calificación de efectividad que usa el análisis de reuniones |
| `references/scripts.md` | Ejecutas el script incluido de estadísticas de transcripciones |

## Cómo saber que funcionó

- Cada ceremonia deja un archivo con fecha en la carpeta del perfil y el índice apunta al vigente.
- Todo lo que se llamó "terminado" se demostró, no solo se reportó.
- Los días de ritual y las preguntas fijas coinciden con el perfil, y ningún ritual cae en feriado o descanso sin avisar.
- El semáforo del borrador del weekly cita la fila del criterio que lo justifica.
