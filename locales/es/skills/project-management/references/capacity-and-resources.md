# Planeación de capacidad y recursos

Propósito: calcular la capacidad utilizable, compararla con el esfuerzo requerido, encontrar brechas y sobreasignación, y probar cambios de dotación con escenarios hipotéticos.
Úsalo cuando: el plan suponga que las personas están libres, alguien parezca sobrecargado o un proyecto necesite saber si debe sumar o mover personas.

Un script hace la aritmética: `references/scripts.md` (`capacity_plan.py`). La capacidad a nivel de iteración (planeación con arrastre y ausencias) está en `/pm:cadence`; la capacidad como supuesto registrado: `/pm:capacity-changes`.

## Capacidad efectiva

Horas efectivas por semana = horas programadas x (1 - carga indirecta). Proporciones de carga indirecta por defecto, para reemplazar por las que midas:

| Carga indirecta | Proporción |
|---|---|
| Reuniones | 15% |
| Aprendizaje y desarrollo | 5% |
| Administración | 10% |
| Cambio de contexto entre proyectos | 5% |
| Tiempo libre e incapacidades | 12% |

Eso deja cerca de 53 por ciento del tiempo programado para trabajo de proyecto, por lo que un plan construido sobre 40 horas por persona es optimista. Capacidad libre = horas efectivas x (1 - utilización actual).

## Bandas de utilización

| Utilización | Banda | Acción |
|---|---|---|
| Menos de 60% | Subutilizada | Candidata para otro trabajo o para aprovechar sus habilidades en otro lugar |
| 60 a 85% | Meta | Sostenible; mantén 70 a 85 por ciento como objetivo |
| 85 a 95% | Sobreutilizada | Vigila la calidad y el riesgo; alivia en cuestión de semanas |
| Más de 95% | Crítica | Reasigna ya; aquí viven los puntos únicos de falla |

Marca a todo equipo por encima de 90 por ciento o por debajo de 60 por ciento para una conversación de reasignación en la revisión semanal de salud (`references/health-review.md`).

## Esfuerzo requerido y brecha

1. Estima el esfuerzo por paquete de trabajo (`references/schedule-and-critical-path.md`).
2. Multiplica por la complejidad: simple 1.0, moderada 1.2, compleja 1.5, muy compleja 2.0.
3. Horas requeridas por semana = horas ajustadas / duración en semanas.
4. Brecha = horas requeridas por semana - horas asignadas por semana. Una brecha positiva es trabajo sin financiar.
5. Empata habilidades: una persona es candidata cuando tiene al menos un nivel operativo en las habilidades necesarias (por ejemplo 0.6 o más en una escala de 0 a 1); ordena a los candidatos por coincidencia de habilidades y luego por horas libres. La eficiencia por rol puede escalar las horas efectivas de una persona (por ejemplo, un perfil sénior en 1.2, uno junior en 0.7), pero mídela antes de usarla.

## Escenarios hipotéticos

Prueba: sumar una persona, quitar una persona (ausencia, salida), mover una persona entre proyectos, retrasar un inicio, recortar alcance. Para cada uno reporta las horas libres frente a las brechas abiertas y el cambio de costo. Un escenario «cubre la brecha» solo cuando las horas libres de personas adecuadas alcanzan las horas requeridas, no cuando el número de personas parece suficiente.

## Vista de costo

Costo de un paquete de trabajo = horas x tarifa por rol. Usa las tarifas solo para presupuestar (`/pm:budget`), nunca para clasificar a las personas.

## Hallazgos comunes y respuestas

| Hallazgo | Respuesta |
|---|---|
| Una persona crítica en varios proyectos | Redistribuye; capacita en otras áreas; reduce el número de proyectos en paralelo |
| Brecha en la ruta crítica | Mueve capacidad ahí primero, o recorta alcance (`references/schedule-and-critical-path.md`) |
| Personas subutilizadas con habilidades equivocadas | Plan de capacitación o decisión de contratación, mostrada en la revisión trimestral |
| Muchos proyectos urgentes a la vez | Un problema de capacidad del portafolio: detén o retrasa algo (`references/prioritization-models.md`) |

## Cómo saber que funcionó

- La capacidad del plan usa horas efectivas (después de la carga indirecta) y las proporciones de carga indirecta están por escrito.
- Cada proyecto muestra horas requeridas frente a asignadas por semana, y cada brecha positiva tiene un dueño y una decisión.
- Nadie permanece por encima de 95 por ciento de utilización durante dos revisiones consecutivas sin una decisión registrada.
