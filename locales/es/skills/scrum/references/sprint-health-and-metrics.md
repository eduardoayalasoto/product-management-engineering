# Puntuación de salud del sprint e informe del sprint

Propósito: puntuar la salud del sprint en seis dimensiones ponderadas, dar seguimiento a las metas y redactar un informe del sprint con los mismos datos.
Úsalo cuando: cierras un sprint, preparas una revisión de salud o decides dónde intervenir. Definiciones básicas de métricas y la regla verde, amarillo, rojo: `/pm:cadence` y `/pm:analytics`. El script: `scripts/sprint_health_scorer.py` (`references/scripts.md`).

## Las seis dimensiones

| Dimensión | Peso | Medida | Excelente | Buena | Deficiente |
|---|---|---|---|---|---|
| Confiabilidad del compromiso | 25% | Puntos completados sobre planeados, más consistencia | 95%+ | 85%+ | menos de 70% |
| Estabilidad del alcance | 20% | (Puntos agregados + retirados) sobre planeados | 5% o menos | 15% o menos | más de 30% |
| Resolución de bloqueos | 15% | Promedio de días desde que se plantea hasta que se resuelve | 1 o menos | 3 o menos | más de 7 |
| Participación en las ceremonias | 15% | 70% asistencia más 30% puntuación de participación por evento | 95%+ | 85%+ | menos de 70% |
| Cumplimiento de historias | 15% | Proporción de elementos totalmente terminados, con penalización si más del 20% fue tocado por bloqueos | 80%+ | 65%+ | menos de 50% |
| Previsibilidad de la velocidad | 10% | Coeficiente de variación de los puntos completados | 10% o menos | 20% o menos | más de 35% |

Puntúa cada una de 0 a 100 (95 en excelente o más, 80 a 95 entre buena y excelente, 50 a 80 entre deficiente y buena, bajando por debajo de eso; para las medidas donde «menos es mejor», la imagen inversa). La global es la media ponderada de las dimensiones que se pudieron puntuar; los pesos se renormalizan cuando faltan datos y los huecos se listan, nunca se adivinan.

Calificaciones de la puntuación global: excelente 85 o más, buena 70, regular 55, deficiente 40, crítica por debajo de 40.

Necesita al menos dos sprints (tres para la previsibilidad). Con menos: indica qué dimensiones no se pueden puntuar y pide los campos que faltan.

## Metas

| Métrica | Meta |
|---|---|
| Salud global | Por encima de 80 |
| Índice de seguridad psicológica | Por encima de 4.0 de 5 (`references/team-safety-and-conflict.md`) |
| Variación de velocidad | Menos del 20% |
| Confiabilidad del compromiso | Más del 85% |
| Cambio de alcance | Menos del 15% (es común una regla local más estricta de 10%) |
| Resolución de bloqueos | Menos de 3 días |
| Participación en las ceremonias | Más del 90% |
| Cumplimiento de acciones de la retrospectiva | Más del 70% |
| Arrastre | Menos del 15 al 20% de lo planeado |
| Apego a la definición de terminado | 100% |

Cadencia de mejora: vuelve a puntuar cada sprint, espera cinco puntos más por trimestre, aplica el pulso de seguridad cada mes, reevalúa la madurez cada trimestre. Si las puntuaciones se estancan o retroceden por dos sprints, cambia la intervención, no la meta.

## Cómo leer el resultado

Ordena las intervenciones por peso por distancia a 100: la dimensión con más puntos ponderados perdidos va primero. Remedios típicos:

| Dimensión débil | Primer movimiento |
|---|---|
| Confiabilidad del compromiso | Planifica al promedio de tres sprints; recorta en la planificación |
| Estabilidad del alcance | Una regla escrita para las adiciones; refina antes; protege el objetivo |
| Resolución de bloqueos | Registro de impedimentos con temporizadores de escalamiento (`/pm:cadence`) |
| Participación en las ceremonias | Acorta, da a cada evento un propósito y una salida, rota la facilitación |
| Cumplimiento de historias | Limita el trabajo en curso; trabajen en conjunto para terminar; divide en partes más pequeñas |
| Previsibilidad | Estabiliza el dimensionamiento y la definición de terminado |

Interpreta las puntuaciones con el contexto que los datos no tienen: cambios en el equipo, feriados, dependencias externas. Combínalas con la observación directa; los números provocan preguntas, no califican a las personas. Optimizado para equipos de cinco a nueve personas.

## Informe del sprint

Corto, una página a la vez; envía la misma estructura cada sprint.

| Sección | Contenido |
|---|---|
| Encabezado | Equipo, sprint, fechas, fecha del informe, quién lo preparó |
| Resumen | Objetivo cumplido, parcialmente o no; puntuación de salud y calificación; velocidad y cambio; razón de compromiso; dos aspectos destacados y dos retos |
| Entrega | Planeado, completado, razón de compromiso (meta 85 a 100%), historias completadas sobre el total (80%+), arrastre (menos del 20%) |
| Proceso | Cambio de alcance (menos del 15%), resolución de bloqueos (menos de 3 días), asistencia al daily (más del 90%), participación en la retrospectiva (más del 95%) |
| Calidad | Apego a la definición de terminado, cobertura de pruebas si se da seguimiento, revisiones completadas, deuda agregada frente a resuelta |
| Elementos | Completados, en curso, bloqueados (con días bloqueados y estado del escalamiento) |
| Bloqueos | Resueltos en este sprint con tiempo de resolución; activos con antigüedad, responsable, siguiente paso; escalamientos necesarios |
| Desempeño | Últimas tres velocidades y tendencia; coeficiente de variación; confiabilidad del compromiso; salud por dimensión con tendencia y acción |
| Retrospectiva | Qué salió bien, qué mejorar, acciones nuevas con responsable, fecha y prioridad, estado de las acciones del sprint anterior |
| Riesgos y dependencias | Probabilidad, impacto, mitigación, responsable; dependencias externas con un plan de contingencia (`/pm:risks`, `/pm:dependencies`) |
| Siguiente sprint | Objetivos, capacidad planeada (personas, horas disponibles, puntos), colchón de capacidad, áreas de enfoque, dependencias por vigilar |
| Recomendaciones | Inmediatas (este sprint), de proceso (los próximos dos o tres sprints), desarrollo del equipo |

Distribución: product owner, desarrolladores e interesados que lo pidieron. El informe es un borrador hasta que el product owner lo confirma; sigue `/pm:stakeholders` para las versiones externas y `/pm:records` para mantener al día el registro de sprints.

## Cómo saber que funcionó

- Cada sprint tiene una puntuación con sus valores por dimensión, y cualquier dimensión sin datos se nombra.
- La intervención principal corresponde a la dimensión que perdió más puntos ponderados.
- El informe del sprint sigue las mismas secciones cada sprint y cita los datos detrás de cada número.
- Una dimensión que siguió deficiente por dos sprints desencadenó una acción distinta de la anterior.
