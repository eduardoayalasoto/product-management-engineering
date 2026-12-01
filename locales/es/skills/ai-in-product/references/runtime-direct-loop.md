# Operar un ciclo directo de llamadas al modelo

Propósito: los detalles del runtime por defecto: el límite de herramientas que construye el wrapper, las herramientas de conocimiento y de skills, las herramientas de servidores externos, cómo termina una ejecución, cómo se cuenta el costo y qué medir.

Úsalo cuando: escribes o cambias el wrapper, explicas cómo se detiene una ejecución o cuánto cuesta, o agregas conocimiento, skills o servidores externos a un agente. La elección del runtime está en `references/runtime-choice.md`; las consultas están en `references/agent-consultations.md`.

## El límite de herramientas

No hay nada que apagar: el modelo solo puede llamar lo que está en la lista, y el ciclo responde a cualquier otro nombre con un resultado de error. La lista son las herramientas de quien llama (construidas por solicitud, la identidad nunca es un parámetro), las herramientas de conocimiento (solo cuando existe una carpeta de conocimiento), las herramientas de skills (solo cuando el agente tiene skills) y las herramientas de servidores externos (solo las que nombra una lista de permitidos).

Cada herramienta se envuelve igual: la entrada se valida contra su esquema antes de correr (una entrada mala nunca llega a la herramienta y el modelo puede leer por qué y reintentar); una falla planeada regresa como un resultado de error que lee el modelo; cualquier otra excepción regresa como una oración fija, porque si se deja sola la biblioteca envía el mensaje crudo.

## Archivos de conocimiento y skills

- **El conocimiento** recibe tres herramientas de solo lectura: list (cada archivo regular, sin archivos ocultos ni enlaces), search (líneas que contienen cualquier palabra de la consulta, sin distinguir mayúsculas, las mejores primero, con tope cercano a cuarenta), read (un archivo, con tope de tamaño cercano a un cuarto de megabyte, por ruta). Cada ruta se resuelve a través de la ruta real y se compara con la carpeta de conocimiento resuelta antes de leer nada, así que las referencias al directorio padre, las rutas absolutas y los enlaces que apuntan hacia fuera fallan todos; cualquier segmento de ruta que empiece con un nombre de archivo de entorno falla primero. Registra cada archivo leído, relativo al agente, porque esa lista puede llegar al navegador.
- **Un conjunto de conocimiento pequeño y estable** puede pegarse en el prompt del sistema en caché, un viaje de ida y vuelta menos. Las herramientas son la opción por defecto porque escalan y muestran en qué se basó una respuesta.
- **Las skills son divulgación progresiva hecha por el wrapper:** la descripción de cada skill se lista en el prompt del sistema en caché, una herramienta de carga devuelve sus instrucciones y nombra sus otros archivos, una herramienta de lectura está confinada a la carpeta de esa skill. Una skill aquí es texto; nada en ella se ejecuta. Ejecutar código necesita un sandbox del proveedor, que este wrapper no usa.

## Herramientas de servidores externos

El archivo de configuración mantiene una sola forma entre runtimes para que un directorio se mueva sin cambios: servidores con un transporte (proceso local o dirección remota), comando o dirección, un bloque de entorno y una lista `allowedTools`.

- El wrapper abre cada servidor con un cliente estándar, lista sus herramientas, conserva solo los nombres en lista de permitidos y se las entrega al ciclo. El modelo nunca habla con un servidor.
- **Los secretos se quedan en la app.** Los marcadores de posición se expanden desde el entorno de la app, y una variable faltante falla por su nombre antes de que inicie cualquier servidor. Un servidor local arranca con una lista corta de variables de entorno permitidas más su propio bloque, nunca los secretos de la app; verifícalo haciendo que un servidor de prueba imprima su entorno.
- La salida de error propia de un servidor se descarta en tiempo de ejecución (puede llevar lo que se le pidió; los logs guardan ids, nunca cuerpos) y la muestra un script de descubrimiento, que es la pista de un servidor que no arranca.
- **Vida útil: una ejecución.** Los servidores se abren antes de la ejecución y se cierran en un paso final sin importar cómo termine. Un servidor iniciado mediante un ejecutor de paquetes cuesta un arranque en frío en cada ejecución (varios segundos de una ejecución corta); un agente que responde con frecuencia debería recibir en su lugar una conexión en pool.
- El soporte de servidores remotos del lado del proveedor necesita una dirección pública y envía el token del servidor al proveedor con cada solicitud; el cliente dentro de la app conserva ambos en la app.
- Una herramienta de código alojada y una de búsqueda alojada nunca están activas a la vez para un mismo agente.

## La ejecución

Eventos: un evento de texto por cada respuesta del modelo que tenga texto, luego done (con metadatos: costo, duración, tokens, archivos leídos) o error con un subtipo (límite de turnos, presupuesto, rechazo, corte, etc.). Mantén un solo conjunto de nombres de subtipos entre wrappers para que un llamante los lea todos.

| Paso | Comportamiento |
|---|---|
| Topes | Se verifican después de cada respuesta. Cuando una respuesta pide herramientas y la ejecución ya usó su máximo de respuestas o su costo alcanzó el presupuesto, sal del ciclo: las herramientas nunca corren. Una respuesta que cruza un tope pero responde se conserva como la respuesta |
| Costo | Cotiza cada respuesta según el modelo que la sirvió: escrituras de caché con una prima sobre la entrada, lecturas de caché a una pequeña fracción de ella, el razonamiento cobrado como salida y ya incluido en el conteo de salida. Algunos modelos tienen una segunda tarifa por encima de un tamaño de prompt grande |
| Tokens | Todo token leído (en caché o no) y escrito |
| Herramientas de cierre | Nombra las herramientas que solo agregan algo a la respuesta (un enlace, una lista que dibuja la app). Cuando una respuesta que tiene texto no llama nada más que esas, ejecútalas y termina la ejecución, sin otra solicitud. Sin esto se vuelve a preguntar al modelo después de la llamada y a veces escribe toda su respuesta por segunda vez; una instrucción o una línea en el resultado de la herramienta que le pedía no hacerlo ayudó solo en parte en la medición. Una herramienta de cierre llamada antes de cualquier texto, o junto a otra herramienta, no termina la ejecución; los topes no aplican a una llamada de cierre |
| Termina | La detención normal es done; el rechazo, el corte y cualquier otra cosa son errores con la razón de detención. Una solicitud que aún falla tras los reintentos de la biblioteca lanza error, y el llamante lo reporta |
| Salir antes | Un llamante que deja de leer termina el generador en su siguiente evento y los servidores se cierran; una solicitud en curso termina primero |

**Formato de transmisión:** eventos enviados por el servidor que llevan texto, luego done con el agente y los metadatos, o error con el agente. Un cliente lee el stream en fragmentos, divide en líneas en blanco y despacha cada evento. El streaming de tokens está a una opción de distancia (haz stream de cada iteración y reenvía los deltas de texto) pero cambia lo que espera un llamante que une fragmentos; mantén eventos por respuesta salvo que una pantalla necesite los tokens.

## Qué medir cuando construyes o actualizas

Registra, por versión del runtime y modelo: llamadas a herramientas en paralelo en una respuesta; escritura de caché en la primera solicitud y lecturas después; que salir del ciclo tras una solicitud de herramientas deja las herramientas sin ejecutar; que una excepción lanzada llega al modelo como texto crudo sin la protección; que el historial como turnos responde una pregunta sobre un turno anterior; el tiempo y costo de una respuesta de conocimiento en el modelo fijado y en uno más barato; una skill cuya instrucción existe solo en su archivo siendo seguida; herramientas de servidores externos que exponen solo los nombres en lista de permitidos y su porción de arranque en frío del tiempo; y el efecto de la herramienta de cierre sobre una respuesta escrita dos veces. Vuelve a medir tras cualquier cambio de biblioteca o de modelo; los números son evidencia sobre una versión, no sobre la técnica.

## Cómo saber que funcionó

- Una prueba falla cuando se quita la protección contra excepciones, un tope, la resolución de rutas, la regla de archivos de entorno, el filtro de archivos ocultos o la rama de cierre.
- Una corrida en vivo muestra un servidor externo que expone solo sus herramientas en lista de permitidos y un servidor local iniciado que no muestra ningún secreto de la app.
- El costo en los metadatos de la ejecución es igual a la aritmética del wrapper para una respuesta con guion y uso conocido.
