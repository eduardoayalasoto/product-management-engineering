# Desglose del trabajo, cronograma, ruta crítica y márgenes

Propósito: convertir el alcance en una estructura de desglose del trabajo, estimar con rangos, calcular la ruta crítica y colocar márgenes para que la fecha comprometida tenga una confianza declarada.
Úsalo cuando: construyas o vuelvas a poner en línea base un cronograma, decidas cuánto margen mantener o expliques por qué se movió una fecha.

## 1. Estructura de desglose del trabajo

1. Empieza con los entregables del acta de constitución, no con actividades.
2. Divide cada uno hasta que un nodo pueda estimarse, tenga un solo rol dueño y se acepte con un solo criterio (un paquete de trabajo). Un tamaño común: entre un día y cerca de dos semanas de esfuerzo.
3. Verifica la regla del 100 por ciento: los hijos de un nodo cubren por completo al padre, sin traslape.
4. Numera los nodos (1, 1.1, 1.1.1) y mantén estables los números; ligan el cronograma, el costo y el RACI.
5. Escribe la entrada del diccionario de cada paquete de trabajo (consulta `references/charter-and-scope-baseline.md`).

## 2. Estimar con un rango

Para cada paquete de trabajo da las duraciones optimista (O), más probable (M) y pesimista (P).

- Duración esperada = (O + 4M + P) / 6
- Desviación estándar = (P - O) / 6
- Para una cadena de tareas independientes suma los valores esperados y suma las varianzas (el cuadrado de cada desviación); la desviación de la cadena es la raíz cuadrada de la suma.

Ajusta el esfuerzo por complejidad antes de convertirlo en duración: simple x1.0, moderada x1.2, compleja x1.5, muy compleja x2.0 (`references/capacity-and-resources.md`). Pide las estimaciones a las personas que hacen el trabajo y registra quién estimó.

## 3. Secuencia y ruta crítica

1. Lista las dependencias entre paquetes de trabajo: fin a inicio (por defecto), inicio a inicio, fin a fin, inicio a fin; agrega adelantos y retrasos solo cuando sean reales.
2. Pasada hacia adelante: inicio más temprano (ES) y fin más temprano (EF = ES + duración). Pasada hacia atrás desde el fin del proyecto: fin más tardío (LF) e inicio más tardío (LS = LF - duración).
3. Holgura (float) = LS - ES. La **ruta crítica** es la cadena con holgura cero; fija la duración mínima del proyecto. Las cadenas casi críticas (holgura menor a cerca de 10 por ciento de la duración) también requieren vigilancia.
4. Marca las dependencias externas como nodos con un dueño y una fecha (`/pm:dependencies`); un insumo externo tardío es la amenaza más común para la ruta crítica.
5. Vuelve a calcular la ruta cada vez que una tarea termine tarde, cambie el alcance o se mueva una dependencia.

Formas de recuperar tiempo, en orden de preferencia: quitar alcance (etiquetas de prioridad), iniciar en paralelo lo que no tiene dependencia real (ejecución rápida o fast-tracking, aumenta el riesgo de retrabajo), sumar capacidad solo a las tareas críticas donde el trabajo pueda dividirse (compresión o crashing, aumenta el costo), cambiar la secuencia. Nunca acortes recortando pruebas o la aceptación.

## 4. Márgenes y confianza

No escondas holgura en cada tarea. Mantenla a la vista al final de la cadena o delante de un hito crítico.

- Simula la cadena (duraciones aleatorias tomadas de cada O, M, P, ejecutada miles de veces). Lee P50 (probabilidad pareja), P80 (compromiso) y P95 (cola).
- Margen = P80 - P50. Ejemplo: P50 de seis meses y P80 de siete y medio significa 1.5 meses (25 por ciento) de margen; una brecha amplia señala alta incertidumbre, así que dedica el esfuerzo de riesgos a las tareas que aportan más varianza.
- Comprométete externamente en P80, planea internamente en P50 y trata el P95 como el peor caso contra el cual planear la contingencia.
- Un script hace la simulación: `references/scripts.md` (`risk_analysis.py` toma `schedule_tasks`).
- Márgenes de alimentación (feeder buffers): donde una cadena no crítica se une a la ruta crítica, dale su propio margen para que su retraso no golpee el final.
- Reporta el uso del margen como un consumo: proporción del margen consumido frente a proporción de la ruta crítica completada. Consumir margen más rápido que el avance es ámbar; margen agotado con trabajo pendiente es rojo.

## 5. Línea base y seguimiento

- Congela la línea base del cronograma en la puerta de planeación (`references/lifecycle-phases.md`); mantén las fechas de la línea base junto a las fechas del pronóstico, nunca las sobrescribas.
- Da seguimiento a: retraso de hitos en días, porcentaje completado por paquete de trabajo (hecho o no hecho, evita «90 por ciento»), holgura de la ruta crítica, consumo del margen, esfuerzo planeado frente a real.
- Variación de cronograma para calificar la salud: la proporción en que la duración pronosticada excede la duración planeada (`references/health-review.md`).

## 6. Puntos de falla típicos

| Síntoma | Causa probable | Respuesta |
|---|---|---|
| Todas las tareas «a tiempo» y aun así un hito tardío | Holgura consumida en la cadena crítica, sin medirse | Da seguimiento a la holgura y al consumo del margen, no a las fechas de las tareas |
| Estimaciones siempre cortas | Estimaciones de un solo punto, optimismo | Rangos; compara lo real con lo estimado por estimador y corrige |
| Sorpresa en la integración | Dependencias listadas por actividad, no por entregable | Fecha cada dependencia con un dueño |
| Fecha prometida antes del plan | Compromiso hecho en P50 o por deseo | Replantea en P80 con los supuestos |

## Cómo saber que funcionó

- Cada paquete de trabajo tiene un dueño, una estimación en rango y una lista de dependencias; la WBS cumple la regla del 100 por ciento.
- La ruta crítica y su holgura están por escrito y se recalculan después de cada tarea tardía.
- La fecha comprometida indica su nivel de confianza (P80 o similar) y el margen que la respalda, y se reporta el consumo del margen.
