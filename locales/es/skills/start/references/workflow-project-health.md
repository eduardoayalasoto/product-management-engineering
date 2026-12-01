# Flujo: project-health (calificar un proyecto o portafolio a partir de evidencia)

Propósito: derivar el estatus de un proyecto a partir de datos de cronograma, presupuesto, alcance, calidad y riesgo, compararlo con el estatus que reporta la gente y convertir las brechas en decisiones con fecha y un reporte ejecutivo corto.
Úsalo cuando: te pregunten cómo va un proyecto o portafolio, antes de una reunión de comité directivo, o cuando un estatus se vea más verde que la evidencia.

Método detrás: `/pm:project-management` (revisión de salud, cuantificación de riesgos, capacidad, reporte ejecutivo).

## Pasos

1. **Reúne y valida.** Para cada proyecto reúne fechas planeadas y pronosticadas, presupuesto y costo pronosticado, funcionalidades planeadas, agregadas, quitadas y terminadas, defectos, cobertura, el agregado de riesgos abiertos y el estatus reportado. Si falta un campo crítico, dilo y detente ahí para ese proyecto: primero corrige los datos.
2. **Califica.** Calcula las cinco dimensiones (cronograma 25, presupuesto 25, alcance 20, calidad 20, riesgo 10), el compuesto, el estatus derivado y el nivel de intervención. Verde necesita un compuesto por encima de 80 y cada dimensión por encima de 60; rojo es un compuesto por debajo de 60 o cualquier dimensión por debajo de 40. Un script hace la aritmética (`/pm:project-management`, scripts).
3. **Compara con el estatus reportado.** Lista cada proyecto reportado más verde de lo derivado (sandías: verde por fuera, rojo por dentro). Pide la evidencia detrás de cada reporte; no aceptes "sin problemas" como evidencia.
4. **Riesgos.** Vuelve a calificar con `/pm:risks`. Todo puntaje por encima de 18 va al patrocinador antes de continuar la revisión. Cuantifica los principales con valor esperado si hay una decisión de reserva pendiente.
5. **Capacidad.** Revisa la utilización contra los rangos (por debajo de 60, de 60 a 85, de 85 a 95, por encima de 95 por ciento). Marca a cualquiera por encima de 90 o por debajo de 60 por ciento para una decisión de reasignación (`/pm:capacity-changes`).
6. **Pronóstico.** Da las fechas como rangos a partir del historial de rendimiento, con la confianza (`/pm:project-management`, pronóstico de flujo). Rechaza un pronóstico con historial escaso y di por qué.
7. **Decide.** Para cada proyecto en ámbar o rojo: la causa (causa primero), la respuesta (corregir, replanear, escalar, aceptar), el rol que responde según el directorio RACI, la fecha. Escala por la ruta de `/pm:project-management` (matriz RACI y de contactos).
8. **Reporta.** Redacta el reporte ejecutivo: titular con estatus y tendencia, decisiones requeridas con opciones, recomendación, fecha límite y rol que decide, riesgos principales, capacidad, siguiente foco. Voz y estructura: `/pm:stakeholders`. Propónlo; no envíes nada sin aprobación.

## Cadencia

Semanal para un proyecto, mensual para el portafolio (reordena con el modelo de priorización, revisa la concentración de riesgos correlacionados), trimestral para el balance y las decisiones de detener.

## Traspasos

| Hallazgo | Skill |
|---|---|
| Entradas de riesgo desactualizadas o faltantes | `/pm:risks` |
| Insumos externos sin confirmar | `/pm:dependencies` |
| Deriva de alcance o de supuestos | `/pm:capacity-changes`, `/pm:definition` |
| Comunicación con el patrocinador o el cliente | `/pm:stakeholders`, `/pm:client-governance` |
| Variación de presupuesto | `/pm:budget` |
| Problemas de ceremonias | `/pm:cadence`, `/pm:scrum` |

## Cómo saber que funcionó

- Cada proyecto muestra cinco calificaciones por dimensión, el estatus derivado y el reportado lado a lado, y cada sandía tiene una explicación.
- Cada ámbar o rojo tiene una causa, una respuesta, un rol que responde y una fecha.
- Las fechas del reporte son rangos con una confianza, y el borrador del reporte lista las decisiones con un rol y una fecha límite.
