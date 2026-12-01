# Presupuestos, prosa frente a código y las reglas de trabajo

Propósito: la disciplina de presupuestos para los archivos de instrucciones, cuándo una regla se convierte en una verificación, cómo escribir una regla, las reglas de trabajo que lleva todo archivo de producto y cuándo se gradúa una memoria.
Úsalo cuando: fijas presupuestos, agregas una regla o escribes la sección de reglas de trabajo del archivo de entrada.

## Presupuestos: cada archivo lo bastante corto para leerse completo

- **Cada archivo de instrucciones y de área tiene un presupuesto de palabras, sostenido por una verificación que corre.** Guarda los presupuestos en un archivo raíz que mapee rutas a conteos de palabras; el verificador falla con un archivo que excede su presupuesto o con una clave que no coincide con ningún archivo. Empieza con el conteo actual redondeado hacia arriba cuando una sesión puede leer el archivo completo; de lo contrario propón el recorte y el presupuesto resultante, y decide el dueño.
- **Una entra, una sale.** Toda edición reemplaza o ajusta antes de agregar. Solo el dueño quita el texto de una regla: ajusta la redacción sin perder una condición, excepción o recibo; o mueve la regla a su punto de disparo dejando una referencia; o agrega su prueba y propón quitarla. Mover no es quitar.
- **Toda regla agregada tiene un recibo:** fecha y qué ocurrió, o las palabras del dueño y la fecha; agrega un mes de revisión y, en el release, presenta al dueño cada regla que pasó su mes de revisión para que decida conservarla o quitarla. Nunca retires una regla que protege secretos, producción o un paso irreversible o de cara al exterior por falta de un incidente nuevo: esas reglas funcionan evitando incidentes.
- **Asigna presupuesto a cada archivo de área nuevo el día que se crea,** salvo los datos que nadie debe leer completos.

## Prosa frente a código

Antes de codificar una regla, pregunta si el cumplimiento depende de la memoria en el momento decisivo. Si es así, la prosa perderá; usa un argumento obligatorio, un script, una validación o una prueba que corra. Escribir una regla se siente como arreglar el problema, y eso oculta el reflejo. Guarda la prosa para el gusto y el criterio, corta y con ruteo hacia ella. Cuando el archivo de entrada enuncia una regla sostenida por código, dice qué la sostiene ("el esquema de configuración corre en el build; una prueba rechaza literales de moneda"), de modo que la oración documenta una garantía en vez de pedirla. Un defecto de código confirmado se corrige en el código, nunca se responde con una convención para sortearlo. Formas que toma una ruta de código: una verificación de configuración en tiempo de build; una prueba de guardia del código fuente; una prueba que ancla un documento al código (una página de privacidad contrastada con los proveedores que alcanza el código); un envoltorio que rechaza un rango de revisión vacío; un argumento obligatorio en un script de release; un validador de las propias instrucciones (todo documento alcanzable, el frontmatter de cada skill válido).

## Cómo escribir una regla

- **Cita primero la violación.** Una regla se gana su lugar con evidencia de una falla real; los patrones de una guía de estilo o linter externos son ideas, no reglas.
- **Conserva la fecha y lo ocurrido de cada recibo,** nombrando el producto por tipo. El motivo es la oración que un lector posterior puede comprobar y encontrar falsa.
- **Prefiere reemplazar o generalizar una regla a agregar una;** si la misma verificación sigue disparándose, corrige el principio de origen.
- **Codifica solo cuando "¿está presente X? sí o no" da una respuesta útil;** codificar el criterio lo aplana en comportamiento de lista de verificación.
- **Fecha lo que una plataforma hizo o exigió** ("verificado el", "observado") y corrige su línea cuando cambie; nunca dejes lo viejo y lo nuevo lado a lado.


## Reglas de trabajo que lleva todo archivo de producto

- **Lee el archivo de instrucciones antes del primer plan.** El plan es donde una regla sin leer hace su daño.
- **Aplica los valores por defecto sin cuestionario.** Pregunta solo cuando el constructor de un valor por defecto no está disponible y no hay alternativa, y obtén el visto bueno claro del dueño cada vez antes de algo irreversible o de cara al exterior.
- **Sin narración paso a paso:** planea, construye, resume una vez; líneas de estatus solo cuando estés bloqueado o cuando una corrida vaya a tardar.
- **Los mensajes de commit pasan por la entrada estándar o por un archivo, nunca por un argumento entrecomillado en línea.** Los acentos graves dentro de comillas en línea son sustitución de comandos; el texto desaparece en silencio (una vez un commit quedó con el texto "... sends , so").
- **Una corrección que lleva una exclusión dice en su comentario por qué el caso excluido no la necesita.**
- **Un comentario que enuncia una invariante sobre un valor protege solo su archivo;** lista cada ruta que puede recibir el valor y revisa cada una.
- **Cuando el significado de una bandera se amplía, renómbrala a lo que hace** y conserva en un comentario el motivo de cada sitio de llamada.
- **Cuando el archivo calla, aplica los valores por defecto de las skills, luego decide y reporta.**
- **Reporta el desacuerdo de un documento con código que no cambiaste;** el dueño elige qué lado se mueve.
- **Las pruebas y las líneas de documentos son parte del cambio, nunca un paso posterior.** Una corrección de bug llega con una prueba de regresión que fallaba antes.
- **Lee el exit code del log, nunca de la notificación.**
- **Un reporte heredado es una afirmación, no evidencia:** vuelve a correr la compuerta antes de repetir un conteo.
- **La sesión que escribió el código nunca lo libera;** consigue una revisión independiente nueva antes de cada push que despliega.
- **Si un brief de delegación sería casi tan largo como el diff, escribe el diff** (`/pm:delegation`).
- **Antes de entregarle una tarea al dueño, haz toda la parte que puedas** y pásale solo lo que necesita a una persona (un clic solo del panel, dinero, gusto).
- **Un secreto generado se genera y se nombra en el resumen,** nunca un marcador de posición vacío.

## De la memoria a las instrucciones

Promueve una memoria al archivo (o al documento que abre su fila) cuando enuncia una regla factual para toda tarea futura de un tipo, se ha confirmado dos veces o sobrevivió a un postmortem, y perderla causaría un error repetible. Luego borra la memoria: dos copias se desfasan. Conserva en la memoria: datos sobre el rol del usuario, datos del estado del proyecto que caducan, referencias a sistemas externos, soluciones tácticas para bugs efímeros.

## Cómo saber que funcionó

- Todo archivo tiene un presupuesto y una verificación que corre.
- Cada regla tiene una fecha y un motivo, y las reglas que dependen de la memoria están sostenidas por una verificación.
- Una memoria graduada se borró, no se dejó junto a su regla.
