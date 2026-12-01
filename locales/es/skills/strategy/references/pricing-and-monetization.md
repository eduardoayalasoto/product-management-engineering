# Precios y monetización

Propósito: elegir cómo gana dinero un producto, diseñar la estructura de precios, estimar la disposición a pagar y planear experimentos de precios.
Úsalo cuando: explores modelos de ingresos, definas o cambies precios, compares enfoques gratuitos frente a de pago o prepares una migración para clientes existentes.

## 1. Estrategias de monetización (haz una lluvia de ideas de tres a cinco distintas)

Para cada estrategia registra:
1. **Nombre y descripción**: quién paga y qué obtiene.
2. **Cómo funciona**: mecánica de ingresos, intercambio de valor, frecuencia y monto del pago, mecanismos de retención.
3. **Ajuste con la audiencia**: por qué resuena, qué necesidades cubre, tamaño abordable.
4. **Economía unitaria**: costo de adquisición estimado, valor del tiempo de vida, plazo de punto de equilibrio, margen bruto objetivo (todo etiquetado como estimación).
5. **Riesgos**: adopción, sensibilidad al precio o a las funciones, vulnerabilidad competitiva, rotación, complejidad de implementación.
6. **Posición competitiva**: cómo monetizan otros, qué diferencia, barreras de cambio, defensa ante recortes de precio.
7. **Experimento de validación**: prueba barata (encuesta, página de aterrizaje, piloto, nivel gratuito, lista de espera), métrica de éxito y criterio de decisión, calendario y recursos.

| Modelo | Cómo | Encaja con | Riesgo típico | Prueba |
|---|---|---|---|---|
| Base gratuita más premium de pago | Lo esencial gratis, lo avanzado restringido | Productos de alto volumen y poco contacto | Baja conversión (a menudo unos cuantos por ciento); el valor de la mejora debe ser claro | Lanzar un nivel gratuito, medir la conversión y los comentarios sobre la mejora |
| Suscripción | Acceso y actualizaciones recurrentes | Valor continuo | Rotación; canibalización entre anual y mensual | Ofrecerla a usuarios beta, medir rotación y satisfacción |
| Por uso | Se paga por volumen | Plataformas, APIs, necesidades variables | Ingresos impredecibles; ansiedad del cliente por el costo | Medir el uso, piloto con 5-10 clientes, modelar ingresos |
| Por asiento | Precio por usuario o equipo | Adopción por equipos y organizaciones | Complejidad de ventas, contratos largos | 5-10 entrevistas, validar el precio por asiento, definir el soporte |
| Compra única | Licencia única por adelantado | Herramientas de nicho, plantillas | Ingresos concentrados en el lanzamiento; sin ingresos recurrentes | Lanzamiento limitado, medir conversión y satisfacción |
| Comisión de marketplace | Parte de las transacciones | Plataformas que unen oferta y demanda | Arranque en frío de liquidez; confianza | MVP con pocos vendedores, periodo gratuito para atraer oferta |
| Publicidad o patrocinio | Anuncios o alianzas | Productos de consumo de alto tráfico | Deterioro de la experiencia; concentración de anunciantes | Prueba en un segmento pequeño, medir interacción e ingresos |

**Prioriza** por ajuste estratégico (ingresos, crecimiento, rentabilidad), facilidad de implementación, potencial de validación de mercado y ventaja competitiva. Recomienda una o dos para probar primero, con un roadmap de pruebas y criterios de éxito. La mayoría de los productos terminan siendo híbridos.

**Considera:** los ingresos necesarios y para cuándo; si los precios deben sostener el crecimiento; si los clientes están listos para pagar y por qué; cómo responderán los competidores; el margen bruto requerido.

## 2. Estrategia de precios

Pasos:
1. **Entiende el valor entregado**: propuesta central; la alternativa del cliente y su costo; resultados cuantificables (tiempo ahorrado, ingresos ganados, costo reducido); disposición a pagar implícita.
2. **Evalúa los modelos**: tarifa fija (simple, predecible); por asiento (colaboración); por uso (infraestructura, APIs); por niveles (segmentos distintos); base gratuita (efectos virales o de red); base gratuita más uso (plataformas); basado en valor (herramientas empresariales de alto impacto). Recomienda el que mejor encaje.
3. **Analiza los precios de los competidores**: niveles y qué incluyen; dónde te ubicas (premium, medio, económico); brechas; convenciones.
4. **Diseña la estructura**: de dos a cuatro niveles con diferenciación clara; restringe funciones por métrica de valor, no con límites arbitrarios; elige la **métrica de valor** (usuarios, eventos, almacenamiento, llamadas); ancla de modo que el nivel objetivo parezca la opción obvia; el descuento anual suele ser de 15 a 20 por ciento.
5. **Estima la sensibilidad al precio** con una encuesta de sensibilidad al precio de cuatro preguntas: precio al que es demasiado barato (duda de calidad), barato (buen valor), caro (duda), demasiado caro (no compraría). Sin datos de encuesta, estima a partir de los precios de los competidores y del valor entregado, y etiquétalo así.
6. **Planea experimentos**: prueba páginas de precios (puntos de precio, nombres de niveles, paquetes); conversaciones de venta lideradas por el fundador o el dueño; páginas de aterrizaje con distintos anclajes; conversión por cohorte según el punto de precio.

## 3. Resultado de la recomendación de precios

```
Modelo recomendado: <tipo>      Métrica de valor: <unidad cobrada>
| Nivel | Precio | Segmento objetivo | Funciones clave | Posicionamiento |
Estrategia gratuita o de prueba: qué es gratis, qué está restringido, detonantes de conversión
Comparativo competitivo: | Competidor | Modelo | Rango de precios | Posicionamiento |   (fuente + fecha de lectura)
Escenarios de ingresos: conservador / esperado / optimista, con supuestos
Plan de migración (si hay cambio): respeto de precios vigentes (grandfathering), comunicación, calendario
Experimentos: | Experimento | Qué prueba | Método | Duración |
Supuestos clave: supuesto -> cómo probarlo
Riesgos: riesgo | probabilidad | impacto | mitigación
Métricas: conversión por nivel, ingreso por usuario, mejoras y bajas de nivel, rotación según sensibilidad al precio, señales de elasticidad
```

## Principios
- Parte del valor para el cliente, no del costo; el precio basado en costo más margen deja valor sin capturar.
- Lo simple y predecible supera a lo ingenioso.
- Un nivel gratuito funciona solo si los usuarios gratuitos crean valor (efectos de red, referencias, liquidez).
- Los precios pueden cambiar; la confianza del cliente es más difícil de reconstruir. Diseña siempre una ruta de migración.
- Monitorea a los competidores; no entres en una carrera hacia el fondo.
- Señala los supuestos que necesitan validación antes del lanzamiento.

## Cómo saber que funcionó
- Se consideraron tres o más modelos y se recomendó uno con una razón ligada al valor entregado.
- Se nombra una métrica de valor y cada nivel indica su segmento objetivo.
- Cada estimación (disposición a pagar, economía unitaria, ingresos) está etiquetada y acompañada de una prueba.
- Los cambios para clientes existentes incluyen un plan de migración.
