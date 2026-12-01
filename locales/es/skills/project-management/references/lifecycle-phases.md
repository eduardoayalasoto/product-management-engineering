# Ciclo de vida del proyecto: fases, puertas, hitos, entregables

Propósito: las cinco fases por las que pasa un proyecto, con la puerta de salida, el hito y los entregables de cada una, para que una fase cierre con evidencia y no por el calendario.
Úsalo cuando: inicies un proyecto, decidas si una fase puede cerrarse, construyas la lista de hitos o revises qué falta en una puerta.

Esta es la vista de gestión de proyectos. La vista de producto (descubrir, definir, planear, construir, validar, lanzar, operar) vive en `/pm:start`; las dos corren en paralelo: una etapa de producto suele abarcar varias fases del proyecto.

## Las cinco fases

| Fase | Pregunta que responde | Hito (puerta) | Entregables |
|---|---|---|---|
| 1. Inicio | ¿Debemos hacerlo y quién lo autoriza? | Acta de constitución aprobada por el patrocinador | Caso de negocio, acta de constitución, registro de interesados, riesgos iniciales, patrocinador y gerente del proyecto nombrados |
| 2. Planeación | ¿Cómo, cuándo, con quién y por cuánto? | Plan en línea base (arranque) | Línea base del alcance (enunciado del alcance, estructura de desglose del trabajo, diccionario), línea base del cronograma con ruta crítica, línea base del costo, plan de recursos, matriz RACI, plan de comunicación, registro de riesgos, plan de calidad, reglas de control de cambios |
| 3. Ejecución | ¿Se está haciendo el trabajo según lo planeado? | Cada entregable aceptado contra su criterio de aceptación | Entregables, reportes de estado, bitácora de decisiones, bitácora de problemas, solicitudes de cambio atendidas, actualizaciones al equipo y a los interesados |
| 4. Monitoreo y control | ¿Seguimos en la línea base y qué hacemos cuando no? | Corre durante toda la ejecución; cada revisión termina con una decisión registrada | Reportes de variación, puntaje de salud, pronóstico, acciones correctivas, registro de riesgos actualizado |
| 5. Cierre | ¿Está terminado, aceptado y traspasado? | Aceptación final firmada y traspaso hecho | Registro de aceptación, paquete de traspaso, lecciones aprendidas, costo y cronograma finales, archivo, liberación del equipo |

El monitoreo y control no es un paso posterior a la ejecución: corre en paralelo desde la línea base hasta el cierre (consulta `references/monitoring-control-and-closure.md`).

## Regla de la puerta

Una puerta se supera mostrando evidencia, no declarándolo. En cada puerta responde por escrito tres preguntas:

1. **Criterios:** ¿cuáles de los criterios de salida de la fase se cumplen, con el artefacto que prueba cada uno?
2. **Decisión:** ¿seguir, seguir con condiciones (condición nombrada, dueño, fecha), pausar o detener?
3. **Autoridad:** ¿quién decidió (el rol responsable final en la matriz RACI; consulta `references/raci-and-contact-matrix.md`)?

Registra la respuesta en `/pm:records`. Una puerta superada con condiciones abiertas es un riesgo en el registro hasta que las condiciones se cierren.

## Criterios de salida por fase

**Inicio**
- Problema u oportunidad planteado con un beneficio medible y el costo de no actuar.
- Patrocinador nombrado, con autoridad sobre presupuesto y alcance.
- Criterios de éxito escritos como números o verificaciones de sí o no.
- Alcance de alto nivel, entregables clave, hitos resumidos, techo de presupuesto y principales riesgos presentes en el acta (`references/charter-and-scope-baseline.md`).
- Interesados identificados, con un primer borrador de RACI.

**Planeación**
- Cada entregable descompuesto en paquetes de trabajo con un dueño y una estimación.
- Ruta crítica calculada; márgenes colocados donde lo indica `references/schedule-and-critical-path.md`.
- Capacidad contrastada con el plan (`references/capacity-and-resources.md`).
- Registro de riesgos con dueños, mitigaciones y señales tempranas (`/pm:risks`); dependencias con fecha (`/pm:dependencies`).
- Líneas base congeladas: alcance, cronograma, costo. Los cambios posteriores pasan por control de cambios.
- Plan de comunicación, ritmo de reporte y ruta de escalamiento acordados.

**Ejecución**
- El trabajo se jala contra la línea base; cada entregable tiene una definición de terminado.
- Estado semanal producido a partir de evidencia (`references/status-and-executive-reporting.md`).
- Decisiones, problemas y cambios registrados el día en que ocurren.

**Monitoreo y control**
- Salud calificada en las cinco dimensiones (`references/health-review.md`) con la cadencia acordada.
- Toda variación más allá de la tolerancia tiene una decisión: corregir, replanear, escalar o aceptar.
- Los pronósticos son rangos (`references/flow-forecasting.md`).

**Cierre**
- Todos los entregables aceptados, o los no aceptados listados con una decisión.
- Riesgos, problemas y dependencias abiertos transferidos a un dueño nombrado o cerrados.
- Lecciones aprendidas registradas; plan de medición de beneficios entregado al dueño de negocio.

## Lista de hitos: cómo construirla

1. Parte de las puertas de arriba: acta aprobada, plan en línea base, luego un hito por cada grupo de entregables aceptados y por último la aceptación final.
2. Haz de cada hito un evento observable con una fecha y un rol responsable, nunca una actividad («Módulo de reportes aceptado por finanzas», no «Trabajo de reportes»).
3. Marca los hitos que están en la ruta crítica; esos son los que hay que proteger.
4. Agrega una cuenta regresiva para cada uno: 14, 7, 3 y 1 días antes, como en `/pm:risks` («Anticipate»).

## Adaptación

- Los proyectos cortos o pequeños fusionan Inicio y Planeación en una sola puerta, pero conservan los campos del acta.
- La entrega iterativa repite Ejecución y Monitoreo en ciclos (`/pm:scrum`, `/pm:cadence`); entonces la línea base fija resultados y presupuesto, y la línea base del alcance es el backlog priorizado.
- Nunca elimines una puerta por velocidad; acorta su papeleo.

## Cómo saber que funcionó

- Cada fase tiene una decisión de puerta con fecha (seguir, condiciones, pausar o detener) con el rol responsable nombrado.
- Cada hito es un evento observable con fecha y dueño, y los de la ruta crítica están marcados.
- Ninguna fase cerró con un criterio de salida sin demostrar, salvo que una condición con dueño y fecha esté en el registro.
