# Revisión de salud del proyecto y del portafolio

Propósito: calificar la salud a partir de evidencia en cinco dimensiones ponderadas, derivar un estado, compararlo con el estado reportado y llevar las revisiones semanales, mensuales y trimestrales.
Úsalo cuando: te pregunten «cómo va el proyecto», prepares un insumo para el comité directivo o sospeches de un estado que se ve demasiado verde.

Un script calcula los puntajes: `references/scripts.md` (`project_health.py`). El diagnóstico semanal del plugin vive en `/pm:start`; este archivo es el método de calificación y revisión.

## Dimensiones y pesos

| Dimensión | Peso | Medida | Verde | Ámbar | Rojo |
|---|---|---|---|---|---|
| Cronograma | 25% | Retraso pronosticado / duración planeada | Hasta 5% | 5 a 15% | Más de 15% |
| Presupuesto | 25% | Costo pronosticado por encima del presupuesto / presupuesto | Hasta 5% | 5 a 15% | Más de 15% |
| Alcance | 20% | Entregado / (planeado + agregado - retirado) | 90% o más | 75 a 90% | Menos de 75% |
| Calidad | 20% | 0.7 x puntaje de defectos + 0.3 x cobertura de pruebas; puntaje de defectos = proporción resuelta x (1 - 0.5 x proporción crítica) | 95% o más | 85 a 95% | Menos de 85% |
| Riesgo | 10% | Puntaje agregado de riesgo (0 a 100) | Hasta 15 | 15 a 25 | Más de 25 |

Cada dimensión se convierte en un puntaje de 0 a 100 (verde 90 a 100, ámbar 60 a 89, rojo menos de 60) y después en el compuesto ponderado.

## Regla de estado

- **Verde:** compuesto por encima de 80 y toda dimensión por encima de 60.
- **Ámbar:** compuesto de 60 a 80, o cualquier dimensión de 40 a 60.
- **Rojo:** compuesto por debajo de 60, o cualquier dimensión por debajo de 40.

Intervención según el compuesto: 30 o menos, inmediata (en 48 horas, con el patrocinador involucrado); 50 o menos, urgente; 70 o menos, vigilar de cerca; por encima de 70, rutina. Peso de prioridad al ordenar la atención: crítica 1.5, alta 1.2, media 1.0, baja 0.8 (multiplica el compuesto solo para ordenar, no para el estado).

Otras señales por agregar según el criterio: satisfacción de los interesados, satisfacción del equipo, días desde la última actualización, proporción de hitos en riesgo, riesgos críticos abiertos, utilización.

## Estado derivado frente a estado reportado

Pide a cada líder de proyecto un estado autorreportado, deriva uno con la regla de arriba y compáralos. Un proyecto reportado en verde y derivado en ámbar o rojo es una «sandía»: verde por fuera, rojo por dentro. Investiga primero la mayor brecha, pregunta qué evidencia usó quien reporta y anota si la causa es optimismo, falta de datos o un indicador rezagado. Si los datos son demasiado pobres para derivar un estado, ese es el primer hallazgo: corrige los datos antes de la siguiente revisión.

## Ritmo de revisión

**Semanal (proyecto):**
1. Recopila y valida los datos; si un compuesto cae por debajo de 60 o falta un campo crítico, detente y corrige primero los datos.
2. Actualiza el registro de riesgos; todo puntaje por encima de 18 va al patrocinador antes de continuar la revisión (`/pm:risks`).
3. Revisa la capacidad; todo equipo por encima de 90 por ciento o por debajo de 60 por ciento de utilización se marca para una decisión de reasignación (`references/capacity-and-resources.md`).
4. Redacta el resumen: qué cambió, decisiones necesarias, foco de la próxima semana (`references/status-and-executive-reporting.md`).

**Mensual (portafolio):** vuelve a ordenar con el modelo elegido (`references/prioritization-models.md`); actualiza el apetito y revisa la concentración de riesgos correlacionados (`references/risk-quantification.md`); planea la reasignación del siguiente trimestre; realiza una sesión de alineación con los interesados.

**Trimestral:** revisa la contribución a las metas y los cambios en el mercado o la estrategia; revisa el retorno ajustado por riesgo y la exactitud de los pronósticos (`references/business-case-and-roi.md`); brechas de capacidades y decisiones de hacer, comprar o aliarse; reequilibra por horizonte y decide qué detener (`references/prioritization-advanced.md`).

## Vista de portafolio

Cuenta las proporciones de cada estado. Califica el portafolio: crítico cuando más de 30 por ciento está en rojo; preocupante cuando más de 15 por ciento está en rojo o más de 50 por ciento está en ámbar; saludable cuando más de 60 por ciento está en verde; en otro caso, moderado. Identifica la dimensión más débil entre los proyectos y concentra ahí el esfuerzo de mejora. Muchos proyectos urgentes a la vez es un problema de capacidad, no de proyecto: reasigna antes de presionar.

## Recomendaciones por dimensión débil

Cronograma: analiza la recuperación (paralelizar, sumar capacidad a las tareas críticas, recortar alcance). Presupuesto: refuerza el control de costos y vuelve a pronosticar. Alcance: repriorizar, retirar los elementos de menor valor. Calidad: elevar la cobertura de pruebas y corregir las causas de los defectos. Riesgo: escalar los riesgos críticos y agregar mitigación. Compuesto por debajo de 40: considera reestructurar o una revisión de emergencia con los interesados.

## Cómo saber que funcionó

- Cada proyecto muestra cinco puntajes por dimensión, un estado derivado y el estado reportado lado a lado.
- Cada proyecto en ámbar o rojo tiene un dueño nombrado, una causa y una acción con fecha; las sandías se investigaron primero.
- Cada revisión terminó con decisiones registradas en `/pm:records`, no solo con un puntaje.
