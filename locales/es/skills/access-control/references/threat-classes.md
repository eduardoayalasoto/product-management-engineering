# Las clases de amenaza que tiene todo producto

Propósito: cada clase de amenaza en profundidad, como regla, razón y mecanismo que hay que buscar.
Úsalo cuando: agregas una superficie pública, una mutación, un token, un webhook, un trabajo, un secreto, una llamada saliente o un agente, o haces una revisión de seguridad.

## Texto no confiable

- Texto plano salvo que haga falta texto enriquecido; entonces, un sanitizador del lado del servidor con lista de permitidos.
- Valida la forma en el cliente y en el servidor; escapa al renderizar. Nada de lo que escribió una persona o un modelo se toma jamás como una instrucción.
- Un encabezado de política de seguridad de contenido, con el enmarcado denegado.
- **Verificación de origen en cada mutación.** Lee primero el encabezado de metadatos de fetch del navegador y acepta solo el mismo origen; compara el encabezado de origen con la dirección propia del producto solo cuando no se envían metadatos de fetch. Razón: una página con política de no-referrer o un frame en sandbox hace el post con origen nulo incluso desde el mismo sitio, así que una verificación de origen igual a host rechaza a todos los usuarios reales mientras una prueba unitaria con un origen ordenado se mantiene en verde. Prueba con encabezados capturados del producto desplegado: origen nulo más mismo origen pasa; origen nulo más sitio cruzado es rechazado; el origen decide por sí solo únicamente cuando los metadatos de fetch están ausentes.
- **Un solo helper de lectura de cuerpos con tope de bytes**, que cuenta mientras el cuerpo llega en flujo, antes de que cualquier esquema lo vea: tipo de medio no soportado, demasiado grande y cuerpo inválido reciben cada uno su propio estado. Los límites del esquema se aplican solo cuando todo el cuerpo ya está en memoria, la longitud del contenido puede faltar o estar subestimada, y los límites del framework difieren de los tuyos (algunos truncan en silencio).

## Abuso e inundaciones

- **Límites en el borde por dirección**, una regla por superficie (miembro, público). Una superficie pública suele ser una dirección compartida (una oficina, un salón, un recinto), así que un número correcto para una persona es incorrecto para un auditorio. Registra los números y fíjalos en una prueba.
- **Límites por actor en la app**, con llave en el id de miembro o el token anónimo, presupuestos en la base de datos, listados en el documento de arquitectura como superficie, llave, presupuesto, rechazo. Las rutas responden con un retraso retry-after; las acciones devuelven un retraso estructurado que proviene solo del presupuesto por actor (un rechazo en el borde nunca llega a la acción).
- Un desafío anti-bots solo donde se vea abuso.
- **Toda acción con await pasa por un solo wrapper de cliente.** Una acción rechazada en el borde nunca devuelve su objeto de error: el navegador ve una llamada rechazada. El wrapper la convierte en la forma de error que renderizan las pantallas, con un mensaje genérico honesto, y un error boundary atrapa el resto.
- Excluye las rutas de webhook de la regla de borde de la superficie de miembros: los proveedores reintentan en ráfagas y un webhook rechazado es un evento perdido.
- Verifica las reglas de borde en el producto desplegado, no en local; ejecuta la prueba de humo al final porque rechaza tu propia dirección durante un minuto; repite después de cada despliegue.
- Cuando no hay token que sirva de llave, un límite basado en dirección puede confiar en un solo encabezado únicamente si el host lo establece; valídalo como una dirección, rechaza una solicitud desplegada sin dirección utilizable y guarda un hash diario con llave, nunca la dirección.

## Acceso entre tenants

Toda consulta está acotada por workspace mediante las tres funciones, y toda ruta de datos tiene una prueba entre tenants. Una prueba de denegación debe demostrar que llegó a la verificación: una llamada a una función que no existe puede devolver el mismo no encontrado que un id ajeno, así que afirma estado, código de error y mensaje juntos, con los nombres de argumento reales.

## Evasión del origen

Si un proxy está delante del host, agrega un encabezado secreto, la app rechaza las solicitudes de producción que no lo traigan (la verificación de salud queda exenta) y solo entonces se confía en los encabezados reenviados del proxy. Mientras no se adopte un proxy como decisión de hospedaje, no confíes en ningún encabezado reenviado y deja el secreto sin establecer.

## Tokens y credenciales filtrados

- Los tokens de API son prefijo, identificador, secreto. Guarda el identificador y un hash con llave del dueño más el secreto; muéstralo una sola vez; compáralo en tiempo constante; revócalo con una marca de eliminación (tombstone); dale scope y átalo a un workspace. La llave (pepper) es un secreto del servidor que tú generas; rotarla invalida todos los tokens.
- Un secreto que se muestra una sola vez muere con su diálogo: rechaza el cierre accidental, advierte en línea antes de que se pierda un secreto sin copiar.
- El inicio de sesión de un agente externo recibe la autorización que lleva un token nuevo, así que admítelo con el permiso que emite tokens, reverificado en cada llamada (la verificación sin conexión no puede ver una autorización revocada hasta que expira).
- **Un comentario que declara una invariante sobre una credencial protege solo su propio archivo.** Lista cada ruta que pueda recibir el valor y revisa cada una; un proveedor puede enviarlo a más direcciones tuyas que la que registraste.

## Base de datos filtrada

Asume que se filtra y haz que valga poco: ids y hashes, no identidades; sin correos, copias de perfil ni direcciones; lee los nombres del proveedor al renderizar; los logs guardan ids, nunca cuerpos. Lista cada tabla que guarda algo que escribió una persona: la página de privacidad nombra cada una y la ruta de borrado la alcanza. Declara a qué se propaga en cascada el borrado de un workspace y demuéstralo en un fixture. Mientras no exista un trabajo de retención, ninguna pantalla ni página legal promete borrado automático (`/pm:legal-privacy`).

## Identidad anónima

El token es el visitante. Sin él, cada acción crea un visitante nuevo, así que las acciones de una sola vez se repiten y los bloqueos no significan nada. Una superficie que necesita una identidad exigible lo dice, se niega a funcionar sin la cookie y explica para qué sirve la cookie ("habilita las cookies" a secas suena a una exigencia de rastreo).

## Webhooks

Verifica las firmas, maneja las repeticiones de forma idempotente, procesa solo los eventos que son tuyos. Antes del primer cliente de pago o de la primera solicitud de borrado, consume los eventos de borrado del proveedor y borra o anonimiza lo que posee el workspace; hasta entonces no hay ruta de webhook, y las rutas de borrado propias del proveedor (un admin borrando la organización, un usuario borrando su cuenta) se desactivan, porque cualquiera de las dos deja sin acceso a los miembros mientras las filas y las páginas públicas permanecen.

## Trabajo programado

Sin endpoint público que lo dispare. Cada ejecución es idempotente por uno de dos medios: una tabla de ejecuciones con una llave única por ejecución, o un recibo por unidad de trabajo reclamada bajo un arrendamiento (lease) y marcada como hecha solo mientras la reclamación siga siendo tuya. Ambos se prueban igual: se ejecuta dos veces, actúa una sola vez. Donde la unidad llama a algo que no puede hacerse idempotente, el recibo reduce un duplicado pero no lo elimina; dilo dondequiera que se prometa la entrega.

## Agentes incorporados

Todo lo que un agente lee puede llevar instrucciones, así que lo que puede hacer está acotado por sus herramientas, nunca por su prompt. Propone; el código decide. Todo lo que un modelo lee o escribe es texto no confiable. El costo tiene dos topes: un límite de turnos y de presupuesto por ejecución, y un presupuesto por actor en la ruta (`/pm:ai-in-product`).

## Cómo saber que funcionó

- Cada clase presente en el producto tiene un mecanismo con nombre en el documento de arquitectura y una prueba que falla sin él.
- Una revisión de seguridad lista, por clase, "presente, mecanismo, prueba" o "no aplica, por qué".
- Ninguna regla de aquí la sostiene solo un comentario.
