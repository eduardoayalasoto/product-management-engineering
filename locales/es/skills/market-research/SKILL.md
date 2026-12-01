---
name: market-research
description: "Úsala cuando necesites evidencia sobre el mercado o los clientes: analizar competidores y sustitutos, definir segmentos de mercado o de usuarios, construir personas (o proto-personas antes de tener datos), mapear un recorrido del cliente, dimensionar un mercado (TAM, SAM, SOM), analizar retroalimentación y sentimiento, diseñar una encuesta, sintetizar investigación, organizar la voz del cliente o montar una vigilancia de inteligencia competitiva. Dirige hacia el método correcto, exige fuentes y etiquetado honesto de los supuestos, y produce reportes de investigación que alimentan la estrategia y el discovery."
---

# Investigación de mercado

La investigación de mercado convierte señales en bruto (páginas de competidores, entrevistas, encuestas, tickets, reseñas, datos de uso) en decisiones. Esta skill elige el método, mantiene honesta la evidencia (cada cifra con fuente y fecha, cada conjetura etiquetada) y produce un reporte sobre el que quien decide pueda actuar.

## Principios

1. **Parte de la decisión.** Escribe qué va a informar la investigación (roadmap, posicionamiento, precios, onboarding, entrada a un mercado) antes de recopilar nada.
2. **Los segmentos se definen por comportamiento y necesidades**, no solo por demografía: jobs to be done (trabajos por resolver), motivaciones, dolores, resultados deseados.
3. **Cita la fuente y la fecha de cada afirmación.** Donde no exista fuente escribe "no se encontró fuente", nunca una estimación.
4. **Etiqueta la solidez de la evidencia**: observada (datos o citas directas), inferida o supuesta. Las conjeturas sin etiquetar parecen hallazgos.
5. **Triangula.** Dos fuentes o métodos independientes para cualquier cosa que impulse una decisión importante; el dimensionamiento siempre de arriba hacia abajo y de abajo hacia arriba.
6. **Calidad sobre volumen.** Una pregunta bien elegida a las personas correctas vale más que una encuesta grande a las equivocadas.
7. **Reporta las brechas.** El tamaño de la muestra, la cobertura y la no respuesta van junto a los resultados; termina con lo que los datos no respondieron.
8. **Las páginas de los propios competidores muestran posicionamiento, no entrega.** Agrega sustitutos (hoja de cálculo, agencia, solución manual, no hacer nada) a toda vista competitiva.

## Enrutador

| Si necesitas... | Abre |
|---|---|
| Panorama, posicionamiento y diferenciación frente a competidores | `references/competitor-analysis.md` |
| Monitoreo continuo de competidores y del mercado | `references/competitive-intelligence-watch.md` |
| Grupos de clientes para un mercado o una nueva audiencia | `references/market-segments.md` |
| Segmentos de comportamiento a partir de retroalimentación, tickets o uso | `references/user-segmentation.md` |
| Personas a partir de datos reales de investigación | `references/user-personas.md` |
| Personas antes de que exista cualquier dato | `references/proto-personas.md` |
| Experiencia de punta a punta, fricción y momentos críticos | `references/customer-journey-map.md` |
| Tamaño de mercado y la participación que realmente puedes ganar | `references/tam-sam-som.md` |
| Temas y sentimiento en reseñas, encuestas, tickets | `references/sentiment-analysis.md` |
| Una encuesta en la que se pueda confiar | `references/survey-design.md` |
| Convertir notas y datos en conclusiones y un reporte | `references/research-synthesis.md` |
| Un sistema permanente de retroalimentación de clientes | `references/voice-of-customer.md` |
| Qué métodos encadenar para una solicitud amplia | `references/research-flow.md` |
| Una comparación profunda y calificada con los rivales, y qué entregar | `references/competitive-teardown.md`, `references/teardown-deliverables.md` |
| Probar un diseño con personas que realizan tareas reales | `references/usability-testing.md` |
| Un plan de estudio, tamaño de muestra o estándar de calidad para personas y recorridos | `references/research-plan.md` |
| Digerir artículos, papers o reportes y sus citas | `references/research-summaries.md` |

## Método de trabajo

1. **Enmarca**: decisión, audiencia del reporte, datos disponibles (formato, volumen, periodo), segmentos o periodos por comparar, fecha límite.
2. **Inventaría los insumos**: exportaciones de encuestas, notas de entrevistas, tickets, reseñas, analítica, material de competidores. Anota las brechas y el sesgo de cada uno.
3. **Ejecuta el método más ligero que responda la pregunta**; encadena métodos cuando la solicitud sea amplia (ver `references/research-flow.md`).
4. **Fundamenta cada hallazgo** en una cita, un conteo o una fuente; mantén visibles las posturas minoritarias.
5. **Reporta**: resumen ejecutivo, hallazgos con evidencia, implicaciones, recomendaciones, preguntas abiertas. Guarda en markdown; guarda los datos enriquecidos (por ejemplo, las calificaciones de sentimiento) como una tabla cuando el insumo era tabular.
6. **Traspasa** (abajo).

## Convenciones de salida
- Encabezado: fecha, fuentes de datos, tamaño de la muestra, periodo, estado de la evidencia.
- Tablas para segmentos, competidores, temas y recorridos; citas directas para dar color, atribuidas por segmento y no por persona.
- Nunca nombres a clientes ni a personal en lo individual; usa roles, segmentos o códigos anonimizados.

## Traspasos

| La investigación lleva a | Usa |
|---|---|
| Posicionamiento, propuesta de valor, precios, modelo de negocio | `/pm:strategy` |
| Validación del problema, entrevistas, experimentos | `/pm:discovery` |
| Requisitos, objetivos, roadmap | `/pm:definition` |
| Mensajes de lanzamiento y canales | `/pm:go-to-market` |
| Métricas, cohortes, tableros | `/pm:analytics` |
| Patrocinadores y cuentas clave | `/pm:stakeholders` |
| Registro de decisiones y supuestos | `/pm:records` |

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/competitor-analysis.md` | Mapees competidores, sustitutos y diferenciación |
| `references/competitive-intelligence-watch.md` | Montes y ejecutes una rutina de monitoreo |
| `references/market-segments.md` | Definas de tres a cinco segmentos de mercado |
| `references/user-segmentation.md` | Agrupes usuarios por comportamiento y necesidades |
| `references/user-personas.md` | Construyas personas respaldadas por investigación |
| `references/proto-personas.md` | Redactes personas como hipótesis por validar |
| `references/customer-journey-map.md` | Mapees etapas, emociones, dolores y oportunidades |
| `references/tam-sam-som.md` | Estimes el tamaño de mercado con dos métodos |
| `references/sentiment-analysis.md` | Califiques y organices por temas la retroalimentación por segmento |
| `references/survey-design.md` | Planees, escribas, pilotees y analices una encuesta |
| `references/research-synthesis.md` | Pases de notas en bruto a conclusiones y reportes |
| `references/voice-of-customer.md` | Operes un programa continuo de retroalimentación |
| `references/research-flow.md` | Encadenes métodos para investigación de usuarios, análisis competitivo o análisis de retroalimentación |
| `references/competitive-teardown.md` | Hagas un desarmado calificado y basado en evidencia de dos a cuatro competidores en doce dimensiones |
| `references/teardown-deliverables.md` | Necesites plantillas de matriz de funcionalidades, tarjeta de batalla, registro de ganados y perdidos, mapa de posicionamiento, plan de acción y presentación corta |
| `references/usability-testing.md` | Planees, ejecutes, analices y reportes pruebas en las que las personas intentan tareas reales |
| `references/research-plan.md` | Escribas un plan de investigación, elijas método y muestra y apliques estándares de calidad a personas, recorridos y síntesis |
| `references/research-summaries.md` | Resumas fuentes proporcionadas, las compares y listes sus citas sin inventar detalles |
| `references/scripts.md` | Ejecutes la matriz ponderada, el listador de citas o el dimensionador de arquetipos |

## Cómo saber que funcionó

- El reporte abre con la decisión que informa, y cada hallazgo cita una fuente, un conteo o una cita textual.
- Los supuestos y las brechas están etiquetados, y la muestra, el periodo y la cobertura aparecen junto a los resultados.
- Los segmentos o personas se distinguen por trabajo y dolor y no por una etiqueta demográfica, y los sustitutos aparecen en las vistas competitivas.
- El reporte termina con recomendaciones ligadas a los hallazgos y preguntas abiertas para investigación de seguimiento.
