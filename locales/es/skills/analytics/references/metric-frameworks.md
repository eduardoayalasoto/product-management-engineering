# Marcos de métricas por etapa y pregunta

Propósito: elegir un marco de medición (etapas del embudo, medidas de experiencia, un árbol de north star), fijar indicadores adecuados a la etapa, definir la adopción de funcionalidades y leer curvas de retención.
Úsalo cuando: empiezas a instrumentar, eliges qué poner arriba en un dashboard o evalúas la aceptación de una funcionalidad nueva. La disposición del dashboard y las reglas de alerta están en `references/metrics-dashboard.md`; el método de la métrica única de valor está en `/pm:go-to-market`.

## 1. Elige un marco

| Situación | Usa |
|---|---|
| Crecimiento temprano, cuellos de botella en el recorrido | Embudo de cinco etapas (adquirir, activar, retener, ganar, referir) |
| Alineación de toda la empresa en torno al valor | Una métrica north star con sus entradas |
| Experiencia y calidad de un flujo | Cinco medidas de experiencia (abajo) |
| Madurez mixta | North star arriba, etapas del embudo como capas operativas |

**Embudo de cinco etapas**

| Etapa | Pregunta | Medidas de ejemplo |
|---|---|---|
| Adquirir | Cómo lo encuentra la gente | Registros, costo de adquisición, conversión por canal |
| Activar | Cuándo obtienen valor por primera vez | Tasa de activación, tiempo al primer valor |
| Retener | Regresan | Retención al día 7 o a la semana 4, usuarios retenidos móviles |
| Ganar | Pagan | Conversión a pago, ingresos por usuario, expansión |
| Referir | Traen a otros | Tasa de referidos, conversión de invitaciones, factor viral |

Ciclo de análisis: mapea la conversión en cada etapa, encuentra la caída mayor, averigua por qué con conversaciones, plantea la hipótesis de una corrección, pruébala. Las referencias aproximadas varían mucho según el producto y la audiencia; usa tu propio historial y tus cohortes como referencia, no una tabla genérica.

**Cinco medidas de experiencia (y metas, señales, métricas)**

| Medida | Significado | Señales de ejemplo |
|---|---|---|
| Felicidad | Satisfacción | Puntajes de satisfacción o de recomendación |
| Interacción | Profundidad de uso | Acciones por sesión, frecuencia |
| Adopción | Comportamiento nuevo | Registros, activación de funcionalidades |
| Retención | Uso continuado | Retención al día 7 y al día 30, abandono |
| Éxito en la tarea | Eficiencia y eficacia | Tasa de finalización, tiempo en la tarea, tasa de errores |

Proceso por meta: enuncia el comportamiento del usuario que muestra el éxito, la señal en los datos y luego la métrica con una meta. Ejemplo: meta «completar compras más rápido»; señal «menos tiempo en el pago, menos abandonos»; métricas: mediana del tiempo de pago, tasa de finalización, tasa de errores.

**Criterios de la north star:** mide el valor entregado, anticipa el éxito del negocio, el equipo puede influir en ella, se puede medir con una cadencia regular. Debajo de ella da seguimiento a amplitud (cuántos), profundidad (qué tanto interactúan) y frecuencia (con qué regularidad). Ejemplos de forma: equipos activos por semana que completan el flujo central; transacciones exitosas por comprador activo; horas de uso calificado.

## 2. Indicadores por etapa

| Etapa del producto | Foco |
|---|---|
| Antes del ajuste | Tasa de activación, retención de la semana 1, tiempo al primer valor, señal de las entrevistas problema-solución |
| Crecimiento | Conversión del embudo por etapa, usuarios retenidos mensuales, adopción de funcionalidades en cohortes nuevas, indicadores indirectos de expansión |
| Madurez | Profundidad de retención, proporción de usuarios intensivos y profundidad de uso, indicadores de riesgo de abandono por segmento, confiabilidad y reducción de contactos a soporte |

## 3. Adopción de funcionalidades

| Medida | Definición |
|---|---|
| Adopción de primer uso | Usuarios que la usaron al menos una vez entre los usuarios elegibles |
| Adopción repetida | Usuarios con 2 o más usos entre los usuarios con un primer uso |
| Adopción sostenida | Usuarios activos en ella en 3 de las últimas 4 semanas |
| Tiempo a la adopción | Mediana de días desde que son elegibles hasta el primer uso |
| Profundidad | Proporción de la capacidad de la funcionalidad que se usa |
| Satisfacción | Calificación o puntaje de recomendación específico de la funcionalidad |

Cadencia: semana 1 adopción y activación; semana 4 retención y profundidad; semana 8 satisfacción e impacto en el negocio. Metas aproximadas para una funcionalidad saludable: entre un tercio y la mitad de los usuarios elegibles la prueban en 30 días, la mayoría de quienes la adoptan completan la acción central, y la mayoría de los usuarios que la adoptan siguen activos a los 30 días; calibra según tu producto.

## 4. Leer las curvas de retención

| Forma | Significado probable |
|---|---|
| Caída brusca al inicio, meseta baja | Desajuste en la incorporación o un primer valor débil |
| Caída moderada, meseta estable | Un núcleo sano con abandono predecible |
| Se aplana en un nivel bajo | Producto de uso ocasional; revisa la métrica de valor |
| Las cohortes más nuevas están más altas | Los cambios de incorporación o de posicionamiento están funcionando |

Compara curvas entre cohortes, nunca una sola foto fija («la retención a 30 días es de 20%»). El ayudante `scripts/metrics_calc.py` construye las tablas a partir de un archivo de eventos (`references/scripts.md`).

## 5. Capas del dashboard

Capa ejecutiva: de cinco a siete medidas direccionales. Salud del producto: adquisición, activación, retención, interacción. Capa de funcionalidad: adopción, profundidad, uso repetido, vínculo con el resultado. Empareja cada una con una meta, un umbral, un solo responsable y una regla de decisión («si está por debajo de X, haz Y»); anota los lanzamientos en las gráficas; muestra las definiciones junto a las gráficas; usa la misma ventana cada vez; agrega una nota breve de «qué cambió».

## 6. Antipatrones

| Antipatrón | Corrección |
|---|---|
| Totales de vanidad sin contexto de activación | Empareja la adquisición con la activación y la retención |
| Retención de un solo punto | Compara curvas de cohortes |
| 30 medidas en una pantalla | Limita por capa |
| Sin regla de decisión | Meta, umbral, responsable y acción para cada una |
| Promedios mezclados entre segmentos | Segmenta por cohorte, plan, canal, región |
| Ignorar la estacionalidad | Compara con el mismo periodo de hace un año |

## Cómo saber que funcionó

- El marco elegido corresponde a la etapa y a la pregunta, y cada indicador tiene un responsable y una regla de decisión.
- La retención se muestra como curvas de cohortes, con las cohortes pequeñas marcadas.
- Una funcionalidad nueva tiene definidas la adopción de primer uso, repetida y sostenida antes del lanzamiento.
