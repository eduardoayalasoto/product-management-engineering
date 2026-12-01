# Pronóstico de velocidad

Propósito: convertir el historial de sprints en pronósticos probabilísticos (rangos con confianza) en lugar de números únicos, y leerlos con honestidad.
Úsalo cuando: los interesados preguntan «¿cuándo estará listo?», planificas varios sprints por delante o alguien cita una velocidad única como si fuera una promesa. El script que lo ejecuta: `scripts/velocity_analyzer.py` (`references/scripts.md`).

## Por qué rangos

La entrega es incierta; un número único lo oculta. Un pronóstico construido con el historial del propio equipo declara un rango y qué tan probable es cada parte, respalda decisiones (alcance, fecha, contratación) y mejora conforme se acumulan datos.

Principios: usa el desempeño real, declara la confianza, da rangos, recalibra con cada sprint.

## Idea central de Monte Carlo

Para cada uno de miles de futuros simulados: toma una velocidad del historial para cada sprint futuro, súmalas, registra el total. Luego lee los percentiles. «X por ciento de confianza de al menos N puntos» significa que X por ciento de los futuros simulados entregó N o más, así que la cifra del 70 por ciento es el percentil 30 de los totales ordenados.

| Confianza | Puntuación z (aproximación normal) | Lectura |
|---|---|---|
| 50% | 0.67 | Resultado mediano |
| 70% | 1.04 | Confianza moderada; cifra común de planificación |
| 85% | 1.44 | Confianza alta |
| 95% | 1.96 | Muy alta; úsala para compromisos firmes |
| 99% | 2.58 | Extrema |

Un sprint, aproximación: la media menos z por la desviación estándar da la cifra entregada con esa confianza.

## Tres métodos de muestreo

| Método | Cómo | Bueno para | Debilidad |
|---|---|---|---|
| Remuestreo histórico | Toma velocidades pasadas al azar, con reemplazo | Datos pequeños y de forma extraña | Ignora la tendencia; supone que el pasado se repite |
| Normal | Extrae de una curva normal con la media y la dispersión del historial, con piso en cero | Equipos estables con 6 o más sprints | Puede inventar valores imposibles; supone simetría |
| Bootstrap | Remuestrea el historial para obtener una media y una dispersión, y luego extrae de esa curva | Pocos sprints; se quiere incluir la incertidumbre del muestreo | Más complejo; necesita suficientes datos |

El script ofrece `--method normal` (por defecto) y `--method bootstrap` (remuestreo).

## Cómo leer la salida

Lectura de ejemplo para seis sprints por delante: 50 por ciento, 120 puntos; 70 por ciento, 105; 85 por ciento, 90; 95 por ciento, 70. Planifica el alcance contra la cifra del 70 o del 85 por ciento; usa la cifra del 50 por ciento solo como caso optimista.

Probabilidad de una meta: proporción de futuros simulados en o por encima de la meta.

| Probabilidad | Riesgo | Recomendación |
|---|---|---|
| Más del 85% | Bajo | Avanzar |
| 70 a 85% | Moderado | Agregar colchón, vigilar |
| 50 a 70% | Alto | Reducir el alcance o ampliar la fecha |
| Menos del 50% | Muy alto | Replanificar |

El coeficiente de variación (desviación estándar sobre la media) clasifica la estabilidad: hasta 15 por ciento bajo, hasta 25 moderado, hasta 40 alto, por encima de 40 muy alto. Un valor alto significa que presentes rangos, no puntos, y que arregles primero el dimensionamiento y la definición de terminado. Una línea de tendencia (pendiente de los últimos seis sprints, relativa a la media): por encima de 15 por ciento por sprint mejora fuerte, por encima de 8 mejora, dentro de menos 5 estable, por debajo de menos 8 descenso, por debajo de menos 15 descenso fuerte. Valores atípicos: a más de dos desviaciones estándar de la media; investiga la causa antes de decidir si los conservas en los datos.

## Dónde usarlo

- **Planificación del sprint:** planifica al promedio del trabajo completado de los últimos tres sprints; un rango le dice al product owner cuánto confiar en el objetivo.
- **Planificación de lanzamientos:** estima cuándo aterrizará un conjunto de elementos, con fechas a una confianza declarada; toma decisiones de seguir o no seguir con eso.
- **Comunicación con los interesados:** «70 por ciento de confianza de que entregamos X para la fecha Y»; muestra escenarios de riesgo con opciones; acompáñalo con el plan de `/pm:cadence`.

## Ajustes

- **Ajustado por tendencia:** ajusta una línea a las velocidades recientes y proyéctala, luego muestrea alrededor de ella. Úsalo solo cuando se conozca la causa de la tendencia.
- **Estacional:** feriados y ciclos presupuestales; deriva multiplicadores de años anteriores (por ejemplo 0.7 durante un periodo vacacional) y aplícalos a los sprints correspondientes.
- **Basado en capacidad:** divide la velocidad entre la capacidad (días-persona) para obtener puntos por día-persona, y luego multiplica por la capacidad futura. Úsalo cuando el equipo cambia de tamaño; consulta `/pm:capacity-changes`.
- **Varios equipos:** el trabajo dependiente sigue al equipo más lento; modela con operaciones mínimo y máximo y agrega sobrecarga de coordinación; trata cada dependencia en `/pm:dependencies`.
- **Trabajo planeado y no planeado por separado:** los equipos de plataforma y soporte pronostican la parte planeada con bandas estrechas y dan el total con bandas amplias.

## Trampas

| Trampa | Remedio |
|---|---|
| Muy pocos sprints | Al menos seis a ocho; por debajo de eso di que las bandas son amplias |
| Composiciones de equipo o procesos mezclados | Usa solo los datos desde el último cambio estructural |
| Falsa precisión («23.7 puntos») | Redondea; di aproximadamente |
| Ignorar feriados y cambios en el equipo | Ajusta los datos o el pronóstico; lleva notas por sprint |
| Tratar el pronóstico como una garantía | Calibra: compara las bandas predichas con lo real cada trimestre |
| Puntos inflados por la presión | Nunca conviertas la velocidad en una meta |

## Calibración

Da seguimiento a si lo real cae dentro de las bandas declaradas: exactitud (con qué frecuencia), calibración (¿las bandas del 70 por ciento contienen el 70 por ciento de los resultados?), sesgo (¿constantemente optimista o pesimista?), resolución (¿el rango es lo bastante estrecho para decidir con él?). Vuelve a calcular después de cada sprint y revisa el método cada trimestre.

Ejemplos de la práctica: un equipo nuevo con diez sprints entre 15 y 25 usó remuestreo, agregó un colchón del 30 por ciento por la curva de aprendizaje y actualizó cada dos sprints; su exactitud subió de 60 a 85 por ciento. Un equipo estacional con efectos de feriados mejoró la exactitud del cuarto trimestre de 40 a 80 por ciento con multiplicadores. Un equipo de plataforma con solicitudes urgentes separó el trabajo planeado del no planeado y usó bandas del 90 por ciento.

## Lista de verificación

- [ ] Al menos seis sprints de datos limpios, valores atípicos explicados
- [ ] Método elegido y declarado
- [ ] Niveles de confianza reportados, no un total único
- [ ] Feriados, ausencias y cambios en el equipo conocidos aplicados
- [ ] Resultado comparado con lo real el siguiente trimestre

## Cómo saber que funcionó

- Todo pronóstico enviado a un interesado declara un rango con niveles de confianza y la cantidad de sprints de historial detrás.
- La cifra de planificación sale del promedio de tres sprints o de la banda del 70 por ciento, no del mejor sprint.
- Al menos un pronóstico pasado se ha comparado con lo que ocurrió y el método se ajustó si estaba desviado.
- La velocidad no aparece como una meta ni en comparaciones entre equipos.
