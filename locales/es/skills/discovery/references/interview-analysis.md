# Análisis de entrevistas: codificación, severidad y recurrencia

Propósito: convertir un montón de transcripciones de entrevistas en evidencia codificada y comparable, y decidir qué hallazgos son patrones y cuáles son historias aisladas.
Úsalo cuando: tienes tres o más transcripciones o notas, o una transcripción es lo bastante larga como para necesitar una forma fija de leerla. La preparación del guion y los resúmenes por entrevista están en `references/interviews.md`.

## 1. Forma de entrevista que facilita el análisis

Una sesión semiestructurada de 35 minutos cabe en cuatro bloques: contexto (5 min, rol y semana típica), exploración del problema (15 min), reacción a la solución (10 min, solo si existe un concepto preliminar), cierre (5 min, referencias y permiso para dar seguimiento).

| Bloque | Preguntas que producen evidencia utilizable |
|---|---|
| Contexto | ¿Qué haces en una semana normal? ¿Qué herramientas usas para esta tarea? |
| Problema | ¿Cuál es la parte más difícil? Cuéntame la última vez que salió mal. ¿Qué hiciste? ¿Con qué frecuencia? ¿Cuánto te cuesta en tiempo, dinero o estrés? ¿Qué has intentado y por qué no funcionó? |
| Reacción a la solución | ¿Cuál es tu primera reacción? ¿Cómo se compara con lo que haces hoy? ¿Qué te impediría usarlo? ¿Quién más tendría que estar de acuerdo? |
| Cambio (lente de jobs) | ¿Cuándo te diste cuenta por primera vez de que necesitabas algo así? ¿Qué usabas antes y por qué lo dejaste? ¿Qué casi te detiene? ¿Qué te haría volver? |
| Cierre | ¿Qué debí haberte preguntado? ¿Con quién más debería hablar? ¿Puedo darte seguimiento? |

Reglas: nunca preguntes «¿usarías esto?»; pregunta por la última vez. Cuenta hasta siete en silencio antes de llenar un vacío. Toma notas mínimas en vivo y graba con permiso. Pregunta «por qué» hasta cinco veces sobre la misma historia para llegar a la causa.

## 2. Esquema de codificación

Etiqueta cada afirmación una sola vez, con las palabras del participante:

| Etiqueta | Significado | Señal de fuerza |
|---|---|---|
| PAIN | Algo que bloquea, retrasa o frustra | Frecuencia, costo, solución alternativa, emoción |
| DELIGHT | Algo que funciona bien y debe protegerse | Mención espontánea, uso repetido |
| ASK | Una funcionalidad o cambio que proponen | Trátalo como una pista de una necesidad, nunca como el requisito |
| JOB | Lo que intentan lograr, con la situación y el resultado esperado | «Cuando yo..., quiero..., para poder...» |
| BEHAVIOR | Lo que realmente hicieron | Pesa más que cualquier cosa que digan que harían |
| CONTEXT | Dónde, cuándo, con quién, con qué herramientas | |
| NUMBER | Tiempo, dinero, volumen, frecuencia | Necesario para dimensionar el problema |
| RIVAL | Un competidor o solución alternativa que se menciona | Alimenta `/pm:market-research` |

**Severidad del dolor** (alta, media, baja): súbela por palabras de absolutos o de pérdida («siempre», «cada vez», «nunca», «perdí», «horas»), por un costo declarado y por una solución alternativa existente; bájala con «a veces» y «un poco». **Prioridad del ASK**: alta cuando está ligado a un dolor de severidad alta, normal en los demás casos.

## 3. Agregar entre entrevistas

1. Codifica cada transcripción por separado y luego arma una sola tabla: tema por participante.
2. Une las variantes de redacción del mismo tema (exportar, exportación, descarga del reporte) antes de contar.
3. Un **patrón necesita tres o más participantes independientes**. Una o dos menciones siguen siendo «señal a vigilar»; no las dimensiones ni construyas sobre ellas.
4. Para cada patrón registra: la afirmación, los participantes (cantidad e ids), la cita más fuerte, la severidad típica, la solución alternativa observada, el número si lo hay y qué segmento lo planteó.
5. Ordena los patrones por frecuencia x severidad x ajuste estratégico x posibilidad de resolverlo (puntúa cada uno de 1 a 5). Los primeros se convierten en oportunidades del árbol (`references/opportunity-solution-tree.md`) y las creencias sin probar detrás de ellos pasan al registro (`references/assumptions.md`).
6. Lleva una lista de «contradicciones»: donde lo que un participante dijo choca con lo que hizo o con otro participante. No las promedies para eliminarlas; cada una es una pregunta para la siguiente conversación.

Un etiquetador por palabras clave (`scripts/interview_analyzer.py`, ver `references/scripts.md`) puede hacer la primera pasada de los pasos 1-3. Solo empareja palabras, así que lee cada oración marcada en su contexto antes de confiar en ella.

## 4. Tamaños de muestra y cuándo parar

| Meta | Número aproximado |
|---|---|
| Escuchar los problemas principales de un segmento | 5-8 entrevistas por segmento |
| Cubrir usuarios avanzados y personas que se fueron | Mezcla ambos; no entrevistes solo a los fanáticos |
| Parar | Las entrevistas nuevas no agregan ningún tema nuevo durante dos sesiones seguidas |
| Confirmar un patrón con otro método | Emparéjalo con datos de uso o una encuesta (`/pm:market-research`, `/pm:analytics`) |

## 5. Reporte

Una página: la pregunta y la decisión a la que sirve la investigación; a quién se entrevistó (segmento, cantidad, cómo se encontró); los tres a cinco patrones con conteos y una cita cada uno; qué sorprendió; qué sigue sin saberse; la siguiente prueba. Anonimiza a los participantes en los resultados compartidos y sigue las reglas de consentimiento y retención del proyecto (`/pm:legal-privacy`).

## Cómo saber que funcionó

- Cada patrón del reporte muestra cuántos participantes independientes lo plantearon, y ningún patrón descansa en menos de tres.
- Las afirmaciones sobre comportamiento se mantienen separadas de las afirmaciones sobre intención, y las contradicciones están listadas.
- Cada patrón termina en una oportunidad o en un supuesto con nombre y una prueba, no en una solicitud de funcionalidad.
