# Flujo: analyze-feedback (voz del cliente y triaje de solicitudes)

Propósito: convertir retroalimentación en volumen en temas, sentimiento y patrones por segmento, y convertir un montón de solicitudes de funcionalidades en una lista priorizada y razonada.
Úsalo cuando: tienes reseñas, respuestas de encuestas o de NPS, tickets de soporte, notas de ventas o una lista de solicitudes y debes decidir qué significan y sobre qué actuar.

## Modo A: analizar retroalimentación

1. Acepta CSV o Excel (texto más fecha, segmento y calificación opcionales), texto pegado o exportaciones de herramientas. Pregunta el tipo de retroalimentación, los segmentos que hay que separar (nivel, plan, geografía) y qué buscar (temas, problemas, tendencias). (`/pm:market-research`)
2. Analiza: sentimiento por elemento (positivo, neutral, negativo); temas recurrentes agrupados y contados; desglose por segmento; tendencia en el tiempo si hay fechas. Busca la necesidad detrás de la solicitud.
3. Reporta: fecha, cantidad, fuente, periodo; distribución del sentimiento general y tendencia; tabla de temas principales (tema, menciones, sentimiento, segmentos más afectados); análisis a fondo de los 5 a 8 temas principales (qué dicen los usuarios con citas, causa raíz, impacto en retención o ingresos, recomendación); tabla por segmento (volumen, sentimiento promedio, tema principal, diferencia clave); citas notables; tendencias; conclusiones accionables; vacíos e investigación de seguimiento.
4. Reglas: el sentimiento es aproximado, así que señala el sarcasmo, el sentimiento mixto y el texto en otros idiomas; anota baja confianza en segmentos pequeños; en NPS lee por separado a los detractores (0 a 6), pasivos (7 a 8) y promotores (9 a 10); cuando la entrada fue una tabla, entrega también la tabla enriquecida con las puntuaciones de sentimiento. (`/pm:analytics` para el cálculo.)

## Modo B: triaje de solicitudes de funcionalidades

1. Acepta solicitudes en cualquier formato y conserva las columnas estructuradas (solicitante, fecha). Extrae la petición central, el contexto y la señal de frecuencia.
2. Pregunta de forma conversacional: producto y etapa, metas estratégicas, restricciones (capacidad, deuda, plazos), segmentos cuyas solicitudes pesan más.
3. Categoriza: agrupa en temas, cuenta las solicitudes únicas, califica la alineación con las metas (Alta, Media, Baja, Ninguna), identifica los segmentos que las impulsan y las señales de sentimiento (frustración, amenazas de baja). (`/pm:definition`)
4. Prioriza cada tema y sus solicitudes principales según impacto (quién y qué tan grave), alineación estratégica, esfuerzo (S, M, L, XL), riesgo de no hacerlo y señal de ingresos (negocios, retención, expansión).
5. Reporta: fecha, solicitudes analizadas, temas; tabla de temas (tema, solicitudes, petición principal, alineación, impacto, esfuerzo, prioridad); luego cuatro grupos: **Prioridad 1 actuar ahora** (con la acción recomendada: construir, prototipar o investigar), **2 planear a continuación**, **3 reunir más señal**, **4 rechazar o diferir con su razón**; solicitudes aisladas notables; patrones (patrones por segmento, brechas entre lo que piden y lo que necesitan).
6. Reglas: señala las solicitudes contradictorias ("simplificar la interfaz" contra "agregar configuración"); con más de 50 solicitudes resume primero los temas y profundiza a demanda; devuelve los datos enriquecidos si la entrada fue una tabla.

## Siguientes flujos

Historias para los elementos principales (`references/workflow-write-stories.md`), ideas de solución (`references/workflow-discover.md`), guion de entrevista para un tema (`references/workflow-research-users.md`), actualización para interesados (`/pm:stakeholders`), registrar las decisiones aceptadas y las solicitudes rechazadas (`/pm:records`).

## Cómo saber que funcionó

- Cada tema muestra su conteo, una calificación de alineación y al menos una cita, y los elementos rechazados llevan una razón.
- El informe indica tamaños de muestra y límites en lugar de afirmar patrones con pocos datos.
- Los elementos de Prioridad 1 tienen una acción recomendada con nombre, no solo una posición en la lista.
