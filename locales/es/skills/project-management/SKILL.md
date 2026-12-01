---
name: project-management
description: "Úsala cuando necesites llevar un proyecto o un portafolio de punta a punta: definir el ciclo de vida con puertas e hitos (inicio, planeación, ejecución, monitoreo y control, cierre), redactar un acta de constitución y la línea base del alcance, construir el desglose del trabajo, la ruta crítica y los márgenes, asignar quién es responsable de qué con una matriz RACI y un directorio de a quién dirigirse, cuantificar riesgos, calificar la salud del proyecto a partir de evidencia, priorizar proyectos, calcular retorno y pronósticos de costo, planear la capacidad, pronosticar la entrega como un rango, ejecutar ciclos de gestión repetibles, gobernar el trabajo en el que contribuyen agentes de IA y redactar reportes de estado y ejecutivos. Incluye cinco scripts de biblioteca estándar para salud, riesgo, capacidad, flujo y puertas de ciclo."
---

# Gestión de proyectos: ciclo de vida, control y portafolio

La gestión de proyectos es la disciplina de entregar un alcance acordado en una fecha y con un presupuesto acordados, con alguien responsable de cada entregable. Esta skill cubre un proyecto desde el acta de constitución hasta el cierre y la vista de portafolio de varios. Complementa las skills de nivel producto: `/pm:start` (etapas y diagnóstico), `/pm:risks` (el registro vivo), `/pm:dependencies`, `/pm:stakeholders`, `/pm:cadence` (rituales), `/pm:scrum` (práctica por iteración).

## El ciclo de vida de un vistazo

| Fase | Puerta (hito) | Entregables principales |
|---|---|---|
| Inicio | Acta de constitución aprobada por el patrocinador | Caso de negocio, acta de constitución, registro de interesados |
| Planeación | Plan en línea base | Línea base del alcance, cronograma y ruta crítica, costo, RACI, registro de riesgos, plan de comunicación |
| Ejecución | Cada entregable aceptado | Entregables, reportes de estado, bitácoras de decisiones y de problemas |
| Monitoreo y control | Decisión registrada en cada revisión | Variación, puntaje de salud, pronóstico, acciones correctivas |
| Cierre | Aceptación final y traspaso | Registro de aceptación, traspaso, lecciones aprendidas, archivo |

Detalles, criterios de salida y cómo construir la lista de hitos: `references/lifecycle-phases.md`. Una puerta se supera con evidencia, con el rol responsable nombrado.

## Cómo trabajar

1. **Ubica la fase.** Pregunta cuál fue la última puerta superada con evidencia; eso decide el siguiente paso. Si la respuesta es «ninguna», empieza por el acta de constitución (`references/charter-and-scope-baseline.md`).
2. **Define quién decide.** Antes de planear, llena la matriz RACI y el directorio de a quién dirigirse (`references/raci-and-contact-matrix.md`): un rol responsable final por entregable y por decisión, y una ruta de escalamiento con tiempos límite.
3. **Congela las líneas base.** El alcance, el cronograma y el costo quedan en línea base en la puerta de planeación y solo cambian mediante control de cambios.
4. **Planea con rangos.** Las estimaciones son de tres puntos; la fecha comprometida es una cifra de alta confianza con un margen declarado (`references/schedule-and-critical-path.md`).
5. **Controla cada semana.** Mide, compara contra la tolerancia, encuentra la causa, decide, registra (`references/monitoring-control-and-closure.md`). Deriva la salud a partir de evidencia y compárala con el estado reportado (`references/health-review.md`).
6. **Reporta decisiones, no solo hechos** (`references/status-and-executive-reporting.md`).
7. **Cierra bien:** aceptación, traspaso, pendientes con dueño, lecciones registradas y dueño de los beneficios nombrado.

## Reglas que valen en todas las fases

- Un rol responsable final por entregable y por decisión; roles, no nombres, en los documentos compartidos.
- La causa antes que el efecto en todo enunciado de riesgo, problema y variación.
- Los pronósticos son rangos con una confianza, nunca una sola fecha.
- Nada se marca como terminado sin evidencia que otra persona pueda verificar.
- Lo que el plan no muestra (un cambio, una decisión, un escalamiento) no ocurrió; regístralo (`/pm:records`).
- Cuando un agente ejecuta una tarea, una persona es dueña de ella y una persona la revisa (`references/agentic-delivery-governance.md`).

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/lifecycle-phases.md` | Definas las cinco fases, las puertas, los hitos y los criterios de salida |
| `references/charter-and-scope-baseline.md` | Redactes el acta de constitución, congeles el alcance o atiendas solicitudes de cambio |
| `references/schedule-and-critical-path.md` | Construyas el desglose del trabajo, estimes, encuentres la ruta crítica y dimensiones los márgenes |
| `references/raci-and-contact-matrix.md` | Asignes R, A, C, I por entregable y decisión; construyas el directorio de a quién dirigirse y la ruta de escalamiento |
| `references/monitoring-control-and-closure.md` | Ejecutes el ciclo semanal de control, el manejo de problemas, las medidas de variación y los pasos de cierre |
| `references/risk-quantification.md` | Pongas números a los riesgos: pesos, valor esperado, simulación del cronograma, apetito |
| `references/raid-and-risk-governance.md` | Elijas respuestas por regla, métricas de riesgo, autoridad según la exposición y ruta de madurez |
| `references/health-review.md` | Califiques la salud, derives el estado y hagas revisiones semanales, mensuales y trimestrales |
| `references/portfolio-kpis.md` | Elijas indicadores con fórmulas y metas |
| `references/prioritization-models.md` | Priorices con WSJF, RICE, ICE o MoSCoW; elijas un modelo |
| `references/prioritization-advanced.md` | Necesites Kano, calificación multicriterio, horizontes, frontera eficiente e híbridos |
| `references/business-case-and-roi.md` | Armes el caso de negocio, el retorno, el valor presente neto, la recuperación, el pronóstico de costo y la revisión de beneficios |
| `references/capacity-and-resources.md` | Calcules capacidad efectiva, bandas de utilización, brechas y escenarios de dotación |
| `references/flow-forecasting.md` | Uses medidas de flujo, expectativa de nivel de servicio y pronóstico Monte Carlo |
| `references/pm-loop-playbook.md` | Necesites cinco ciclos de entrega repetibles con estados de detención |
| `references/agentic-delivery-governance.md` | Delegues en agentes de IA con dueños, revisores y puertas |
| `references/status-and-executive-reporting.md` | Estructures el estado semanal y el reporte ejecutivo del portafolio |
| `references/scripts.md` | Ejecutes los scripts de abajo y leas su salida |
| `scripts/project_health.py` | Puntaje de salud, estado y verificación de sandía |
| `scripts/risk_analysis.py` | Puntaje ponderado de riesgo, valor esperado, percentiles del cronograma |
| `scripts/capacity_plan.py` | Utilización, brechas, escenarios de dotación |
| `scripts/flow_metrics.py` | Percentiles del tiempo de ciclo, antigüedad de los elementos, rango de pronóstico |
| `scripts/loop_gate.py` | Puerta para ciclos de entrega en los que participan agentes |

Los flujos guiados que encadenan estos pasos (el ciclo de gestión, la revisión de salud del proyecto y el interrogatorio del plan) se alcanzan mediante `/pm:start`.

## Cómo saber que funcionó

- El proyecto muestra su fase actual, la última puerta con una decisión fechada y una fila de RACI con exactamente un rol responsable final por cada entregable.
- Existen líneas base de alcance, cronograma y costo, y todo cambio posterior está en la bitácora de cambios con una decisión de la autoridad correcta.
- Cada reporte semanal muestra la salud derivada junto al estado reportado, los pronósticos como rangos y las decisiones necesarias con un rol y una fecha límite.
