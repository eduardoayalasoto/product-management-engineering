# Pruebas de usabilidad

Propósito: planear, ejecutar y reportar pruebas en las que las personas intentan tareas reales con un diseño, para descubrir qué las bloquea y qué tan grave es.
Úsalas cuando: un prototipo o un flujo en producción necesite revisarse antes o después de un lanzamiento, o debas elegir entre dos diseños. Las entrevistas sobre necesidades pertenecen a `/pm:discovery`; la revisión calificada de diseño de una pantalla terminada pertenece a `/pm:ui-design`.

## 1. Elige el método

| Método | Cuándo | Participantes | Tiempo por persona | Resultado |
|---|---|---|---|---|
| Remoto moderado | Conocimiento profundo, flujos complejos | 5-8 | 45-60 min | Cualitativo rico |
| Remoto sin moderador | Revisiones rápidas de tareas simples | 10-20 | 15-20 min | Tasas y grabaciones |
| Presencial | Productos físicos, el contexto importa | 5-10 | 60-90 min | Cualitativo muy rico |
| Prueba rápida en la calle | Retroalimentación veloz sobre una idea | 3-5 | 5-10 min | Impresiones rápidas |
| Prueba dividida | Comparar dos diseños en producción | 100+ | Varía | Estadísticas (`/pm:analytics`) |

**Cuántos:** cinco personas encuentran cerca de tres cuartas partes de los problemas; usa cinco para encontrar los problemas grandes, unas tres para confirmar una corrección, de ocho a diez por diseño para una comparación y veinte o más para afirmaciones cuantitativas. Haz varias rondas pequeñas en lugar de una grande.

## 2. Planea

Convierte metas vagas en preguntas comprobables: "¿es fácil?" se vuelve "¿pueden terminar la compra en menos de tres minutos?"; "¿les gusta?" se vuelve "¿cuál de los dos diseños eligen para esta tarea?"; "¿tiene sentido?" se vuelve "¿pueden encontrar la configuración sin pistas?".

**Plan de prueba:** proyecto y fecha; preguntas de investigación (tres como máximo); quiénes (el tipo de usuario, cuántos, cómo se reclutan, agradecimiento); método y duración de la sesión; tareas con criterios de éxito; objetivos (tasa de finalización, tiempo en la tarea, tasa de errores, satisfacción); calendario del piloto, las sesiones, el análisis y el reporte.

**Primero un piloto:** haz una o dos sesiones con colegas. Verifica que las tareas se entiendan sin ayuda, que la sesión quepa en su horario, que la grabación capture pantalla y voz y que las preguntas tengan sentido.

**Consentimiento y datos:** obtén consentimiento para participar y para grabar, guarda las grabaciones de forma segura y sigue las reglas de retención (`/pm:legal-privacy`).

## 3. Diseña las tareas

Fórmula: **escenario, meta, criterio de éxito.** Ejemplo: "Estás planeando un viaje para el mes que viene. Reserva un hotel por tres noches dentro de tu presupuesto. Terminas cuando veas la página de confirmación."

| Tarea deficiente | Por qué | Mejor |
|---|---|---|
| "Encuentra la configuración" | Guía a la persona | "Cambia tus preferencias de notificaciones" |
| "Usa el tablero" | Vaga | "Averigua cuántas ventas hiciste el mes pasado" |
| "Haz clic en el botón azul" | Prescribe | "Envía tu pedido" |
| "¿Te gusta esto?" | Opinión | "Califica qué tan fácil fue, de 1 a 5" |

Orden: calentamiento (fácil), flujo central, flujo secundario, caso límite (por ejemplo, un pago fallido), exploración libre. Tipos: exploración (primeras impresiones), específica (función central), comparación (qué menú usarías), estrés (qué pasa si falla).

## 4. Modera

- **Pensar en voz alta:** "Mientras trabajas, por favor di qué estás mirando, qué piensas y qué intentas hacer. Estamos probando el diseño, no a ti." Indicaciones cuando haya silencio: qué estás pensando, qué esperas que pase, qué estás buscando, cuéntame más.
- **Situaciones:** si pide ayuda, "¿qué harías si yo no estuviera aquí?"; si se atora, "¿qué opciones tienes?" y espera unos 30 segundos antes de dar cualquier pista; si se disculpa, "lo estás haciendo bien, el diseño es el que está a prueba"; si se sale de la tarea, "interesante, regresemos a la tarea"; si critica, "cuéntame más" sin defender.
- **Redacción neutral:** pregunta "¿cómo te fue?" y no "¿fue confuso?"; "¿qué crees que deberías hacer?" y no "la búsqueda está aquí"; "¿qué pasó ahí?" y no "¿notaste la ayuda emergente?".
- **Después de cada tarea:** qué tan difícil fue (1-5), qué, si algo, fue confuso, qué cambiarías. **Al final:** qué te llamó la atención, la mejor y la peor parte, si lo usarías y por qué.

## 5. Analiza

**Severidad:** 4 crítico (impide la tarea), 3 mayor (dificultad seria, casi abandona), 2 menor (duda, se recupera solo), 1 cosmético (se nota, sin efecto). **Prioridad = frecuencia x severidad**, donde la frecuencia es el número de participantes afectados sobre el total de participantes.

Señales: finalización por debajo de 80 %, tiempo de más del doble del esperado, tasa de errores por encima de 20 %, satisfacción por debajo de 3 de 5; la misma confusión en tres o más personas; soluciones alternativas; peticiones hechas a mitad de la tarea. Objetivos comunes: finalización por encima de 80 %, tiempo dentro del doble del esperado, errores por debajo de 15 %, satisfacción de la tarea por encima de 4 de 5, una puntuación de un cuestionario estándar de usabilidad por encima de 68.

**Registro de problema:** id, severidad, frecuencia, tarea, momento en la sesión, qué pasó (factual), cita, hipótesis de por qué, recomendación, quién resulta afectado.

## 6. Reporta

Resumen: quiénes participaron y cómo, las tareas, tres hallazgos clave con su impacto, resultados frente a los objetivos, tres recomendaciones principales. Por hallazgo: título, severidad, frecuencia, tareas afectadas, qué pasó, evidencia (ids de participantes y citas, minuto en la grabación), impacto, recomendación. Por tarea: finalización, tiempo, errores, satisfacción frente al objetivo.

## 7. Lista de verificación de la sesión

Antes: plan final, tareas piloteadas, grabación probada, formato de consentimiento listo, prototipo accesible, plantilla de notas lista. Durante: consentimiento, pensar en voz alta explicado, grabación activada, una tarea a la vez, calificaciones después de cada una, cierre con comentarios, agradecimiento. Después: notas organizadas, grabación guardada, primeras impresiones escritas, problemas registrados.

## Cómo saber que funcionó

- Cada tarea es un escenario con un criterio de éxito, fue piloteada y no contiene ninguna instrucción que nombre el control por usar.
- Cada hallazgo lleva una severidad, un conteo de participantes y evidencia.
- El reporte presenta los resultados frente a los objetivos fijados en el plan y termina en recomendaciones priorizadas.
