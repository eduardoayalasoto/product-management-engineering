# Plan de investigación, elección de método y estándares de calidad

Propósito: escribir un plan de investigación que ate un estudio a una decisión, elegir el método y la muestra, y revisar personas, mapas de recorrido y síntesis contra estándares mínimos de calidad.
Úsalo cuando: inicies cualquier estudio de investigación de usuarios, o revises trabajo de personas, recorridos o síntesis antes de usarlo para decidir. Guías de método: `references/user-personas.md`, `references/customer-journey-map.md`, `references/research-synthesis.md`, `references/usability-testing.md`.

## 1. Elige el método a partir de la pregunta

| Pregunta | Método | Muestra típica |
|---|---|---|
| ¿Qué hace la gente? | Datos de uso, observación | 100 o más eventos |
| ¿Por qué lo hace? | Entrevistas | 8-15 personas |
| ¿Qué tan bien puede hacerlo? | Prueba de usabilidad | 5-8 personas |
| ¿Qué prefiere? | Encuesta o prueba dividida | 50 o más |
| ¿Qué siente a lo largo del tiempo? | Estudio de diario, entrevistas | 10-15 personas |

Familias: exploratoria (entrevistas, visitas contextuales) para conocer el espacio del problema; evaluativa (pruebas de usabilidad, pruebas divididas) para revisar soluciones; generativa (estudios de diario, clasificación de tarjetas) para encontrar nuevas oportunidades; cuantitativa (encuestas, datos de uso) para dimensionar y probar.

## 2. El plan

| Sección | Contenido |
|---|---|
| Estudio | Nombre, rol del investigador, interesados, estatus (planeación, en campo, análisis, terminado), fechas |
| Preguntas de investigación | Tres a cinco, específicas y respondibles; la primera la más importante; lo que ya sabemos; lo que no sabemos; qué decisión alimenta la respuesta |
| Método | Cuál, por qué se ajusta a las preguntas, moderado o no, remoto o presencial, duración de la sesión, herramientas |
| Participantes | Tipo de usuario, rol, experiencia, tamaño de la organización, región; preguntas de filtro que verifican esto y agregan diversidad; exclusiones (por ejemplo, personal propio, personas que participaron en un estudio en los últimos seis meses); tamaño de la muestra con su razón |
| Reclutamiento | Canal, cantidad objetivo, cronograma, agradecimiento (monto, forma, cuándo se paga) para cada canal |
| Guía | Introducción (5 min: el propósito es aprender, consentimiento, grabación), calentamiento (5 min), tareas o preguntas centrales (30-40 min, cada una con su indicación y preguntas de seguimiento), cierre (5 min) |
| Análisis | Recolección de datos (grabaciones almacenadas de forma segura, notas etiquetadas por pregunta); método (agrupación en temas, tasa de éxito de tareas, severidad, plan estadístico); pasos de síntesis |
| Cronograma | Planeación, reclutamiento, trabajo de campo, análisis, reporte, con semanas |
| Entregables | Reporte de hallazgos con evidencia y recomendaciones, presentación corta, clips destacados, recomendaciones priorizadas, archivo de datos en bruto bajo la regla de retención |

Acuerda con los interesados antes del trabajo de campo: comparte el plan, invítalos a observar sesiones, fija expectativas sobre tiempos y entregables, y define cómo se actuará sobre los hallazgos.

## 3. Codificar y priorizar hallazgos

Etiqueta cada dato: meta, dolor, comportamiento, contexto, cita. Agrupa patrones similares, cuenta el tamaño de los segmentos y extrae por tema: el hallazgo, la evidencia que lo respalda, la frecuencia (X de Y participantes), el impacto en el negocio, la recomendación. Un patrón necesita tres o más datos.

Califica las oportunidades de 1 a 5 en frecuencia, severidad, amplitud y capacidad de resolverse. Para las oportunidades del recorrido, la regla corta es prioridad = frecuencia x severidad x capacidad de resolverse.

| Grupo | Usuarios | Proporción | Veredicto |
|---|---|---|---|
| Grande, necesidad clara | 18 | 36 % | Persona principal |
| Grande, necesidad distinta | 15 | 30 % | Persona principal |
| Más pequeño | 12 | 24 % | Persona secundaria |
| Diminuto | 5 | 10 % | Considera fusionarlo |

## 4. Estándares de calidad

**Persona**
- Basada en al menos 20 usuarios de al menos dos fuentes de datos (una medida, una conversacional); 5-10 usuarios es solo exploratorio, 11-30 orientativo, más de 30 confiable.
- Metas específicas y utilizables; frustraciones con cuántas personas planteó cada una; implicaciones de diseño sobre las que alguien pueda actuar; confianza declarada.
- Valida mostrándola a tres a cinco usuarios reales ("¿esto suena como tú?") y contrastándola con datos de soporte y de uso.
- Señales de alerta: una persona "para todos" (divídela); contradicciones forzadas en una historia (reagrupa); sin frustraciones (edulcorada: profundiza); supuestos etiquetados como datos; una sola fuente de datos.
- Antipatrones: **elástica** (se estira para justificar cualquier decisión), **demográfica** (edad y empleo pero sin comportamiento), **usuario ideal** (quien desearías que lo usara), **comité** (mezcla de todas las opiniones), **rancia** (nunca se actualiza).

**Mapa de recorrido**
- Alcance fijado primero: persona, meta, disparador que lo inicia, éxito que lo termina, lapso de tiempo.
- Construido con datos reales, no con supuestos; cada capa llena para cada etapa (acciones, puntos de contacto, emociones en escala de 1 a 5, dolores, oportunidades); oportunidades priorizadas.
- Fuentes: entrevistas ("llévame paso a paso"), grabaciones, embudos de uso y abandonos, tickets de soporte.

**Prueba de usabilidad:** preguntas comprobables, escenarios realistas, cinco o más personas por diseño, objetivos fijados, severidad en cada hallazgo (`references/usability-testing.md`).

**Síntesis:** datos codificados del mismo modo de principio a fin, patrones de tres o más datos, evidencia junto a cada hallazgo, recomendaciones sobre las que alguien pueda actuar, prioridades justificadas.

## 5. Guía de tiempos

| Esfuerzo de persona | Tiempo | Personas | Resultado |
|---|---|---|---|
| Rápido | Cerca de 1 semana | 1 | Orientativo |
| Estándar | 2-4 semanas | 2 | Uso en producción |
| Integral | 6-8 semanas | 3 o más | Estratégico |

## Cómo saber que funcionó

- El plan nombra la decisión que alimenta el estudio y las preguntas pueden responderse con el método elegido.
- Cada persona o patrón muestra su tamaño de muestra, fuentes y confianza.
- Los hallazgos se priorizan con calificaciones declaradas, no según quién argumentó más tiempo.
