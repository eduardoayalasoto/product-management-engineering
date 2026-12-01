# Flujos de discovery (secuencias de principio a fin)

Propósito: cinco secuencias listas que encadenan las referencias de discovery en una sola sesión guiada, cada una con puntos de control donde el usuario puede redirigir.
Úsalo cuando: el usuario pida un ciclo completo (descubrir), ideas o experimentos, una sesión de entrevista, la configuración de métricas o un triage de solicitudes, en lugar de una sola herramienta.

Reglas para todos los flujos: haz primero la pregunta más importante y de forma conversacional; acepta archivos, texto pegado o la conversación como contexto; avisa de entrada que un ciclo completo toma de 15 a 30 minutos; en cada punto de control deja que el usuario se salte pasos o profundice; guarda el resultado en el documento vivo que nombra el perfil.

## Flujo 1: Ciclo completo de discovery

1. **Contexto.** ¿Producto existente (discovery continuo con usuarios reales) o producto nuevo (discovery inicial de una demanda sin validar)? Qué se explora, qué ya se sabe, qué decisión informa (construir o descartar, priorizar, pivotar).
2. **Divergir.** Genera ideas desde tres puntos de vista y presenta las diez mejores (`references/ideas-and-experiments.md`). Punto de control: elegir de tres a cinco para ponerlas a prueba.
3. **Supuestos.** Para cada idea seleccionada, enumera los supuestos por área de riesgo (`references/assumptions.md`); únelos en una sola lista maestra.
4. **Enfocar.** Matriz de impacto x riesgo, marca los saltos de fe, ordena y agrupa lo que se puede probar en conjunto. Punto de control: cuáles se sienten más críticos.
5. **Experimentos.** Uno o dos por supuesto crítico, con criterios de éxito, esfuerzo y calendario; secuénciales por dependencia y esfuerzo.
6. **Documento del plan.**

```
Plan de discovery: <tema>, <fecha>, etapa, pregunta de discovery
Ideas exploradas | ideas seleccionadas y por qué
Supuestos críticos: # | supuesto | categoría | impacto | incertidumbre | prioridad
Experimentos: # | supuesto probado | método | criterios de éxito | esfuerzo | calendario
Detalle por experimento: hipótesis, preparación, medición, regla de decisión
Calendario: semana 1 experimentos, semana 2 experimentos, semana 3 análisis y decisión
Marco de decisión: si <experimento> tiene éxito -> <siguiente paso>; si falla -> pivotar, descartar o investigar
```

7. **Siguientes pasos** por ofrecer: redactar los requisitos (`/pm:definition`), preparar un guion de entrevista, configurar métricas, redactar historias para la versión más pequeña. Los productos nuevos dan prioridad a la deseabilidad antes que a la factibilidad; en los productos existentes se revisan primero los datos de uso. Mantén vivo el plan mientras corren los experimentos.

## Flujo 2: Lluvia de ideas (ideas o experimentos)

Identifica dos dimensiones: **ideas o experimentos**, producto **existente o nuevo**; pregunta por la que falte. Reúne el contexto (existente: producto, usuarios, área de oportunidad, restricciones, lo que ya se intentó; nuevo: concepto, objetivo, alternativa actual, etapa, supuestos más riesgosos). Ejecuta la sección correspondiente de `references/ideas-and-experiments.md`. Entrega las ideas como listas por perspectiva más una tabla de las cinco mejores que distinga victorias rápidas de apuestas estratégicas; entrega los experimentos como hipótesis (forma XYZ para productos nuevos), una tabla de experimentos y su detalle, ordenados por aprendizaje por esfuerzo. Ofrece detallar una idea, identificar sus supuestos, diseñar experimentos u ordenarla frente al backlog.

## Flujo 3: Entrevista (preparar o resumir)

Preparar: pregunta qué quieres aprender, a quién, cuánto tiempo y qué decisión. Construye el guion (`references/interviews.md`), ajusta el número de preguntas al tiempo disponible, agrega sondeos para las hipótesis por probar y señala las preguntas inductoras. Resumir: acepta una transcripción o notas en cualquier forma, extrae el perfil del participante, trabajos, flujo de trabajo actual, dolores, señales de satisfacción, citas, sorpresas, supuestos validados o no, reacciones a funcionalidades y acciones pendientes. Después ofrece compararlo con resúmenes anteriores, actualizar el registro de supuestos o derivar personas a partir de varias entrevistas.

## Flujo 4: Configurar métricas

Pregunta qué se mide, su etapa (antes del lanzamiento, nuevo, maduro), las metas actuales, las métricas existentes y las que faltan, y la herramienta de analítica. Define north star, entradas, métricas de salud y contramétricas, umbrales, especificación del tablero y ritmo de revisión (`references/discovery-metrics.md`). Ofrece consultas para las métricas, metas alineadas al marco, una línea base por cohorte o una plantilla de revisión semanal.

## Flujo 5: Triage de solicitudes

Acepta el lote (conserva las columnas), reúne contexto sobre metas y ponderación, agrupa y califica, y escribe el reporte de triage (`references/feature-requests.md`). Ofrece historias para los elementos principales, soluciones para un tema, experimentos para probar la demanda o un resumen para los interesados.

## Cómo saber que funcionó

- El usuario podría detenerse después de cualquier paso con un resultado parcial utilizable.
- Se ofrecieron puntos de control donde una decisión acota el alcance (ideas seleccionadas, supuestos críticos).
- El documento guardado termina con una regla de decisión para cada experimento, no solo con una lista.
