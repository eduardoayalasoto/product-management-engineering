# Diseño de experimentos

Planea un experimento para que su resultado pueda impulsar una decisión: hipótesis, métricas, tamaño de muestra, duración, salvaguardas y reglas de término, fijados antes de que lleguen los datos.

Úsalo cuando: quieras probar un cambio, planees una prueba A/B o decidas si un experimento es la herramienta adecuada. Analiza los resultados con `references/ab-test-analysis.md`.

## ¿Es un experimento la herramienta adecuada?

Úsalo cuando el cambio sea reversible, el tráfico alcance para detectar un efecto significativo en un tiempo razonable y las unidades puedan aleatorizarse. De lo contrario, usa una comparación antes/después con salvedades, un despliegue por etapas, investigación con usuarios o una prueba de fake door o de prototipo.

## Ficha del experimento

| Campo | Contenido |
|---|---|
| Hipótesis | "Si hacemos [cambio], entonces [métrica] [dirección, magnitud] para [población], porque [razón]" |
| Decisión | Qué haremos con cada resultado (lanzar, iterar, detener) |
| Población y unidad | Quién se incluye; la unidad de aleatorización (usuario, cuenta, sesión) |
| Métrica principal | Una métrica ligada a la decisión; definición exacta |
| Métricas de salvaguarda | Lo que no debe deteriorarse: ingresos, errores, tiempo de carga, volumen de soporte, churn |
| Efecto mínimo detectable (MDE) | El cambio más pequeño que vale la pena atender |
| Tamaño de muestra y duración | A partir de la línea base, el MDE, la confianza y la potencia |
| División | Por ejemplo 50/50 |
| Reglas de término | Fijadas antes del lanzamiento |
| Responsable y fechas | Inicio, fin planeado, revisión |

## Intuición del tamaño de muestra

- La muestra necesaria crece con el cuadrado de 1 / MDE: reducir a la mitad el efecto detectable requiere unas cuatro veces más usuarios.
- Las métricas más ruidosas o más raras (tasas base pequeñas, alta varianza) necesitan más.
- Ajustes típicos: 95% de confianza, 80% de potencia. Tamaño aproximado por variante para una tasa: n = (Z de la confianza x 2 x p x (1 - p)) / MDE al cuadrado con p la tasa base y el MDE absoluto; usa una calculadora para mayor precisión.
- Si el tráfico es demasiado bajo, elige un cambio mayor, una métrica más sensible, una ejecución más larga o un método distinto; no ejecutes una prueba con poca potencia para luego leer "sin efecto".
- Aleatoriza al nivel en que ocurre el efecto (considera los productos de equipo) y mantén a los usuarios en una sola variante.

## Duración

Cubre al menos uno o dos ciclos de negocio completos (semanas completas) y tiempo suficiente para que la novedad se desvanezca. No decidas solo por el calendario; alcanza también la muestra planeada.

## Salvaguardas y calidad

- Elige de antemano un conjunto pequeño de salvaguardas y fija un umbral de daño para cada una.
- Revisa la razón de muestras frente a la división planeada.
- Mantén el registro de exposición independiente del registro de resultados; verifica el rastreo en un piloto corto.
- Evita pruebas que se traslapen sobre los mismos usuarios, a menos que estén diseñadas para ello.

## Reglas de término

Escribe antes del lanzamiento: la muestra planeada o la fecha de fin; la condición de daño que detiene de forma anticipada (incumplimiento de una salvaguarda); que no te detendrás ante un resultado temprano que se vea bien; y qué sucede si el resultado no es concluyente. Si debes mirar de forma anticipada, usa un método construido para miradas repetidas o acepta un umbral más estricto.

## Comparaciones múltiples

Cada métrica o segmento adicional eleva el riesgo de falsos positivos. Declara una métrica principal; trata los demás cortes como exploratorios y confírmalos en un seguimiento.

## Registro

Conserva juntos la ficha, los datos, el script de análisis y la decisión (`/pm:records`) para que equipos posteriores puedan reutilizar el aprendizaje.

## Cómo saber que funcionó

- La hipótesis, la métrica principal, las salvaguardas, el MDE y las reglas de término se escribieron antes del lanzamiento.
- El tamaño de muestra y la duración se derivan de la línea base y del MDE, no de la conveniencia.
- La decisión para cada resultado se acordó antes de que llegaran los datos.
