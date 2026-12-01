# Diseño de encuestas

Propósito: llevar una encuesta desde la decisión que informa hasta el plan de análisis, o revisar una encuesta existente con reglas claras.
Úsalo cuando: necesites saber qué tan común es algo en una población, medir la satisfacción a lo largo del tiempo, o probar una pregunta de precios o de concepto. Envía una encuesta solo cuando sepas qué decisión informa.

## ¿Es realmente una encuesta?

| Necesitas | Usa |
|---|---|
| Por qué la gente hace algo, en sus palabras | Entrevistas con un puñado de personas (`/pm:discovery`) |
| Qué tan común es algo en una población | Una encuesta (este método) |
| Qué piensa ahora un grupo en una sala | Una votación en vivo; repórtala como la opinión de la sala, no como una muestra |
| Si la gente puede usar algo | Una prueba de usabilidad |

Las encuestas que la gente responde en su propio tiempo usan una herramienta de formularios o un aviso dentro del producto; usa la que tu organización ya soporte.

## Tipos de encuesta de producto
- **Investigación de mercado**: datos del mercado, no solo de clientes (por ejemplo, una encuesta de sensibilidad al precio); suele seguir a las entrevistas.
- **Analítica de producto**: medidas estándar preguntadas de la misma forma a lo largo del tiempo (CSAT, puntaje de esfuerzo, NPS).
- **Validación de producto**: probar un prototipo o un flujo.
La mayoría de las encuestas mezcla preguntas cerradas (conteos) con algunas abiertas (razones).

## Antes de escribir una pregunta
1. Escribe la decisión, luego las preguntas de investigación. Cada pregunta de la encuesta corresponde a una pregunta de investigación, o se elimina.
2. Elige quién responde a partir del objetivo, no de quién es fácil de alcanzar. Encuestar solo a los usuarios activos del mes pasado deja fuera a quienes se fueron (error de cobertura).
3. Entrevista primero a unas cuantas personas en las encuestas de investigación de mercado: aprendes sus palabras y las opciones que se te escaparían.
4. Haz un piloto con un grupo pequeño: ¿terminarán, entenderán y son las personas correctas?

## Redactar las preguntas
1. Ve de lo general a lo específico: categoría antes que producto, producto antes que función.
2. Mantén cada pregunta corta y sencilla; elimina las introducciones que nadie lee.
3. Escribe como habla la gente ("¿Dónde vives?").
4. Pregunta lo que la gente hizo, no lo que cree que hace: "¿Cuántas veces publicaste en los últimos 7 días? 0 / 1-2 / 3-4 / 5 o más", no "¿Con qué frecuencia publicas? Regularmente / A veces".
5. No induzcas: "¿Este artículo te ayudó a resolver tu problema?", no "¿Qué tan útil fue este artículo...?".
6. Da a cada opción de salida su propia alternativa: "Ninguna", "Otra", "Prefiero no responder".
7. Pon primero el calificativo: "Durante tu última sesión de compras, ¿qué tan fácil fue encontrar lo que querías?"
8. Ordena las opciones con intención: alfabético para marcas, cronológico para pasos, aleatorio para elementos no relacionados, invierte una escala para la mitad de los encuestados cuando sea posible.
9. Usa escalas de cinco puntos por defecto; hasta unos siete pueden discriminar un poco mejor con más esfuerzo. Conserva las escalas establecidas tal como fueron validadas (por ejemplo 0-10 para NPS).
10. Haz completas las opciones numéricas: dígitos, que empiecen en 0, sin huecos ni traslapes, que cubran la respuesta más grande; corta los rangos en números redondos.
11. Usa una cuadrícula solo si todas las filas tienen las mismas opciones.
12. Evita las negaciones: "La interfaz es confusa", no "no es intuitiva".

## Conseguir respuestas
La respuesta depende del esfuerzo percibido, la recompensa, la confianza, la relevancia, la audiencia, el canal, el diseño y el momento. Mantenla corta (muchas encuestas de producto son de una a tres preguntas; las más largas, de menos de unos 5 a 10 minutos). Envíala desde una persona, no desde una dirección de no responder. Envía uno o dos recordatorios. No interrumpas una tarea en curso. La calidad pesa más que la cantidad.

## Errores comunes
- **Error de no respuesta**: solo responden los encantados y los furiosos; mejora la recompensa y contacta a algunos de los que no respondieron.
- **Respuestas de baja calidad**: respuestas idénticas en una cuadrícula, terminación imposiblemente rápida, respuestas vacías ("ok", "n/a"), números impares de selecciones. Agrega dos o tres verificaciones de calidad a un cuestionario corto y diez o más a uno largo; espera una pequeña proporción de completados deficientes (alrededor de 5%) como expectativa, no como cuota. Señala las respuestas que fallen varias verificaciones, revísalas, exclúyelas con criterios declarados y reporta cuántas se excluyeron y por qué.
- **Reportes de un solo número**: desglosa por plan, mercado, antigüedad o región antes de concluir.

## Plantillas
- **Esfuerzo**: "Al usar [producto o función] para [tarea], ¿cuánto esfuerzo tuviste que hacer personalmente?" Muy bajo / Bajo / Moderado / Alto / Muy alto.
- **Satisfacción**: "En general, ¿qué tan satisfecho estás con [producto o función]?" Muy satisfecho / Algo satisfecho / Ni lo uno ni lo otro / Algo insatisfecho / Muy insatisfecho / No aplica.
- **Recomendación**: "En una escala de 0 a 10, ¿qué tan probable es que recomiendes [producto] a un amigo o colega?" Mide actitud, no comportamiento.
- **Importancia y satisfacción del trabajo**: "Cuando [paso del trabajo], ¿qué tan importante es que puedas [resultado deseado]?" y "...¿qué tan satisfecho estás con tu capacidad para [resultado deseado]?", cada una en cinco puntos más No aplica.
- Termina con una pregunta abierta opcional: "¿Algo más que quieras compartir?"

## Resultado
1. Decisión y preguntas de investigación. 2. A quién se pregunta, cómo se le alcanza, brechas de cobertura. 3. Preguntas ligadas a las preguntas de investigación. 4. Plan del piloto y qué cambiaría la encuesta. 5. Plan de análisis: segmentos y codificación de las respuestas abiertas (`references/sentiment-analysis.md`). Al revisar una encuesta: lista cada problema, la regla que rompe y una pregunta reescrita.

## Cómo saber que funcionó
- Cada pregunta corresponde a una pregunta de investigación y a la decisión, y se hizo un piloto antes del envío completo.
- El reporte indica a quién se preguntó, cuántos respondieron y las brechas de cobertura y no respuesta junto a los resultados.
- Los resultados se desglosan por segmento, y las respuestas excluidas se cuentan junto con los criterios.
