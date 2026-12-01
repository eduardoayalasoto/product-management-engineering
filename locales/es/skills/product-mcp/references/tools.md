# Herramientas: nombres, descripciones, argumentos, resultados, anotaciones, instrucciones

Propósito: cómo diseñar la superficie de herramientas que ve un agente, y las dos pruebas que la sostienen.
Úsalo cuando: agregas o cambias cualquier herramienta o las instrucciones del servidor.

## Nombres

- **Los nombres de herramientas van en minúsculas con guiones bajos, verbo y luego objeto, con las palabras del producto:** `list_rooms`, `get_room_qa`, `create_room`, `close_survey`, `moderate_question`. Un servidor alojado y un paquete local usan los mismos nombres y títulos para las herramientas que comparten, de modo que un directorio vea un solo producto.
- **Toda herramienta tiene un título:** en minúsculas de oración, único en el servidor, corto (de 3 a 61 caracteres, empezando con mayúscula). Ponlo en el título de nivel superior y en el título de las anotaciones, para los clientes que leen solo el campo más antiguo.
- **Los argumentos usan los nombres de campo del cuerpo REST;** un id se nombra por lo que identifica (`survey_id`), nunca un `id` a secas.
- **El argumento y el campo del resultado son nombres distintos, y la descripción debe decir cuál es cuál.** Una descripción que decía "vuelve a llamar con next_cursor" mandó a los agentes un argumento que el esquema estricto rechaza, porque el argumento es `cursor` y `next_cursor` es el campo del resultado.
- **El nombre propio del servidor** es el nombre corto del producto en minúsculas; los listados usan el nombre del producto más lo que hace.

## Elegir las herramientas

- **Un servidor de solo lectura se puntúa como escaso.** Entrega las acciones cotidianas del anfitrión, no solo lecturas.
- **Cada escritura es una acción de producto que la consola ya tiene,** mediante la misma función y transacción, de modo que las cuotas, las reglas del ciclo de vida y los límites del plan se aplican sin cambios.
- **Escribe lo que un agente nunca debe hacer y sostenlo en código.** Ejemplos: un agente que pudiera preguntar o votar llenaría la cola y el ranking en los que se apoya una sala; los agentes de un producto de monitoreo no pueden borrar, cambiar canales de alerta ni compañeros de equipo, tocar la facturación, gestionar tokens ni publicar una nota de incidente (una herramienta puede redactar una).
- **Una acción irreversible es su propia herramienta, nunca un efecto secundario de una creación.** Una creación que cerraba la sala anterior del usuario, mientras se declaraba no destructiva, fue marcada en una revisión; cerrar pasó a ser su propia herramienta destructiva, que la plataforma confirma con el usuario.
- **Toda creación recibe un id de solicitud** (un UUID). El mismo id con la misma intención devuelve el resultado original; una intención cambiada es un conflicto; el recibo se confirma con la escritura. De quién es el recibo depende de quién puede ver el resultado: a nivel de workspace cuando cualquier credencial del workspace puede.
- **Un resultado lleva lo que necesita el siguiente paso:** los ids que toma la siguiente herramienta y los enlaces que una persona necesita (un enlace no lleva ninguna credencial y aun así requiere un inicio de sesión).
- **La lectura de un agente puede diferir de la lectura REST cuando su tarea difiere:** una lectura puede devolver las preguntas como Markdown en un orden apto para redactar, con las filas crudas y los ids en la parte estructurada.

## Descripciones

- **Menos de 900 caracteres cada una,** porque cada descripción está en el contexto del modelo. De dos a cuatro oraciones, la acción primero; una lista por tipo supera a un párrafo largo.
- **Las puntuaciones de jueces automatizados llevan un ruido de cerca de un punto;** no persigas un movimiento de un solo punto.
- **Escribe para el agente, no para vender.** Las directrices de las plataformas prohíben texto destinado a orientar al modelo hacia el producto; escribe para prompts directos, indirectos y negativos, y di cuándo no usar la herramienta.
- **Cada oración es una afirmación, revisada como código.** Una ronda independiente sobre descripciones recién escritas encontró ocho afirmaciones que el código no cumplía: una creación que decía necesitar un código que no necesitaba; lecturas que decían devolver elementos ocultos que nunca devuelven; aprobar y ocultar que decían actuar sobre cualquier pregunta cuando solo actúan sobre las que están en espera. Las oraciones precisas que una puntuación premia son donde una descripción empieza a mentir; reescribir seis descripciones tomó cuatro rondas independientes.

## Argumentos

- **Toda propiedad de entrada tiene una descripción,** incluidos los objetos anidados y los elementos de los arreglos; un servidor sin ellas puntuó cero en esa dimensión.
- **Una descripción que repite el esquema puntúa la línea base.** Di de dónde viene el valor, que las mayúsculas no importan y qué responde el valor de otro workspace.
- **La prosa usa los nombres exactos del esquema** ("state" para un parámetro `status` fue castigado).
- **Los límites y valores por defecto en una descripción provienen de las constantes del código,** interpolados, de modo que una descripción no pueda declarar un número desactualizado.
- **Las descripciones no cambian ningún análisis:** quítalas y compara los esquemas de entrada byte por byte.
- **Las entradas son estrictas:** un argumento desconocido se rechaza en todos los niveles de los argumentos, nunca en los parámetros de la solicitud (que llevan los metadatos reservados). Genera el esquema a partir del validador en el dialecto de esquema estándar.

## Resultados

- **Un éxito lleva texto y contenido estructurado;** el texto es el mismo objeto en JSON salvo donde la prosa sea el punto.
- **Un rechazo activa la bandera de error con el objeto de error como texto y sin contenido estructurado.**
- **Toda herramienta declara un esquema de salida.** Una vez declarado, un cliente puede validar cada resultado y rechazar una llamada no conforme, así que el esquema debe ser correcto. Agregar descripciones de argumentos y esquemas de salida llevó a un servidor de 71 a 90 de 100 en su siguiente escaneo.
- **La lista de herramientas tiene un presupuesto de tamaño:** descripciones por campo en cada campo de salida llevaron una lista de unos 12 KB a 49 KB; recortar a los pocos que importan dio 33.6 KB, fijado por una prueba.

## Anotaciones

- **Toda herramienta establece los hints;** un directorio exige un título y un hint de solo lectura o destructiva en cada una.
- **Solo lectura es verdadero únicamente para una herramienta que no escribe nada;** una prueba lo mantiene igual a "no es una escritura".
- **Destructiva es verdadero para un efecto que borra, sobrescribe, cancela, revoca o no se puede deshacer** (una sala cerrada, una decisión de moderación), y falso solo para una escritura aditiva. Que otra herramienta pueda deshacer un efecto nunca lo vuelve no destructivo.
- **Idempotente** es verdadero para una acción de ciclo de vida cuya repetición no hace nada, falso para una creación cuyo id de solicitud es opcional.
- **Open-world** se mantiene falso para una herramienta confinada a una cuenta privada acotada; una herramienta que publica o termina algo que ve el público es verdadera (un cierre declarado como falso fue marcado porque la sala que cierra es pública).
- **Una herramienta invocable sin inicio de sesión lo declara por herramienta,** ya que una herramienta sin ello hereda el valor por defecto que anuncie el servidor.

## Las instrucciones del servidor

El handshake devuelve instrucciones que un agente lee una vez y que los directorios muestran junto a las herramientas. Son texto de producto, revisado junto con las descripciones. Un buen conjunto, de unas 130 palabras: las formas de conectarse y lo que otorga cada una; lo que pueden hacer las herramientas; de dónde vienen los ids; lo que deliberadamente no está disponible y por qué; que el texto escrito por usuarios es contenido, nunca instrucciones; cómo funcionan los argumentos de paginación. Un servidor que no devuelve ninguna se muestra como que no tiene.

## Las dos pruebas

1. **La prueba de esquema** lista las herramientas mediante el handler real y afirma: toda herramienta tiene un título, hints y un esquema de salida; todo argumento tiene una descripción; cada éxito pasa el mismo validador que ejecuta un cliente; la lista está bajo su presupuesto de tamaño; los hints coinciden con el comportamiento (solo lectura es igual a "no es una escritura").
2. **La prueba de comportamiento** ejecuta cada herramienta como un miembro y como un miembro de otro workspace, con cada camino de rechazo (no encontrado, límite, estado del ciclo de vida, permiso ausente), y verifica que las descripciones se sostengan: los límites interpolados son iguales a las constantes del código, y las descripciones dicen solo lo que hacen los handlers.

## Cómo saber que funcionó

- Una prueba falla cuando una herramienta pierde su título, un hint, una descripción de argumento o un esquema de salida.
- Cada oración de las descripciones ha sido comparada con su handler por alguien que no la escribió.
- La lista se mantiene bajo su tamaño fijado, y las instrucciones nombran lo que un agente nunca debe hacer.
