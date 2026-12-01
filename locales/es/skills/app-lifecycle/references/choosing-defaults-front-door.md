# Elegir valores por defecto, continuación: la puerta de entrada sin sesión y las páginas legales

Propósito: Dos valores por defecto sobre el lado público del producto: una puerta de entrada que no lee sesión, con un home de miembros separado, y páginas legales que existen antes de pedirle algo al primer desconocido.

Úsalo cuando construyas la página de aterrizaje, el encabezado público, la página de destino del inicio de sesión o las páginas legales, o cuando quieras desviarte de esos valores por defecto. Los demás valores por defecto están en `references/choosing-defaults.md` y `references/choosing-defaults-sharing-and-operations.md`.

## La puerta de entrada no lee sesión; los miembros tienen su propio home

La página de aterrizaje y cada página pública (legal, precios, cualquier cosa que un desconocido pueda abrir) se renderizan igual para todos y no leen sesión: nada debajo de ellas llama a la lectura de sesión, y el provider raíz toma el nonce de la solicitud pero nunca una bandera dinámica, que metería el estado de autenticación en el HTML de cada página. Un visitante con sesión iniciada que llega a la página de aterrizaje se queda ahí.

El home de miembros es su propia ruta (`/dashboard` salvo que el producto nombre otra). Llama ella misma a la costura de sesión (la verificación está en la página, nunca solo en un layout), envía a un visitante sin sesión al inicio de sesión con una redirección de regreso a sí misma, y es donde aterrizan el inicio de sesión y el registro. En la forma individual, la fila del espacio de trabajo se crea en la primera visita ahí, nunca en la página de aterrizaje.

Forma: un solo layout raíz (varios recargarían la página entre ellos); un grupo de rutas públicas cuyo layout contiene el encabezado y el pie de página públicos y no lee nada; un grupo de rutas de la app cuyo layout contiene el botón de usuario (y el selector de organización en la forma de organización), con cada página debajo verificando por sí misma. El encabezado público tiene un solo botón hacia el home de miembros, un ancla simple: un enlace con prefetch por defecto ejecutaría código de miembros en cada vista de la página de aterrizaje, y la analítica necesita una carga completa de página al salir de ella. Un pequeño componente de cliente lo etiqueta a partir de la cookie de actividad de cliente del proveedor (presente y ni vacía ni cero se lee como sesión iniciada); el servidor renderiza la etiqueta de sin sesión, así que el botón funciona sin JavaScript. La etiqueta es una suposición que no se usa para nada más: una cookie vencida dice «con sesión» y el home de miembros envía a la persona al inicio de sesión sin costo.

En un framework renderizado en servidor la página de aterrizaje no es estática y esta regla no la vuelve estática: la política de nonce y la cookie de tema renderizan cada página por solicitud. Lo que elimina es el trabajo de página que depende de la sesión (llamadas al proveedor y escrituras del espacio de trabajo que una costura de sesión en el layout raíz puede poner antes del primer byte). No prometas una ganancia de velocidad para quien no tiene sesión: sin cookie de sesión la lectura era local en la medición, y las demás razones son arquitectónicas. Queda una espera: el middleware del proveedor todavía se ejecuta en la página de aterrizaje para escribir la política, y un navegador con un token vencido recibe primero una redirección de refresco o de handshake.

Rechazado: redirigir a los visitantes con sesión desde la página de aterrizaje (en el proxy es autorización por ruta, en la página es la lectura de sesión que esta regla elimina, en el cliente la página parpadea y salta); un enlace «Iniciar sesión» junto a un enlace «Dashboard» (dos href hacen costosa una suposición equivocada).

Pruebas que lo fijan: una guarda de código fuente que verifique que nada bajo las rutas públicas ni el layout raíz importa la API de sesión del servidor, la costura de sesión ni el componente de sesión iniciada, y que el provider raíz no tiene bandera dinámica (y, una vez activa la analítica, que los archivos alrededor de la página de aterrizaje importan la biblioteca de cliente del proveedor solo a través del provider raíz); una prueba unitaria del parser de la cookie (nombres simples y con sufijo, cero, vacía, ausente); en la suite de navegador pública, la página de aterrizaje se renderiza con y sin cookies del proveedor y con JavaScript apagado, sin redirección; en la suite autenticada, el inicio de sesión aterriza en el home de miembros, una visita con sesión a la página de aterrizaje se queda, y una solicitud sin sesión al home de miembros aterriza en el inicio de sesión con un parámetro de redirección.

Razón: el primer render de un desconocido no debe esperar al proveedor ni a la base de datos para decidir qué mostrar cuando es lo mismo para todos, y un miembro obtiene una dirección que es suya. Reabrir: nunca para la lectura de sesión. Una página de aterrizaje estática o en caché de CDN reabre la política de nonce y el tema leído en servidor; sacar la página de aterrizaje del middleware del proveedor reabre de dónde viene la política de nonce. Indica cuál en la sección de producto.

## Páginas legales antes de pedirle algo al primer desconocido

Cada oración en ellas se verifica contra el código, incluido que describan solo lo que corre hoy, nunca una etiqueta o un trabajo por venir. Un primer deploy que solo abre el equipo no es ese momento; las páginas llegan con la puerta de entrada (etapa 8), y la URL del deploy no se comparte con nadie antes de eso (`/pm:legal-privacy`).

Razón: una página que promete una eliminación que el código no hace es la que lee el asesor legal de un cliente. Reabrir: vuelve a verificar las promesas cada vez que cambie el comportamiento que describen.

## Cómo saber que funcionó

- La página de aterrizaje se renderiza idéntica con y sin sesión, con JavaScript apagado, y el código de miembros nunca se ejecuta en ella.
- El inicio de sesión aterriza en el home de miembros y una solicitud sin sesión ahí aterriza en el inicio de sesión con una manera de volver.
- Cada oración de las páginas legales coincide con lo que el código hace hoy.
