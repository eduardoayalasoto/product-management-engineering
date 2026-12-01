# Identity: content security policy, encabezados y keys públicas

Propósito: cómo se producen y se prueban la content security policy y los encabezados de respuesta, y cómo se validan en el schema las keys públicas y secretas.

Úsalo cuando configures encabezados de respuesta, una política con nonce o la validación de keys. La suite está en `references/identity-signed-in-test-suite.md`.

## La content security policy y los encabezados de respuesta

Toda app necesita un encabezado de política (`/pm:access-control`). Toma la política con nonce del middleware del proveedor de identidad, nunca una escrita a mano: el middleware escribe una política que sus propios scripts satisfacen, mientras que una escrita a mano tiene que mantenerse al día con cada origen desde el que carga el inicio de sesión. Configura el modo estricto con frame-ancestors none, object-src none, base-uri self e img-src self más data (el proveedor los fusiona con los suyos). La fuente de imágenes data está ahí por el propio proveedor: los componentes de inicio de sesión y registro dibujan un SVG en línea que la política por defecto rechazaba con un error de consola en cada visita; una prueba de navegador carga ambos y falla ante cualquier rechazo de la política. El modo estricto emite un nonce por solicitud con strict-dynamic; los scripts del propio framework lo llevan porque la política también se establece en los encabezados de la solicitud que él lee. Un nonce necesita renderizado dinámico, que las páginas de la app ya tienen.

- Un origen de terceros se une a las directivas solo una vez que su integración está conectada (la analítica sin cookies añade sus orígenes de connect e imagen una vez que se define un id de proyecto).
- Encabezados estáticos en cada ruta: nosniff; política de referrer strict-origin, para que ninguna página entregue su ruta y query (un id, un ticket de invitación) a la siguiente, nunca no-referrer, que hace que el navegador envíe un origen nulo; denegación de frames.
- Una superficie que debe enmarcarse recibe su propia política y rama en el proxy, nunca un hueco en la general. Un documento de landing estático independiente recibe su propia política como encabezados estáticos, admitiendo solo las fuentes que usa (`/pm:analytics`).
- Prueba los encabezados sobre respuestas crudas de la landing y de una página alcanzada por un id: frame-ancestors none y strict-origin en ambas; en cada respuesta que lleve la política del proveedor hay un nonce presente y dos solicitudes reciben nonces distintos. Un producto una vez aplazó su política creyendo que debía escribir una que reconociera nonces por sí mismo; el middleware es esa política. El middleware también corre en la landing, así que un navegador con un token vencido recibe una redirección de refresco o handshake antes de que se renderice cualquier página; solo una página fuera de él evita eso, y pierde la política con nonce.

## Keys públicas y el schema

Publishable key: se necesita en el build, se compila dentro del bundle, riesgo bajo. Secret key: crítica. El schema verifica la forma de cada key y toda key con prefijo público rechaza un valor con forma de secreto, en el build, con una prueba de que el mensaje no contiene el secreto; un host que aísla los secretos del build igual valida la mitad pública en el build. Nada en el proveedor o el framework impide pegar una secret key en la variable publishable, y ambas keys están una junto a la otra en una misma página del dashboard y se pegan a mano; si alguna vez un build o servidor de desarrollo corrió con ella, rota la key. La redirección de inicio de sesión del servidor lee una variable pública dedicada con la URL de inicio de sesión, no el ajuste del proveedor; defínela o redirige tú mismo, o una instancia de desarrollo es enviada al portal alojado del proveedor. Otras variables: el secreto del webhook (vacío hasta que se necesite), el correo y el código de prueba (solo para pruebas; el código es la contraseña de todas las cuentas de prueba, así que cambia el valor por defecto).

## Cómo saber que funcionó

- Las respuestas crudas muestran un nonce por solicitud, denegación de frames y política de referrer strict-origin en la landing y en una página alcanzada por id.
- Un valor con forma de secreto en una variable pública hace fallar el build y el mensaje no contiene el secreto.
- La variable de redirección de inicio de sesión está definida para que el desarrollo nunca sea enviado al portal alojado del proveedor.
