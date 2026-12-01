# Proponer un producto (investigar una idea y luego proponer qué construir)

Propósito: cuando alguien tiene una idea, o un producto en uso necesita un siguiente paso, investiga qué falta, contrasta la idea con la evidencia y propone algo que el dueño pueda revisar, empezando por la interfaz. Todo lo que se produce es una hipótesis informada, nunca un hallazgo, hasta que la gente lo use y pague.
Úsalo cuando: "tengo una idea", "vale la pena construirlo", "qué sigue". No es para un cambio ya acordado, un error o un ajuste menor de interfaz: esos van directo a un plan o a construcción.

El dueño decide (tesis, segmento, qué se construye, cuándo). El agente es responsable de la evidencia y del documento de propuesta, y dice con claridad dónde la evidencia y la idea del dueño no coinciden. Esto no es una entrevista: las preguntas van al final y solo las que la evidencia no puede decidir.

## Pasos

1. **Lee primero.** Todo el material que compartió el dueño (notas, investigación, datos, enlaces, capturas, nombres de competidores), luego el brief existente del producto, el registro de decisiones y las propuestas anteriores. Reutiliza el documento de propuesta existente; no crees un duplicado. Si el producto implementa un método publicado, escribe los pasos de ese método (cada uno con su fuente) antes de los casos de uso.
2. **Investiga lo que falta.** Hasta cinco alternativas que la gente realmente usa, incluidas no hacer nada, las hojas de cálculo, las agencias y las soluciones manuales alternas, distintas de los competidores directos. Compara segmentos si aún están abiertos, luego la propuesta de valor y la curva de valor frente a las alternativas (`/pm:strategy`, `/pm:market-research`). Citas de discusiones públicas solo si el dueño lo quiere: textuales, verificadas contra la página, con enlace y fecha de lectura; excluye las publicaciones de un proveedor, de su personal o las pagadas; señala las citas obtenidas a través de espejos o archivos. Omite cifras de tamaño de mercado, participación y financiamiento sin fuente. Cada fuente lleva su dirección y su fecha de lectura.
3. **Marca cada afirmación según su clase.**

| Clase | Se usa como |
|---|---|
| Hecho observado o comportamiento reportado | Evidencia, con fuente y fecha |
| Restricción o preferencia del dueño | Una decisión: se registra, no se discute |
| Inferencia del agente | Marcada como inferencia, con la evidencia que la respalda |
| Supuesto sin respaldo | Nombrado y probado antes de que algo se apoye en él |

   El marketing de un competidor prueba cómo se posiciona, no lo que entrega. "Quiero este segmento" es una decisión; "este segmento pagará" es una hipótesis.
4. **Verifica la factibilidad antes de dibujar pantallas.** Comprueba la API, la regla de la plataforma, el acceso a los datos o el costo por usuario que podrían hacerlo imposible o no rentable, e indica qué comprobaste.
5. **Propón.** Una dirección cuando la evidencia la favorece con claridad; dos o tres con sus concesiones cuando la elección es real. Junto a cada opción muestra una estimación aproximada de horas de construcción (rotulada como estimación) y lo que agrega a la operación (servicios, almacenes, tareas, proveedores). Indica audiencia, propuesta de valor, alcance, ventaja frente a las alternativas, qué hace la versión uno y qué deja fuera. Para un producto nuevo optimiza el tiempo para aprender: el menor número de trabajos que haga verdadera la propuesta de valor, pulido en el camino común, frente a usuarios reales en cuanto funcionen. Cobra a los primeros usuarios reales salvo que el dueño nombre una excepción. Marca cada requisito como visto en uso, pedido por una persona nombrada o supuesto; los requisitos supuestos más allá del núcleo van a una lista de exclusiones con un disparador. Pon pronto las partes visibles y baratas (página de aterrizaje, precios visibles, datos de muestra). Si un agente automatizado forma parte de la dirección, descríbelo como una ficha: su trabajo, cada herramienta por lo que hace, lo que nunca debe hacer, lo que el código hace cumplir y lo que espera la confirmación de una persona; las acciones irreversibles siempre esperan. Nombra el supuesto consecuente más débil: el que cambia la recomendación si está equivocado. Recomienda una dirección y da la razón.
6. **Construye lo que revisa el dueño: una página autocontenida**, con secciones en este orden: investigación con clases de afirmación; alternativas; segmento; propuesta de valor y curva; recomendación con una cuadrícula de impacto contra costo visible; mapa de trabajos; pantallas clave; decisiones abiertas; hipótesis con el supuesto más débil y su experimento. Numera cada trabajo en las palabras del usuario con su pantalla, la pregunta que responde y su acción principal; da a cada pantalla clave datos de muestra realistas rotulados como muestra. Acuerda con el dueño si las pantallas son estáticas o con clics; no construyas un prototipo aparte. Antes de que el dueño la vea, pide a un revisor nuevo que lea solo capturas de la página (sin el brief ni el código) y diga qué es la página, qué decidiría y qué no queda claro; corrige lo que no pueda explicar.
7. **Pregunta solo lo que la evidencia no puede decidir.** Las preguntas viven en el documento bajo decisiones abiertas, cada una con opciones, una recomendación, su razón y la estimación de cada opción. Escribe cada respuesta en el documento y en el registro de decisiones en el mismo turno.
8. **Escribe el registro.** Un documento de propuesta duradero, guardado en la ubicación que ya usa el repositorio. Tras la aceptación, actualiza el brief y el registro de decisiones y enlaza la propuesta como evidencia. Para un cambio complejo, planea a continuación, empezando por los supuestos que el dueño debe revisar.

## Vuelve a ejecutarlo después del uso real

Ejecútalo de nuevo con lo que los usuarios hicieron y pagaron (analítica, pagos, soporte, entrevistas). Actualiza el mismo documento: agrega observaciones con fecha bajo la hipótesis a la que se refieren, define el estado de cada hipótesis (respaldada, debilitada, refutada, sin probar) y reemplaza la recomendación en lugar de dejar lo viejo y lo nuevo lado a lado. Lo que dicen que hicieron cuenta; lo que dicen que harían vuelve a ser una hipótesis.

## Cómo saber que funcionó

- Toda afirmación se rastrea hasta una fuente y una clase; el dueño vio las pantallas clave antes de cualquier plan.
- Las decisiones se tomaron en la página o en el chat y solo se hicieron preguntas de criterio.
- Los primeros usuarios probarán una hipótesis nombrada, y el documento dice qué resultado cambia el plan.
