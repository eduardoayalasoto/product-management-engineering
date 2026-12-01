# Flujo: plan-roadmap (roadmap de resultados y metas del equipo)

Propósito: reescribir un roadmap basado en funcionalidades como uno enfocado en resultados que explique el porqué, y derivar metas de equipo (objetivos y resultados clave) alineadas con las metas de la empresa.
Úsalo cuando: los interesados piden fechas para funcionalidades, se planea un trimestre o un año, o las metas deben conectar el trabajo con la estrategia.

## Parte 1: transformar un roadmap

1. Acepta una lista de funcionalidades, un documento Ahora/Siguiente/Después o trimestral, una exportación de hoja de cálculo o de Gantt, o una captura de pantalla. Extrae por elemento: nombre, descripción, plazo, contexto.
2. Pregunta: metas del producto o resultados clave del periodo, la audiencia (directivos, ingeniería, clientes, consejo) y el formato preferido (Ahora/Siguiente/Después, trimestral, línea de tiempo). (`/pm:definition`)
3. Transforma cada elemento: encuentra el resultado de usuario o de negocio al que sirve; escríbelo como "[Verbo] [métrica o experiencia] para [segmento]"; agrupa en una sola iniciativa las funcionalidades que sirven al mismo resultado; agrega una métrica de éxito. Forma de ejemplo: "Construir inicio de sesión único" se convierte en "Reducir la fricción de incorporación empresarial, meta: 50% menos tiempo al primer valor". Un elemento que no sirve a ningún resultado se marca para que el usuario lo justifique o lo descarte.
4. Salida: temas estratégicos (dos o tres); tabla **Ahora** (resultado, métrica de éxito, iniciativas clave, estado); **Siguiente** (agrega confianza); **Después** (agrega dependencias; menos específico, resultados sin soluciones comprometidas); notas de transformación (funcionalidad original, resultado, por qué este planteamiento); qué cambió en la narrativa. Las audiencias directivas reciben solo resultados; las de ingeniería pueden ver los entregables bajo cada resultado. Los resultados necesitan un estado de terminado claro; varias funcionalidades pueden corresponder a un mismo resultado.
5. Ofrece: alineación de metas, una presentación para interesados (`/pm:stakeholders`), riesgos de los elementos de Ahora (`/pm:risks`). Ordena por dependencia y ruta crítica con `/pm:dependencies`.

## Parte 2: metas del equipo

1. Pregunta: equipo o área, periodo (el trimestral es el estándar), los objetivos de la empresa a los que se alinean, aciertos, fallas y aprendizajes del periodo anterior, restricciones. Si no hay metas de empresa, derívalas de la estrategia o de las metas de negocio. (`/pm:definition`)
2. Produce tres conjuntos, cada uno con un objetivo más de 3 a 5 resultados clave. Los objetivos son cualitativos, inspiradores, ambiciosos y orientados a la acción. Los resultados clave son cuantitativos, con plazo, con línea base, meta y dueño; equilibra indicadores adelantados (actividad) y rezagados (resultado). Describe resultados, no productos entregados ("subir la activación 20%", no "lanzar el rediseño de la incorporación"). Máximo tres objetivos por equipo por periodo.
3. Valida cada uno: ¿movilizarías a un equipo en torno al objetivo? ¿Se puede comprobar su cumplimiento con datos, no con criterio? ¿La meta es un reto sin desmoralizar (alrededor de 70% de logro está bien calibrado)? ¿Hay de 3 a 5 resultados? ¿Se puede manipular un resultado (lanzar cinco funcionalidades premia lanzar basura)? Señala los resultados manipulables y sugiere una contramétrica.
4. Presenta: línea de alineación; por objetivo una tabla (resultado clave, línea base, meta, dueño); mapa de alineación (objetivo de la empresa, objetivo del equipo, resultados clave, impacto esperado); guía de puntuación (0.0 a 0.3 falla significativa, 0.4 a 0.6 hay avance pero se quedó corto, 0.7 a 0.9 bien calibrado, 1.0 o se logró de lleno o no fue lo bastante ambicioso); cadencia de seguimiento (semáforo semanal, revisión profunda a mitad del periodo con ajuste de metas, puntuación y reflexión al cierre del periodo).
5. Ofrece: más o menos ambición, un tablero de métricas (`references/workflow-setup-metrics.md`), una actualización para interesados que presente las metas. Registra en `/pm:records` y revisa cada semana en `/pm:cadence`.

## Cómo saber que funcionó

- Cada elemento del roadmap se lee como un resultado con una métrica, y todo elemento que no sirve a ninguno está marcado.
- Cada resultado clave tiene línea base, meta, fecha y dueño, y los manipulables tienen una contramétrica.
- Ningún equipo tiene más de tres objetivos, y el mapa de alineación nombra el objetivo de la empresa que está por encima de cada uno.
