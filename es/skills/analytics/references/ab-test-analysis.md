# Análisis de pruebas A/B

Evalúa los resultados de un experimento con rigor estadístico y conviértelos en una decisión clara: lanzar, extender, detener o investigar.

Úsalo cuando: juzgues una prueba terminada o en curso, verifiques la significancia, interpretes datos de una prueba dividida o decidas si lanzar una variante. Planea las pruebas con `references/experiment-design.md`.

## Paso 1: Entiende el experimento

Hipótesis; qué cambió en la variante; métrica principal y métricas de salvaguarda; duración; división del tráfico. Acepta cifras resumen (tasas y tamaños de muestra), filas sin procesar (id de usuario, variante, convertido, marca de tiempo), una exportación de la plataforma o una descripción. Lee primero los archivos proporcionados; calcula con un script cuando se entreguen datos sin procesar y guarda el script.

## Paso 2: Valida la configuración

| Verificación | Regla |
|---|---|
| Tamaño de muestra | Suficiente para el efecto esperado. Tamaño aproximado por variante para una tasa: n = (Z de la confianza elegida x 2 x p x (1 - p)) / MDE al cuadrado, donde p es la tasa base y MDE el efecto mínimo detectable absoluto. Señala una potencia menor a 80% |
| Duración | Al menos uno o dos ciclos de negocio completos para capturar los patrones de los días de la semana |
| Aleatorización | Prueba el desajuste de la razón de muestras (división observada frente a la planeada, ji cuadrada); un desajuste significa que no debes confiar en el resultado |
| Novedad y primacía | Tiempo suficiente para que los efectos de la primera reacción se asienten |
| Eventos externos | Campañas, caídas, días festivos durante la prueba |

Las pruebas con fallas engañan; reporta la falla antes del resultado.

## Paso 3: Calcula

- Tasa de conversión del control y de la variante.
- Aumento relativo = (variante - control) / control x 100; reporta también la diferencia absoluta.
- Valor p de una prueba z de dos proporciones de dos colas (o ji cuadrada); significativo si es menor a 0.05.
- Intervalo de confianza de 95% para la diferencia: el rango de efectos verdaderos plausibles.
- Significancia práctica: ¿vale el aumento el costo y el riesgo para el negocio?
- Efectos por segmento cuando los datos lo permitan, tratados como exploratorios y corregidos por múltiples miradas.

Para métricas de tipo ingresos, usa el intervalo de confianza para acotar el mejor y el peor impacto en el negocio. Con datos sin procesar, usa una biblioteca de estadística para ejecutar las pruebas.

## Paso 4: Salvaguardas

Revisa ingresos, engagement, tiempo de carga, errores y volumen de soporte. Una métrica principal ganadora con salvaguardas deterioradas puede no ser una victoria.

## Paso 5: Decide

| Resultado | Recomendación |
|---|---|
| Aumento positivo significativo, salvaguardas bien | Lanzar a todos |
| Positivo significativo, preocupaciones en salvaguardas | Investigar los compromisos antes de lanzar |
| No significativo, tendencia positiva | Extender (se necesitan más datos o un efecto mayor); las pruebas con poca potencia suelen significar extender, no "sin efecto" |
| No significativo, plano | Detener; no hay diferencia relevante |
| Negativo significativo | No lanzar; revertir; analizar por qué |

## Plantilla de reporte

```
## Prueba A/B: [nombre]   Hipótesis: [..]   Duración: [..]   Muestra: [N control / M variante]
Métrica | Control | Variante | Aumento | IC 95% | Valor p | ¿Significativo?
Revisión de muestra: requerido por variante [N] con MDE de [x%] y potencia de 80%; real [N]; veredicto
Recomendación: [lanzar / extender / detener / investigar]   Razonamiento: [..]
Impacto en el negocio si se lanza: [cambio esperado por periodo, rango]   Confianza: [..]
Salvedades: [preocupaciones de validez, segmentos, novedad]
Seguimiento: [siguiente prueba, plan de monitoreo de 2-4 semanas después del lanzamiento]
```

Ofrece siguientes pasos: un experimento de seguimiento, cortes por segmento, una consulta de monitoreo.

## Errores comunes

Espiar y detener la prueba el primer día significativo; muchas métricas sin corrección; ignorar el desajuste de la razón de muestras; leer un aumento significativo pero diminuto como una victoria.

## Cómo saber que funcionó

- El reporte declara las verificaciones de configuración (tamaño, duración, razón de muestras) antes de la significancia.
- El aumento se muestra con su intervalo de confianza, no solo con un valor p.
- La decisión nombra los resultados de las salvaguardas y un plan de monitoreo posterior al lanzamiento.
