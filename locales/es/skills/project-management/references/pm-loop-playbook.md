# Manual del ciclo de gestión: cinco ciclos de entrega repetibles

Propósito: cinco ciclos para la gestión diaria de la entrega, cada uno con el mismo contrato (observar, elegir, actuar, verificar, registrar, repetir o detener), con un disparador nombrado, una puerta verificable y estados de detención nombrados.
Úsalo cuando: conviertas una tarea de gestión recurrente en una rutina acotada o ejecutes paso a paso una meta de entrega con verificación.

Recorrido con las skills que se llaman en cada paso: `skills/start/references/workflow-pm-loop.md`. La puerta de gobierno para ciclos en los que participan agentes: `references/agentic-delivery-governance.md`.

## El contrato del ciclo

1. **Observar:** trae el estado fresco (nunca las cifras de la semana pasada).
2. **Elegir:** el único elemento de mayor palanca.
3. **Actuar:** un cambio acotado y reversible.
4. **Verificar:** una comprobación que pueda ejecutar alguien o algo distinto de quien actúa.
5. **Registrar:** qué se hizo, la evidencia, el resultado.
6. **Repetir o detener:** en un estado de detención nombrado.

Estados de detención: **éxito**, **sin acción limpia** (no hay nada que hacer: registra y sal; no inventes trabajo), **bloqueado**, **requiere aprobación** (el siguiente paso necesita la autoridad de alguien), **agotado** (presupuesto consumido), **estancado** (sin avance a lo largo de rondas repetidas). Agotado y estancado son escalamientos, nunca se reportan como éxito. Presupuestos por defecto: 3 intentos por tarea, 12 iteraciones por meta.

## Ciclo 1: ciclo de flujo (semanal)

- **Observar:** exportación de tareas, medidas de flujo (`references/flow-forecasting.md`).
- **Elegir:** el elemento más viejo que supere el percentil 85 del tiempo de ciclo; la antigüedad vence a la tendencia.
- **Actuar:** desbloquéalo, concentra al equipo en él o divídelo con el equipo.
- **Verificar:** la semana siguiente el elemento salió de la lista de alertas y el cumplimiento de la SLE no bajó.
- **Detener:** éxito tras dos semanas limpias; estancado si el mismo elemento se marca tres semanas (escala al líder de entrega por rol); requiere aprobación si la solución cambia el alcance.

## Ciclo 2: ciclo del reporte de salud (cada periodo de reporte)

- **Observar:** puntajes de salud (`references/health-review.md`), estados reportados.
- **Elegir:** la mayor brecha entre el estado derivado y el reportado.
- **Actuar:** investiga con el líder del proyecto; actualiza riesgos y capacidad.
- **Verificar:** la brecha se reduce el siguiente periodo y todo rojo tiene un dueño y una acción con fecha.
- **Detener:** éxito; bloqueado si los datos son demasiado pobres para derivar un estado (corrige primero los datos).

## Ciclo 3: ciclo de acciones de retrospectiva (cada iteración)

La retrospectiva no es el ciclo; lo es la tasa de cumplimiento de sus acciones.

- **Observar:** la lista de acciones de retrospectivas pasadas y su tasa de cumplimiento.
- **Elegir:** la acción abierta más antigua con un dueño nombrado.
- **Actuar:** termínala o elimínala de forma explícita con un motivo (una acción cancelada con motivo es mejor que una zombi).
- **Verificar:** la tasa de cumplimiento sube a lo largo de tres iteraciones.
- **Detener:** éxito con 70 por ciento o más; estancado cuando está plana durante tres iteraciones, y entonces cambia el formato de la retrospectiva (`/pm:cadence`, `/pm:scrum`).

## Ciclo 4: ciclo de higiene de RAID (cada dos semanas)

- **Observar:** riesgos, supuestos, problemas y dependencias sin dueño, sin fecha de revisión o sin mitigación; problemas abiertos por más de 30 días.
- **Elegir:** la entrada crítica más rancia.
- **Actuar:** vuelve a calificar (`references/risk-quantification.md`); haz un premortem para el trabajo nuevo (`/pm:risks`).
- **Verificar:** ninguna entrada crítica sin dueño y mitigación; la antigüedad de revisión más vieja por debajo de la cadencia de revisión.
- **Detener:** éxito; sin acción limpia cuando nada está rancio.

## Ciclo 5: ciclo de cadencia de comunicación (semanal)

- **Observar:** qué reuniones de estado se realizaron; qué actualizaciones se enviaron; quién preguntó «qué está pasando».
- **Elegir:** la mayor reunión de difusión de estado.
- **Actuar:** reemplázala con una actualización escrita breve (avances, planes, problemas) y reserva las reuniones para decisiones (`references/status-and-executive-reporting.md`, `/pm:stakeholders`).
- **Verificar:** baja la proporción de actualizaciones en vivo frente a las escritas; ningún escalamiento dice «nadie me avisó».
- **Detener:** éxito; requiere aprobación cuando un interesado insiste en una reunión en vivo (es su decisión; regístrala).

## Reglas para todos los ciclos

1. Un cambio acotado y reversible por iteración.
2. Estado fresco antes de cada acción de consecuencia.
3. Separa el número que optimizas del número que acepta el resultado (si afinas el cumplimiento de la SLE, revisa también el rendimiento y la antigüedad).
4. Todo escalamiento nombra un rol humano y adjunta el registro de evidencia.
5. Nunca edites una puerta para pasarla.

## Cómo saber que funcionó

- Cada ejecución de un ciclo tiene un estado de detención nombrado, y las ejecuciones agotadas o estancadas muestran un escalamiento, no un éxito.
- Cada paso del ciclo tiene evidencia registrada (salida de un comando, reporte guardado o entrada de decisión).
- El elemento más rancio de cada ciclo se reduce a lo largo de tres ejecuciones.
