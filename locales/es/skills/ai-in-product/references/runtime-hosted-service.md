# Operar un servicio de agentes alojado

Propósito: sesiones, un turno, llamadas sin respuesta, borrado, gasto, herramientas alojadas, la pantalla de chat y los límites de un runtime donde el proveedor mantiene la conversación.

Úsalo cuando: el dueño pidió un servicio alojado o el agente necesita un sandbox alojado para ejecutar código. El valor por defecto y el contrato compartido están en `references/runtime-choice.md`.

## Servicio alojado: la sesión y un turno

Un agente base y un entorno por workspace, creados por un script de configuración que no edita ningún archivo y no borra nada (un agente base nuevo empieza de cero, así que las conversaciones antiguas responden not found; archivar es permanente y nunca se hace con script). Cada conversación anula al agente con su modelo, prompt del sistema, herramientas, listas vacías de servidores y de skills, un id de entorno (requerido incluso sin herramienta alojada), un límite de gasto y metadatos que nombran dueño, agente y app (un id opaco, nunca un correo).

- El prompt del sistema son las instrucciones, la lista de skills y luego el contexto de quien llama. El prompt del sistema de una sesión abierta no puede cambiar; los hechos sobre quien llama enviados después como mensajes del sistema fueron desconocidos por el modelo, así que van en el prompt al crearla.
- La propiedad se verifica a partir de los metadatos de las sesiones listadas, así que no se necesita una tabla de propiedad. Un cliente no puede escribir el lado del agente. Los ids desconocidos responden not found y los mal formados responden bad request, así que la ruta verifica primero la forma.
- **Un turno:** abre el stream de eventos (pidiendo deltas de mensaje), luego envía el mensaje del usuario, en ese orden o se pierden los primeros eventos. Ignora el stream hasta que aparezca el id del evento aceptado, ya que también lleva turnos anteriores y turnos de otros oyentes; otro mensaje de usuario que siga al tuyo termina tu turno. Las vistas previas se abren con un evento de inicio y se llenan con deltas emparejados por id de evento; los deltas pueden detenerse antes, así que entrega la parte del mensaje final que aún no se ha mostrado. Cada mensaje después del primero empieza un párrafo nuevo. Los eventos de uso de herramienta personalizada llevan id, nombre y entrada; la plataforma no verifica la entrada contra el esquema, así que tu validación lo hace. Responde con un evento de resultado de herramienta (uno duplicado o uno para una llamada interrumpida es inofensivo, así que un reintento es seguro; la biblioteca nunca reintenta un mensaje, ya que uno ya aceptado correría dos veces). Un estado idle que requiere acción espera resultados; cualquier otra detención termina el turno. Cierra el stream en cada salida e interrumpe ante un timeout, el límite de turnos, una solicitud abandonada o un resultado que no se puede publicar.
- Valida, despacha y verifica la propiedad en la app en lugar de hacerlo mediante el ciclo de sesión propio de la biblioteca, que pasó texto crudo de excepciones al modelo, dejó sin respuesta una herramienta desconocida y terminó en silencio ante una sesión faltante. Publicar cada resultado en cuanto termina su herramienta también redujo a la mitad el tiempo de las herramientas en paralelo.
- **Una llamada que nadie respondió:** una caída entre una llamada a herramienta y su resultado deja la sesión esperando, y el siguiente mensaje es rechazado. Envía una interrupción sola, luego el mensaje cada pocos cientos de milisegundos hasta un límite; una interrupción y un mensaje en un solo envío son rechazados. Por lo tanto la herramienta puede correr dos veces (dos oyentes en una sesión también ejecutaron una llamada dos veces), así que las herramientas deben ser seguras de repetir.
- **Borrar:** una sesión en ejecución no se puede borrar; interrumpe y reintenta con el mismo ritmo. Una sesión que espera una herramienta local se borra de inmediato. Un ayudante de limpieza lista cada sesión del agente base, archivadas incluidas, y conserva las del dueño.
- **Uso y gasto:** el tope cuenta toda la conversación en centavos enteros de moneda, se verifica entre solicitudes al modelo (una respuesta larga puede excederlo), y cuando se agota el siguiente mensaje es rechazado; reporta ambos como el error de presupuesto e inicia una conversación nueva. El objeto de uso de la sesión lleva tokens y costo de lista, así que no se necesita tabla de precios. Ningún tope de dinero cubre un solo mensaje en una conversación abierta; un agente cuya ficha lo necesite pertenece a otro runtime. Las sesiones también se cobran por hora de ejecución, y las búsquedas por conteo.

## Herramientas alojadas, apagadas por defecto

Habilita código o búsqueda para un agente, nunca ambos: el código que puede llegar a la red es una salida para los datos, así que el wrapper rechaza el par. Lista la herramienta en la ficha como una fila wrapper.

- El código corre en un sandbox sin red, hosts, servidores ni gestores de paquetes; no pongas en él ninguna credencial ni archivo de la app.
- La búsqueda llega solo a los hosts que nombras (nombres simples), a través de su propio entorno; sin ninguno nombrado, rechaza. Mantén la búsqueda apagada para un agente que ve datos privados de una persona, porque la consulta sale.
- Tras quitar una herramienta alojada, inicia conversaciones nuevas: una abierta conserva con lo que empezó.

## La pantalla de chat y los límites

- **Conserva tu propia copia de cada conversación tal como la vio la persona, con su id de sesión;** la copia del proveedor es el estado de trabajo del agente. Conserva el id junto a la conversación y envía solo el mensaje nuevo para que el cliente no pueda falsificar un turno anterior.
- Llamadas: listar agentes para el selector; hacer stream de un turno (sin id inicia una conversación); leer la transcripción; borrar (interrumpe primero, y borra también la copia de la app).
- Lee el id de sesión, luego fragmentos de texto, luego un último evento (done o error); donde el agente propone, también tarjetas, así que lee hasta que el stream se cierre. Vuelve a cargar la transcripción tras una desconexión y al cargar la página; no contiene enlaces ni tarjetas que dibujó la app. Envía un mensaje a la vez por conversación. Muestra la salida como texto o markdown saneado.
- **Una conversación conserva las instrucciones, herramientas y presupuesto con los que empezó.** Lo que el runtime deja fuera se queda fuera: reconexión, polling, webhooks, servidores remotos, bóvedas, skills subidas, memoria, listas multiagente nativas y programaciones.
- **Los límites de la app no pueden detener lo que ya está corriendo:** una herramienta local iniciada termina tras un timeout y una llamada alojada puede empezar antes de que la app la vea.
- **Antes de que salga de la máquina de un desarrollador:** un límite por persona en conversaciones y mensajes nuevos; borrado a solicitud y cuando se cierra la cuenta (ambas copias, deteniendo primero los mensajes nuevos); di en la página de privacidad dónde vive cada copia (`/pm:legal-privacy`); registra ids, nunca contenido; demuestra que una corrida completa hace stream en el host real con una herramienta lenta y una pestaña cerrada, incluidos los archivos de los agentes en el despliegue.

## Cómo saber que funcionó

- Una llamada a herramienta abandonada se recupera con el siguiente mensaje y un segundo turno recuerda el primero; otro dueño obtiene not found.
- Un presupuesto agotado termina la conversación con el error de presupuesto, y el borrado elimina ambas copias.
- Las herramientas de código y de búsqueda nunca se habilitan juntas para un mismo agente.
