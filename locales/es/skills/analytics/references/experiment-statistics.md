# Estadística de experimentos para decisiones de producto

Propósito: las ideas estadísticas que necesita un product manager para dimensionar una prueba, evitar errores comunes y leer el resultado como una decisión, más una lista de verificación de lanzamiento y una plantilla de reporte de resultados.
Úsalo cuando: vas a planear una prueba, debes explicar un resultado a alguien que pregunta «¿es significativo?» o necesitas ordenar qué experimentos correr. La ficha de planeación está en `references/experiment-design.md` y los pasos de análisis en `references/ab-test-analysis.md`; este archivo agrega los conceptos, los tipos adicionales de experimento y el ordenamiento.

## 1. Ideas centrales en palabras llanas

| Término | Significado | Uso |
|---|---|---|
| Valor p | Qué tan sorprendentes serían tus datos si de verdad no hubiera efecto | Pequeño significa que los datos encajan mal con «sin efecto». No es la probabilidad de que la variante sea la mejor |
| Intervalo de confianza | Un rango plausible para el efecto verdadero | Estrecho: preciso. Amplio: incierto. Si cruza el cero (sin efecto), la dirección no está establecida |
| Efecto mínimo detectable (MDE) | El cambio más pequeño que vale la pena atender | Defínelo a partir del valor de negocio de un cambio, no de la esperanza; un MDE menor significa una muestra mucho más grande |
| Potencia | Probabilidad de detectar un efecto verdadero de al menos el MDE | Apunta a 80%; más potencia necesita más usuarios |
| Falso positivo | Afirmar un efecto que no existe | Se controla con el nivel de significancia (comúnmente 5%) |
| Falso negativo | No ver un efecto real | Se controla con la potencia; una prueba con poca potencia no puede mostrar «sin efecto» |
| Significancia práctica | El efecto es lo bastante grande como para importar | Compara el intervalo con el costo de implementación y con la medida estratégica |

**Entradas de una prueba de tasas:** tasa base, MDE (puntos absolutos o aumento relativo), nivel de significancia, potencia. **Salidas:** muestra por variante, total, duración a partir del tráfico. El ayudante `scripts/sample_size.py` (`references/scripts.md`) lo calcula con la aproximación normal. Reducir el MDE a la mitad requiere cerca de cuatro veces la muestra.

## 2. Tipos de experimento

| Tipo | Qué es | Mejor para | Costo |
|---|---|---|---|
| Dos variantes (A/B) | Un control frente a un cambio | Decisiones firmes y direccionales | Necesita suficiente tráfico |
| Multivariado | Combinaciones de varios factores | Encontrar interacciones | Una muestra mucho más grande |
| Grupo de exclusión (holdout) | Una parte de los usuarios nunca recibe el cambio | Medir el efecto incremental y duradero de un programa amplio | Retrasa el valor para el grupo de exclusión |

## 3. Roles de las métricas

- **Primaria:** una métrica que decide si se lanza o no, alineada con el valor para el usuario y la meta del negocio.
- **Salvaguardas:** cosas que no deben empeorar (errores, velocidad, un indicador indirecto de abandono, contactos a soporte) con un umbral de daño cada una.
- **Diagnósticas:** explican por qué se movió; no decidas con ellas salvo que se fijen de antemano.

## 4. Reglas de detención y trampas

Fija antes del lanzamiento: la muestra por grupo, la duración mínima (semanas completas para cubrir el comportamiento de entre semana y de fin de semana) y los límites de incumplimiento de salvaguardas que pausan la prueba.

Evita: mirar los resultados repetidamente con un método de horizonte fijo; cambiar la métrica de éxito a mitad de la prueba; segmentar después sin corrección; cambiar la segmentación o la implementación durante la corrida; correr muchos cambios traslapados sin aislamiento.

- **Novedad:** un pico breve porque algo es nuevo. **Primacía:** la exposición temprana sesga el comportamiento posterior. Corre lo suficiente para que se estabilice, revisa por separado a los usuarios que regresan y a las cohortes posteriores, y repite las pruebas de alto riesgo.
- **Desajuste de la razón de muestras:** si la división observada difiere de la planeada más de lo que permite el azar, la asignación o el registro están rotos; no confíes en el resultado.
- **Deriva de la instrumentación:** compara los volúmenes de eventos antes y durante la prueba.
- **Intervalo amplio, resultado significativo:** significativo no significa preciso.

## 5. Ordena los experimentos por aprendizaje por esfuerzo

Puntúa impacto (potencial de mejora), confianza (solidez de la evidencia) y facilidad (costo, rapidez, complejidad), cada uno de 1 a 10. Puntaje = impacto x confianza x facilidad / 10. Corre primero el más alto, pero prefiere una prueba barata del supuesto más riesgoso sobre una prueba grande de uno seguro (`/pm:discovery`).

## 6. Lista de verificación previa al lanzamiento

- Hipótesis completa: si cambiamos [intervención], entonces [métrica] cambiará en [dirección y tamaño] porque [razón conductual]; incluye audiencia, efecto mínimo y condición de fracaso.
- Definiciones de métricas congeladas; instrumentación validada; asignación verificada como aleatoria y persistente.
- Muestra y duración aprobadas; plan de reversión escrito; la decisión para cada resultado acordada de antemano.

## 7. Plantilla de reporte de resultados

1. Hipótesis y alcance. 2. Configuración y revisiones de calidad (división, duración, deriva). 3. Tamaño del efecto de la métrica primaria con su intervalo. 4. Estado de las salvaguardas. 5. Observaciones por segmento (solo las planeadas de antemano). 6. Decisión: lanzar, iterar o rechazar, con el umbral contra el que se juzgó. 7. Experimentos de seguimiento. Regístralo con la ficha y los datos (`/pm:records`).

## Cómo saber que funcionó

- Cada prueba tiene un tamaño de muestra derivado de la tasa base, el MDE, el nivel de significancia y la potencia, y su duración cubre semanas completas.
- Los resultados reportan el efecto con su intervalo y el estado de las salvaguardas, nunca solo un valor p.
- El reporte de resultados indica la decisión y se juzgó contra criterios fijados antes del lanzamiento.
