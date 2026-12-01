# Triaje de hallazgos y correcciones específicos

Propósito: reglas de juicio para la parte de la revisión independiente que sale mal: decidir cuánto vale un hallazgo, elegir entre reparar y eliminar, y notar cuándo un mecanismo sigue generando hallazgos.

Úsalo cuando: una ronda devolvió hallazgos y estás por corregirlos, diferirlos o rechazarlos; dos rondas seguidas encontraron algo en una misma área; o una reparación toca texto, documentos o comportamiento de la plataforma. El triaje general y la regla de paro están en `references/independent-review.md`.

## Afirmaciones de diseño y rendimiento

Una afirmación de diseño o rendimiento se resuelve en la compilación en ejecución, no releyendo el archivo, en cualquier sentido. La aritmética de hojas de estilo puede ser correcta con una conclusión falsa (el mínimo automático de un elemento flex es su contenido, así que las celdas más anchas en el papel pueden encogerse en lugar de desbordarse). "Obviamente se encoge" es tan especulativo como "obviamente se desborda". Mide el texto visible contra sus vecinos en la misma columna, no el contenedor nombrado, porque el propio defecto puede producir bordes de caja coincidentes. Mide el rendimiento en ambas compilaciones, con la línea base compilada desde la versión anterior en su propio checkout. Deja que los números retiren la corrección.

## Hallazgos agrupados o recurrentes

**Cuando los hallazgos se agrupan, busca una premisa falsa debajo antes de corregir cualquiera de ellos.**

**Cuando un mecanismo genera hallazgos dos rondas seguidas, deja de parcharlo.** Defectos inversos repetidos en un área significan que el diseño está mal. Antes de la siguiente ronda elige uno por escrito:

- **Córtalo:** revierte a antes de la primera corrección, luego pregunta una vez qué señal le falta al diseño.
- **Rediséñalo una vez:** escribe el rediseño antes de construirlo. Se gana ese intento solo quitando maquinaria; un rediseño más elaborado que lo que reemplaza repite el problema. No hay un tercer diseño: si agregó maquinaria, o la siguiente ronda encuentra otro hallazgo por encima de Bajo en el mismo mecanismo, la decisión pasa al dueño como cortar o pausar.
- **Páusalo:** cuando una superficie sigue generando nuevos Altos mientras el resto del cambio está limpio, propón en la segunda de esas rondas que se entregue detrás de un interruptor apagado por defecto, sus hallazgos abiertos en el backlog con el disparador que los reabre, y la siguiente ronda acotada a lo alcanzable con el interruptor apagado.

Gradúalo según si el trabajo fue solicitado: más duro con el endurecimiento no solicitado, más ligero con una función que el dueño pidió por su nombre.

## Daños ligados al actor o a la superficie

- Cuando una regla oculta información a los usuarios del producto, gradúa los sondeos adicionales por el daño a un usuario honesto. Un sondeo utilizable solo por alguien que derrota deliberadamente su propia medición es Bajo.
- **Cuando una reparación escribe un campo que dice quién decidió, acótala por el sujeto** (este participante, este elemento), nunca por el estado actual de las filas; un filtro de estado omite exactamente las filas que otro actor ya decidió.
- **Cuando el actor es un atacante, pregunta si el hallazgo agrega una capacidad que el atacante no tiene en esa posición.** Un mecanismo que no otorga nada nuevo es una descripción, no una vulnerabilidad. Cuidado con razonar desde un solo punto de entrada sin leer las filas vecinas de la tabla de permisos.
- **Mejora el promedio; la excepción es el trabajo de la persona.** El pulido sirve al caso que la mayoría encuentra y deja que el resto se degrade con honestidad con la geometría intacta (un marcador de posición del mismo tamaño para que nada salte). Todo lo que pierda o duplique lo que una persona hizo recibe tratamiento completo, por raro que sea.

## Elegir la reparación

- **Una corrección tiene un precio, y el precio se compone.** Un defecto confirmado sigue siendo una decisión. Cuidado con rondas cada vez más estrechas, cada disparador necesitando más actores o un entrelazado más preciso: eso encuentra lo que el código permite, no lo que los usuarios encuentran. Pregunta cuánto cuesta entender la corrección el año próximo para alguien que no estuvo aquí; declara con claridad el precio del residuo; si es aceptable, escríbelo y detente. Pregunta si la corrección reemplaza un mecanismo o agrega uno: reemplazar suele ser lo correcto, un caso especial por ronda se compone.
- **Aceptar un hallazgo es un resultado legítimo.** Una regla que rara vez falla y que alguien puede retener en la cabeza supera a una siempre correcta que nadie puede.
- **Prefiere eliminar el caso raro a soportarlo:** restringe la entrada, rechaza el estado, elimina la opción o elige un valor predeterminado que no pueda producirlo. Un caso inalcanzable no necesita código, prueba ni comentario y no puede interactuar con la siguiente corrección.
- **Cuidado con la corrección que abre una puerta.** Dos condiciones correctas por separado pueden estar mal juntas; continúa el ciclo más allá de la corrección que se sintió final.
- **Corrige la clase, no la instancia.** Cuando un hallazgo se parece a uno anterior, dilo en el siguiente encargo y pide la auditoría.

## Texto, documentos y cambios de plataforma

- Cuando una ronda cambia una frase de cara al usuario, lee las vecinas y las aserciones alrededor de su pin; una reparación puede hacer falsa una afirmación cercana.
- **Busca en todos los documentos cuando cambia un estado que todos describen** (existe producción, una función salió en vivo): encuentra las frases del estado anterior y corrígelas en una sola pasada. Cuando se deroga una regla, encuentra las frases que argumentaban a su favor (comentarios, fixtures, párrafos) y pregunta qué sostiene aún cada una.
- **Repara un par desfasado copiando la frase correcta al lugar equivocado;** nunca escribas una tercera versión, y fija su acuerdo en el mismo cambio.
- **Cuando una reparación delega comportamiento a la plataforma, enumera lo que decidía el código anterior.** Un manejador eliminado se lleva su criterio y el diff muestra solo la eliminación. Al reemplazar un control, inspecciona sus atributos extraños (un marcador de deshabilitado suave donde bastaría uno duro, un manejador aparentemente redundante) y busca en las líneas eliminadas el comentario que argumentaba a su favor.

## Planear trabajo de ingesta, colas y concurrencia

Presupuesta la ronda de revisión propia del commit de corrección en código de ingesta, colas y concurrencia; estas áreas generan hallazgos contra la corrección de forma fiable.

## Cómo saber que funcionó

- Una segunda ronda sobre un mismo mecanismo activó una decisión escrita (cortar, rediseñar una vez o pausar), no otro parche.
- Cada hallazgo aceptado registra el costo del residuo y quién lo aceptó.
- Una reparación de cambio de estado fue seguida por una búsqueda por frase en todos los documentos.
