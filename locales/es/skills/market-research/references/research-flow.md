# Flujo de investigación

Propósito: encadenar los métodos de investigación de mercado para tres solicitudes comunes: investigación de usuarios a partir de datos, análisis competitivo y análisis de retroalimentación.
Úsalo cuando: la solicitud sea amplia ("ayúdame a entender a nuestros usuarios", "contra quién competimos", "qué nos está diciendo la gente") y necesites un orden de pasos y la forma del reporte.

## Flujo A: investigación de usuarios

Insumos, en cualquier mezcla: respuestas de encuestas, notas o transcripciones de entrevistas, tickets o solicitudes de soporte, analítica, calificaciones de satisfacción, o solo una descripción del producto (exploratorio, con todo etiquetado como hipótesis).

Pregunta: qué investigación existe y en qué formato; qué quieres entender (quiénes son los usuarios, en qué se diferencian, dónde está la fricción); qué decisiones informa (roadmap, posicionamiento, precios, onboarding).

1. **Personas**: tres o cuatro a partir de los datos (`references/user-personas.md`): trabajo, dolores, ganancias, comportamiento, una conclusión inesperada cada una; prevalencia donde los datos lo permitan. Sin datos: `references/proto-personas.md`.
2. **Segmentos**: segmentos de comportamiento (`references/user-segmentation.md`, `references/market-segments.md`): tamaño, trabajo, ajuste con el producto, disposición a pagar, interacción; encuentra el segmento de mayor valor y el de mayor crecimiento; mapea segmentos a personas.
3. **Recorrido**: del conocimiento a la expansión y la recomendación (`references/customer-journey-map.md`): puntos de contacto, emociones, dolores, momentos aha; mayores abandonos; momentos de deleite que vale la pena amplificar.
4. **Reporte**:
```
Reporte de investigación de usuarios: <producto>   Fecha   Fuentes de datos   Tamaño de la muestra
Resumen ejecutivo (3-5 oraciones)
Personas: nombre y una cita representativa; quién; trabajo; dolores; ganancias; patrón de comportamiento; prevalencia
Segmentos: | Segmento | Tamaño | Trabajo principal | Ajuste con el producto | Valor | Crecimiento |
Recorrido: | Etapa | Puntos de contacto | Emoción | Puntos de dolor | Oportunidades |
Conclusiones clave (cada una con evidencia)    Recomendaciones (ligadas a los hallazgos)
Preguntas abiertas e investigación de seguimiento sugerida
```
5. **Ofrece**: guiones de entrevista para una persona (`/pm:discovery`); sentimiento entre segmentos; una propuesta de valor para la persona principal (`/pm:strategy`); los dolores del recorrido como oportunidades de funciones (`/pm:definition`).

## Flujo B: análisis competitivo

Pregunta: producto y categoría; competidores nombrados o si hay que encontrarlos; el enfoque (funciones, posicionamiento, precios, salida al mercado); cómo se usará el análisis (estrategia, ventas, presentación, roadmap).

1. Identifica cinco competidores directos y dos o tres indirectos; anota los jugadores emergentes; usa investigación web actual.
2. Analiza cada uno: posicionamiento, fortalezas, debilidades, precios, señales de tracción, movimientos recientes, con fuentes y fechas (`references/competitor-analysis.md`).
3. Produce el reporte: panorama del mercado; tabla del panorama; matriz de funciones o necesidades; mapa de posicionamiento; oportunidades de diferenciación; amenazas; recomendaciones (redoblar la apuesta, cerrar la brecha, ignorar).
4. Ofrece: una battlecard de ventas, posicionamiento diferenciado (`/pm:strategy`), brechas de funciones para el roadmap, una rutina de monitoreo (`references/competitive-intelligence-watch.md`).

## Flujo C: análisis de retroalimentación

Acepta: hoja de cálculo o CSV con texto de retroalimentación y metadatos opcionales (fecha, segmento, calificación); texto pegado; exportaciones de herramientas de retroalimentación. Pregunta qué tipo de retroalimentación es, qué segmentos separar, qué buscas (temas, un problema específico, tendencias).

1. Califica el sentimiento, extrae temas, cuenta la frecuencia, desglosa por segmento, detecta tendencias si hay fechas (`references/sentiment-analysis.md`).
2. Reporte: sentimiento general y tendencia; tabla de temas principales; análisis a fondo de los cinco a ocho principales (qué dicen los usuarios, causa raíz, impacto, recomendación); tabla de segmentos; citas notables; tendencias en el tiempo; acciones; brechas. Si el insumo era tabular, guarda también la tabla enriquecida.
3. Ofrece: personas a partir de los patrones; triaje de los temas principales como solicitudes (`/pm:definition`); un guion de entrevista para un tema; montar un programa permanente (`references/voice-of-customer.md`).

## Combinar flujos
- Las debilidades de los competidores más los temas de retroalimentación muestran dónde un segmento está desatendido.
- El dimensionamiento (`references/tam-sam-som.md`) después de la segmentación ordena los segmentos por oportunidad.
- Una encuesta (`references/survey-design.md`) sigue a las entrevistas cuando necesitas conteos.
- Termina siempre con `references/research-synthesis.md` cuando varias fuentes alimenten un solo reporte.

## Cómo saber que funcionó
- El flujo elegido corresponde a la solicitud, y el resultado de cada paso alimenta al siguiente.
- El reporte indica las fuentes de datos, la muestra y el periodo, y termina con recomendaciones y preguntas abiertas.
- Los siguientes pasos ofrecidos nombran la skill o la referencia que los llevaría a cabo.
