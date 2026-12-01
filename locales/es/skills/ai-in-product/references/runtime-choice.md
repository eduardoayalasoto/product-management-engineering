# Elegir y operar un runtime de agente

Propósito: elegir cómo corre un agente una vez acordada su ficha, y saber qué debe poseer el wrapper alrededor de cualquier runtime. La ficha es la misma sin importar qué runtime la ejecute; este archivo cubre lo que cambia.

Úsalo cuando: eliges un runtime para un agente nuevo, mueves un agente entre runtimes, o explicas al dueño por qué se eligió un runtime. Los detalles por runtime están en `references/runtime-direct-loop.md`, `references/runtime-packaged-toolkit.md` y `references/runtime-hosted-service.md`.

## Las tres formas

| Forma | Ciclo | Herramientas | Host | Elígela cuando |
|---|---|---|---|---|
| **Ciclo directo** | Tu servicio llama al modelo, ejecuta las herramientas que pide y repite, en tu propio proceso | Exactamente la lista propia del wrapper; no existe nada más | Cualquier proceso que viva tanto como una ejecución, serverless incluido si su límite de tiempo cubre la ejecución más lenta | Por defecto, también para un producto nuevo |
| **Kit empaquetado** | Un motor de agente de código corre como subproceso por ejecución | Sus herramientas integradas (restringidas) más las tuyas | Un host de larga vida (contenedor o máquina), nunca una función serverless | El dueño lo pide, el agente necesita las herramientas propias del motor (un shell, herramientas de archivos sobre un directorio de trabajo), o el producto ya lo ejecuta |
| **Servicio de agentes alojado** | El proveedor ejecuta el ciclo y mantiene la conversación en una sesión con sandbox | Tus herramientas respondidas por tu app, más herramientas alojadas opcionales | Tu app mantiene el stream abierto durante la ejecución | El dueño lo pide o el agente necesita un sandbox alojado para ejecutar código |

La velocidad no es razón para cambiar: medidos con la misma pregunta de una herramienta, el ciclo directo y el servicio alojado quedaron a medio segundo uno del otro, y un kit empaquetado costó varias veces más por conversación porque cada solicitud llevaba el prompt y las definiciones de herramientas propias del motor. Vuelve a medir tras cualquier actualización de biblioteca; los ayudantes de ciclo de las bibliotecas cliente suelen seguir en beta.

## Qué posee el wrapper en todo runtime

**La app posee el ciclo de vida de la solicitud, a quien llama y el almacenamiento. El agente posee el razonamiento y la elección de herramientas.** Sea cual sea el runtime que ejecute el ciclo, el wrapper:

- construye la lista de herramientas en cada solicitud alrededor de quien llama, tomado de la sesión (la identidad nunca es un parámetro);
- valida la entrada de cada herramienta antes de que corra, y devuelve al modelo cualquier excepción no planeada como una oración fija, porque el mensaje crudo por defecto de la biblioteca puede llevar un nombre de host, una consulta o una credencial que el modelo podría repetir;
- verifica los topes de turnos y de presupuesto entre respuestas, antes de ejecutar las herramientas que pide la respuesta, de modo que las herramientas de la respuesta que cruza un límite nunca corren (un tope de iteraciones de la propia biblioteca que ejecuta las herramientas de la última respuesta y luego se detiene las ejecuta para nada);
- rechaza un modelo ausente de la lista de precios antes de cualquier llamada, porque su costo y presupuesto serían desconocidos;
- registra los metadatos de la ejecución (costo, duración, tokens, archivos leídos) para los límites de la ficha y las pruebas en vivo;
- reporta una detención como un error con una razón (límite de turnos, presupuesto, rechazo, corte), nunca como una respuesta limpia.

## Campos de la solicitud que conviene fijar (ciclo directo)

| Campo | Por qué |
|---|---|
| Modelo | Fijado por producto; cambiado solo después de que las pruebas en vivo pasen con el nuevo |
| Salida máxima | Espacio para el razonamiento más la respuesta, pero por debajo del límite en el que se rechaza una solicitud sin streaming |
| Esfuerzo de razonamiento | Declarado, no dejado al valor por defecto de cada modelo; ajústalo por agente con las pruebas en vivo (menor es más barato y más escueto, mayor lee más antes de responder) |
| Muestreo, prefijo forzado, presupuesto de razonamiento | A menudo rechazados o ignorados en los modelos actuales; dirige desde el archivo de instrucciones y obtén una forma fija con salida estructurada o una herramienta |
| Alternativa del lado del servidor | Donde se ofrece, un rechazo que es un falso positivo se vuelve a ejecutar en un modelo alternativo dentro de la misma llamada; una respuesta servida por un modelo sin precio se cobra a las tarifas más caras |
| Prompt del sistema | El archivo de instrucciones es todo el prompt cuando ningún preset de motor está debajo, así que lleva por sí mismo el rol, las reglas y los rechazos; la lista de skills lo sigue, y el contexto de quien llama por ejecución va después del punto de corte de la caché para que nunca la divida |
| Caché | Guarda en caché las herramientas y el bloque de sistema idéntico para todos los llamantes; guarda en caché la conversación hasta el momento para que cada solicitud de una ejecución lea la anterior |
| Herramientas | Todo el límite; nombres duplicados rechazados |

**Una llamada al modelo no es un agente.** Una función que pregunta al modelo una vez y actúa sobre una respuesta estructurada no necesita wrapper ni ciclo. Conserva las reglas que encajan con una sola llamada: el modelo fijado; una corrida en vivo fuera de la compuerta antes de que cambien el modelo, el prompt o el esquema, con su tiempo y tokens registrados; un tope de costo por actor; código que verifique cada respuesta antes de que alguien la vea. La caché no se traslada: las llamadas separadas por minutos pagan la prima de escritura por una entrada que nadie lee.

## Estructura de directorios

Cada agente es un directorio: su archivo de instrucciones (todo su prompt del sistema, el único archivo de instrucciones), opcionalmente su configuración de servidores externos, archivos de conocimiento y skills locales del agente. Un directorio corre bajo cualquier wrapper sin cambios. Mantén los archivos de instrucciones y de conocimiento sin frontmatter para que las herramientas propias de un desarrollador no los registren como otra cosa.

## Mover un agente entre runtimes

El directorio se mueve sin cambios; cambian el wrapper y sus llamantes. Relee las instrucciones buscando cualquier cosa que un preset del motor aportara (tono, rechazos) y confírmalo con las pruebas en vivo: sin preset, un modelo puede escribir texto antes de una llamada a herramienta y repetirlo después. Entrega como herramientas de cierre las que solo agregan algo a la respuesta (un enlace, una lista que dibuja la app) (ver el archivo del ciclo directo). Reemplaza la cifra de costo propia del motor por tu aritmética de la lista de precios, el historial como preámbulo por el historial como turnos, y los hooks de permisos y de rutas del motor por el confinamiento propio del wrapper. Elimina dependencias del motor y requisitos de host de larga vida que ya no apliquen.

## Reglas de alojamiento

- Nunca el edge runtime: las herramientas de archivos leen el disco, y un servidor externo local es un proceso hijo.
- Incluye los directorios de los agentes en los archivos rastreados del despliegue, o faltarán en tiempo de ejecución.
- Autentícate con la llave propia del producto; el inicio de sesión personal de un desarrollador también funciona en local y nunca es para un producto que usan otras personas.
- Cada ejecución son un puñado de solicitudes de red, no un proceso propio; el límite son los rate limits del proveedor y la concurrencia de solicitudes del host.

## Cómo saber que funcionó

- La elección del runtime está registrada con su razón, y el dueño la aceptó después de la ficha.
- Una prueba muestra que el wrapper rechaza un modelo sin precio, no ejecuta ninguna herramienta de la respuesta que cruza un tope, y oculta el texto crudo de las excepciones al modelo.
- Un agente movido pasa la misma suite en vivo en el nuevo runtime antes de que se retire el wrapper anterior.
