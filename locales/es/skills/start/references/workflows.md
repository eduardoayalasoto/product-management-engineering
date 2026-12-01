# Catálogo de flujos

Propósito: un menú de flujos de punta a punta que encadenan varias skills `/pm:` en una sola corrida, con puntos de control y una salida guardada. Cada flujo tiene su propio archivo con pasos, plantillas y compuertas.
Úsalo cuando: el usuario pide una pieza completa de trabajo de producto (un ciclo de descubrimiento, un documento de requerimientos, un plan de lanzamiento) en lugar de un solo registro o ceremonia, o cuando necesitas elegir el flujo correcto.

## Catálogo

| Flujo | Qué encadena | Skills `/pm:` | Salida típica | Córrelo cuando |
|---|---|---|---|---|
| discover (`references/workflow-discover.md`) | Contexto, ideas desde tres perspectivas, supuestos, ranking de supuestos, experimentos, plan; variante solo de lluvia de ideas | discovery, definition, records | Plan de descubrimiento con experimentos y reglas de decisión | Debes decidir qué construir, descartar o probar y la demanda no está validada |
| research-users (`references/workflow-research-users.md`) | Guion de entrevista, resumen de entrevista, personas, segmentos, mapa de recorrido | discovery, market-research, records | Guion, resumen o informe de investigación | Vas a hablar con usuarios, acabas de hacerlo o tienes datos de investigación |
| analyze-feedback (`references/workflow-analyze-feedback.md`) | Sentimiento y temas en volumen; agrupación, puntuación y clasificación de solicitudes | market-research, definition, analytics | Informe de retroalimentación o de triaje con cuatro grupos de prioridad | Tienes reseñas, tickets, encuestas o listas de solicitudes |
| strategy (`references/workflow-strategy.md`) | Lienzo de nueve secciones, propuesta de valor, lienzos de modelo de negocio, escaneo del entorno | strategy, market-research, records | Documento de estrategia, lienzo o informe de escaneo | Arrancas un producto, planeas el año o cambias de rumbo |
| competitive-analysis (`references/workflow-competitive-analysis.md`) | Identificación y análisis de competidores, diferenciación, battlecard de una página | market-research, go-to-market | Análisis del panorama, battlecard | Posicionamiento, apoyo a ventas, un rival aparece una y otra vez |
| write-prd (`references/workflow-write-prd.md`) | Preguntas sobre vacíos, documento de requerimientos esbelto, red team del plan | definition, discovery, records | Documento de requerimientos, supuestos letales ordenados | Hay que acordar el alcance, o un plan necesita una segunda mirada exigente |
| write-stories (`references/workflow-write-stories.md`) | Descomposición en historias, escenarios de prueba, datos sintéticos | definition, quality-launch, analytics | Backlog, escenarios con matriz de cobertura, datos y generador | Una funcionalidad está acordada y el equipo necesita elementos del tamaño de un sprint |
| plan-roadmap (`references/workflow-plan-roadmap.md`) | De roadmap de funcionalidades a roadmap de resultados; metas de equipo con resultados clave | definition, dependencies, stakeholders | Resultados Ahora/Siguiente/Después, conjuntos de metas | Los interesados piden fechas para funcionalidades; planeas un periodo |
| sprint (`references/workflow-sprint.md`) | Planeación de capacidad, retrospectiva, notas de versión | cadence, capacity-changes, definition, quality-launch | Plan del sprint, resumen de la retro, notas de versión | El sprint empieza, termina o se entregó algo |
| plan-launch (`references/workflow-plan-launch.md`) | Cabeza de playa, perfil de cliente, estrategia; precios; ciclos de crecimiento; materiales de marketing | go-to-market, quality-launch, risks | Plan de salida al mercado, recomendación de precios, plan de crecimiento | Un lanzamiento, un cambio de precios o un estancamiento del crecimiento |
| setup-metrics (`references/workflow-setup-metrics.md`) | Juego de negocio, métrica estrella, insumos, salud, contramétricas, umbrales | measure-operate, analytics, records | Especificación del tablero de métricas | Antes o después del lanzamiento, o una métrica no se siente bien |
| analyze-data (`references/workflow-analyze-data.md`) | Redacción de consultas; análisis de cohortes; veredicto de experimentos | analytics, definition | Consulta, informe de cohortes, decisión de lanzar/extender/detener | Tienes datos de uso o resultados de experimentos |
| stakeholder-map (`references/workflow-stakeholder-map.md`) | Identificación de interesados, matriz, plan de comunicación; notas de reunión | stakeholders, records, cadence | Mapa y plan; minutas con decisiones y acciones | Arranca una iniciativa o cambia de fase; una reunión necesita minuta |
| pre-mortem (`references/workflow-pre-mortem.md`) | Causas de falla, clasificación de tigres, entradas al registro, lista de seguir o no seguir | risks, dependencies, quality-launch | Informe de pre-mortem y lista de verificación | El plan está al 80% o justo antes del lanzamiento |
| pm-loop (`references/workflow-pm-loop.md`) | Meta, compuerta del plan, pasos de ejecución acotados con evidencia, cierre verificado | project-management, risks, records | Un ciclo de entrega cerrado o detenido con honestidad, con evidencia | Tienes una meta de entrega en lugar de una pregunta |
| project-health (`references/workflow-project-health.md`) | Evidencia de cronograma, presupuesto, alcance, calidad y riesgo; estatus reportado frente a estatus con evidencia; decisiones con fecha | project-management, budget, risks, stakeholders | Calificación de salud y un reporte ejecutivo corto | Un estatus se ve más verde que la evidencia, o antes de una reunión de comité directivo |
| grill-pm (`references/workflow-grill-pm.md`) | Una decisión a la vez con una respuesta recomendada hasta fijar resultado, medidas, responsables, riesgo y límites | project-management, risks | Un plan de entrega fijo, listo para ejecutarse | Un plan o una meta es difusa |
| sprint-health (`references/workflow-sprint-health.md`) | Registros, calificación del sprint, pronóstico, seguimiento de la retro, una a tres acciones | scrum, cadence, analytics | Nota de salud del sprint con acciones | Un sprint acaba de cerrar o la entrega se siente impredecible |

Para delegar cualquier paso a otra persona o a un agente de IA: ver `/pm:delegation`. Para configurar primero el perfil del proyecto: `/pm:profile-setup`.

## Cómo corre cada flujo

1. **Resuelve el perfil y lee los registros** como en `/pm:start`. Donde el perfil y un flujo difieran, gana el perfil (voz, rutas, límites).
2. **Pregunta lo mínimo.** Haz primero la pregunta más crítica, acepta archivos y texto pegado, responde lo que la investigación pueda responder en lugar de preguntarlo y marca los vacíos como supuestos o `[pendiente: confirmar con <rol>]`.
3. **Respeta los puntos de control.** Donde un flujo tenga uno, detente y deja que el usuario elija; registra la elección.
4. **Cita las fuentes.** Las cifras y los datos externos llevan fuente y fecha; los niveles de evidencia siguen `/pm:records`.
5. **Guarda en el documento vivo** que nombra el perfil; no crees un archivo nuevo por cada pedido. Todo sigue como borrador: nada se envía, se publica ni se crea en herramientas compartidas sin aprobación.
6. **Ofrece los siguientes pasos** de la sección Siguiente del flujo; encadena flujos solo si el usuario está de acuerdo.
7. **Propaga:** si un flujo cambia un plan, un registro o una decisión, actualiza las piezas derivadas (`/pm:records`).

## Flujos de origen que no se incluyen

Los flujos ajenos a la gestión de producto (redacción de contratos y políticas, corrección de textos, documentos de carrera) quedan fuera de alcance, igual que los flujos de auditoría de código que pertenecen a las herramientas de ingeniería.

## Cómo saber que funcionó

- Se orienta al usuario hacia un flujo (o una cadena corta) con una razón, y el archivo del flujo se abre antes de empezar el trabajo.
- La salida llega al documento vivo del perfil, en borrador, con fuentes y marcas de pendiente en lugar de datos inventados.
- Se cumplen las verificaciones propias de cada flujo, en su archivo, antes de dar el resultado por terminado.
