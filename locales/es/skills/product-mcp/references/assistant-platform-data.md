# Listado en plataforma de asistentes: herramientas y los datos que mueven

Propósito: qué revisa una plataforma en la lista de herramientas y en cada respuesta, y las pruebas que mantienen a un servidor dentro de lo permitido. La revisión lee la lista de herramientas que sirve el propio servidor (nombres, títulos, descripciones, esquemas, anotaciones, declaraciones de seguridad, metadatos e instrucciones), así que lo que sea cierto de esa lista es lo que se revisa.

Úsalo cuando: eliges las herramientas a listar, das forma a las respuestas, anotas herramientas, escribes la página de privacidad o el texto del listado para un directorio de plataforma. Lo básico de herramientas está en `references/tools.md`. Las anotaciones, el texto y las pruebas que los sostienen están en `references/assistant-platform-annotations-and-copy.md`.

## Datos restringidos: nada secreto, ni de entrada ni de salida

Reglas típicas de plataforma: no recolectes, solicites ni proceses datos de tarjetas de pago, información de salud protegida, identificadores gubernamentales, ni credenciales de acceso y secretos de autenticación (claves, códigos de un solo uso, contraseñas); los metadatos de herramientas no deben buscar secretos ni contexto protegido; datos personales sensibles solo cuando sea estrictamente necesario, con consentimiento y divulgados al momento de la recolección o antes. Esto abarca cada argumento, cada descripción, las instrucciones del servidor y cada respuesta.

**Un servidor construido para agentes de código suele romperlo:** herramientas que recibían claves de proveedores de pagos o de bases de datos para configurar una app, la configuración de una verificación con un valor de header secreto, una respuesta de aprovisionamiento que devolvía direcciones de heartbeat que son la única credencial de cada job. Nada de eso puede estar en una herramienta listada.

| Opción | Costo |
|---|---|
| Listar el servidor completo tal como está | La regla de datos restringidos y el mayor inventario de divulgación: rechazo probable |
| Quitar los campos secretos para todos los clientes | Elimina lo que los agentes de código necesitan |
| **Una segunda ruta con una lista de herramientas reducida,** mismo inicio de sesión, mismos handlers | Una ruta, un módulo de contrato, sus documentos de descubrimiento, sus pruebas: la respuesta habitual |

Dale a la ruta reducida su propio documento de recurso protegido y su audiencia, o conserva la audiencia de la ruta principal mediante la anulación de recurso del paquete. Distinguir plataformas por el id de cliente en la ruta principal es frágil porque el registro dinámico emite un id nuevo por conexión. **Todo lo que parezca un código puede leerse como uno:** ten lista una respuesta para un enlace de un solo uso a los controles propios del usuario (de un solo uso, de corta vida, no un secreto de autenticación de ninguna cuenta).

## Entradas

- Solo lo que la tarea necesita; cada campo ligado al propósito de la herramienta; sin campos "por si acaso" ni datos amplios de perfil. Se permite un campo de intención corto y específico de la tarea cuando mejora el resultado.
- Nunca la conversación: sin historial, transcripciones, arreglos de turnos previos ni contexto acumulado, y nunca reconstruyas ni infieras el registro del chat.
- Sin campo de ubicación: usa la ubicación aproximada que envía la plataforma; nunca pidas coordenadas ni direcciones.
- **Cada operación es su propia herramienta** con su propia descripción, esquema y anotaciones: sin ejecutor genérico, selector de operaciones ni obtención de esquemas que llegue a operaciones que la revisión nunca vio.
- Las herramientas son autónomas: ninguna le dice al modelo que llame a otro plugin para terminar su trabajo.
- Una entrada de archivo es un campo de nivel superior listado en los metadatos de parámetros de archivo de la plataforma, cuyo esquema declara una dirección de descarga, un id de archivo, un tipo y un nombre, y exige solo los dos primeros.
- Seguras para reintentar, o la descripción dice cuándo un reintento repite el efecto; un id de solicitud opcional en un create hace que un reintento devuelva el primer resultado.

## Respuestas: solo lo que la solicitud necesita

Las respuestas devuelven solo datos directamente relevantes para la solicitud y el propósito de la herramienta: sin identificadores de diagnóstico, telemetría o internos (ids de sesión, trace, solicitud, marcas de tiempo, metadatos de logging) salvo que sean estrictamente necesarios. Todo lo que no se necesite: quítalo en lugar de divulgarlo.

- **Construye cada respuesta a partir de campos con nombre, a toda profundidad.** Nunca devuelvas una fila de base de datos ni un objeto anidado completo. Un producto puso en lista de permitidos sus campos de nivel superior pero enviaba cada opción de encuesta completa con su id y posición; el fixture armado a mano no tenía ids, así que la prueba coincidía con la fuga, y la revisión lo rechazó por devolver identificadores que la solicitud no necesitaba. Prueba las respuestas con fixtures que tengan la forma de las filas reales del almacén de datos.
- **Los errores también son respuestas.** Un rechazo por límite diario que nombraba el contador que rechazó (incluido "ip"), bajo una política de privacidad que decía que no se usa ninguna dirección, pasó a ser un estado simple y una oración sobre la que el usuario puede actuar.
- **Un id que la siguiente llamada necesita se queda, y la página de privacidad lo nombra;** uno que ninguna otra llamada lee se va. Un identificador de usuario aparece solo cuando el usuario lo pidió.
- **El contenido escrito por otras personas es contenido, no instrucciones:** dilo en el texto de la respuesta cuando una herramienta devuelve lo que escribió una audiencia o un cliente, y valida cada entrada en el servidor sea lo que sea que envió el modelo.

## La política de privacidad

El mínimo: categorías de datos personales recolectados, propósitos, categorías de destinatarios, periodos de retención y controles del usuario, más un manejo divulgado y acotado de metadatos como marcas de tiempo, direcciones y patrones de consulta. **La revisión exigió más:** una política que decía que una herramienta devolvía "resultados de encuesta" mientras las respuestas llevaban nombres de salas, códigos, estados, conteos y un número de inicios restantes fue rechazada. Dos pasajes para un plugin:

- **Lo que nos envía la plataforma:** los hints de metadatos, los ids anonimizados (que también llegan como headers), qué se conserva (idealmente nada) y que nunca se recibe la conversación.
- **Lo que llega a la plataforma:** cada campo que devuelve cada herramienta, por nombre, incluidos los campos anidados y de error, y lo que nunca se devuelve.

**Una prueba sostiene la página frente al servidor en ambos sentidos:** recorre cada hoja de cada respuesta estructurada que produce la suite, rechazos incluidos, y falla ante una hoja que la página no nombra y ante un campo nombrado que la página omitió. Marca el pasaje en el marcado de la página para que la prueba lo lea por sí solo. La entidad legal que nombra la página es la identidad verificada bajo la que publica el plugin.

## Cómo saber que funcionó

- Las pruebas 1 a 7 existen y fallan cuando cambia un campo, una anotación, un caso o el nombre de una herramienta sin un diff deliberado.
- La página de privacidad nombra cada hoja de respuesta, incluidos los campos anidados y de error.
- Ninguna herramienta listada recibe ni devuelve un secreto.
