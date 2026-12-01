# Análisis de sentimiento

Propósito: analizar grandes volúmenes de retroalimentación para encontrar segmentos, medir la satisfacción, extraer temas y ordenar las mejoras del producto por impacto.
Úsalo cuando: tengas reseñas, respuestas de encuestas, tickets de soporte, comentarios de NPS, escucha social o notas de entrevistas y necesites conclusiones estructuradas por segmento. La captación continua está en `references/voice-of-customer.md`.

## Preguntas de entrada
¿Qué tipo de retroalimentación es (NPS, reseñas, tickets, encuesta)? ¿Qué segmentos analizar por separado (nivel, plan, región)? ¿Qué buscas (temas generales, un problema específico, tendencias en el tiempo)? ¿Qué decisión sigue?

## Pasos
1. **Ingesta**: lee todas las fuentes; crea un inventario (fuente, cantidad, periodo, sesgo conocido, como que solo los usuarios enojados escriben tickets).
2. **Segmenta**: identifica al menos tres segmentos o personas a partir de la retroalimentación (o usa los existentes).
3. **Temas**: extrae los temas recurrentes; agrupa la retroalimentación relacionada; cuenta las menciones.
4. **Califica**: clasifica cada elemento como positivo, neutral o negativo; asigna una calificación por segmento de -1 a +1; agrega un indicador aproximado de probabilidad de recomendar si hay una calificación.
5. **Evalúa el impacto**: ordena por frecuencia, gravedad e impacto en el negocio (retención, ingresos, costo de soporte).
6. **Tendencia**: cuando haya fechas, compara periodos y busca cambios después de lanzamientos o incidentes.
7. **Sintetiza** en perfiles de segmento y una lista de acciones.

Mantén una hoja de reglas de codificación (definiciones de temas y casos límite) para que la calificación sea repetible; revisa a mano una muestra y reporta la muestra revisada y la tasa de desacuerdo. La calificación automática no detecta el sarcasmo, los enunciados mixtos ni la jerga del dominio.

## Resultado

**General**: conteos y proporción de positivos, neutrales y negativos; calificación promedio; tendencia (mejorando, estable, empeorando); retroalimentación analizada, fuente, periodo.

**Tabla de temas principales**: `| # | Tema | Menciones | Sentimiento | Segmentos más afectados |`

**Análisis a fondo de los temas** (los cinco a ocho principales): qué dicen los usuarios con citas representativas; causa raíz; impacto en retención, satisfacción o ingresos; recomendación.

**Por segmento**: perfil y proporción del conjunto de datos; trabajo central y resultados deseados; calificación de sentimiento y motivadores y detractores de satisfacción; principales temas positivos; principales dolores con citas y necesidades no cubiertas; ajuste producto-segmento; dos o tres mejoras de mayor impacto (victorias rápidas frente a movimientos estratégicos); priorizar o despriorizar.

**Tabla de segmentos**: `| Segmento | Volumen | Sentimiento promedio | Tema principal | Diferencia clave |`

**Además**: citas notables (atribuidas por segmento y sentimiento, no por persona); tendencias en el tiempo como datos listos para graficar; conclusiones accionables; brechas e investigación de seguimiento. Cuando el insumo era una tabla, guárdala también enriquecida con columnas de tema y calificación.

## Buenas prácticas
- Fundamenta los hallazgos en la retroalimentación real; cita las fuentes.
- Muestra las perspectivas mayoritarias y las minoritarias.
- Separa las solicitudes de funciones de los dolores fundamentales; una solicitud es una solución propuesta, el dolor detrás de ella es el hallazgo.
- Considera el contexto y las restricciones que enfrentan los usuarios.
- Señala los segmentos con muestras pequeñas o sentimiento incierto.
- Busca patrones entre segmentos y dolores universales.
- Presenta fortalezas y debilidades en equilibrio.

## Errores comunes
- Contar menciones sin ponderar la gravedad ni quién las dijo.
- Tratar los sitios de reseñas o las colas de tickets como si fueran toda la base de clientes.
- Reportar una sola calificación general que oculta las diferencias entre segmentos.
- Ignorar el silencio: los clientes que se fueron sin escribir.

## Siguientes pasos que puedes ofrecer
Personas a partir de los patrones (`references/user-personas.md`); triaje de los temas principales como solicitudes (`/pm:definition`); guion de entrevista para un tema (`/pm:discovery`).

## Cómo saber que funcionó
- Los hallazgos citan conteos y citas textuales, y el inventario del conjunto de datos indica fuentes, periodo y sesgo.
- Las calificaciones y los temas se reportan por segmento, con las muestras pequeñas señaladas.
- La lista de acciones separa las victorias rápidas de los cambios estratégicos, y las brechas están nombradas.
