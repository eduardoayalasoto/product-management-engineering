# Elegir valores por defecto y cuándo desviarse

Propósito: Un producto nuevo parte de estos valores por defecto; propónlos en lugar de volver a derivarlos. Un producto puede reabrir uno si registra en su sección de producto que se activó el disparador de esa elección, qué la reemplaza y una entrada fechada en el registro de decisiones con las opciones y el razonamiento. Un valor por defecto no es una afirmación de que el producto ya lo tiene construido.

Úsalo cuando propongas las elecciones iniciales de un producto o alguien quiera desviarse de una. Lee la entrada completa antes de reabrir: la razón suele ser que la alternativa obvia ya se probó. Los valores por defecto de diálogos y tema están en `references/choosing-defaults-ui-primitives.md`; compartir, límites de tasa, monitoreo, analítica, puerta de entrada y legales están en `references/choosing-defaults-sharing-and-operations.md` y `references/choosing-defaults-front-door.md`. Cada entrada da la regla, su razón y cuándo puede reabrirse; los mecanismos suponen un framework web renderizado en servidor con una política de contenido basada en nonce, un proveedor de identidad alojado con organizaciones y facturación, y una base de datos relacional alojada.

## De un vistazo

| Valor por defecto | Reabrir cuando |
|---|---|
| Todo espacio de trabajo es una organización | un producto para usuarios individuales declara la forma individual |
| La administración de la organización permanece en el modal propio del proveedor de identidad | nunca |
| Tabla propia del proveedor de facturación y un solo archivo de facturación; capacidades desde un módulo de plan; ningún literal de moneda en el código | la página de aterrizaje imprime sus propias tarjetas de plan desde ese archivo cuando la tabla sin sesión del proveedor no puede mostrar lo que vende un plan, y siempre (donde se muestren planes) una vez que la página de aterrizaje lleve una etiqueta de analítica |
| Una primitiva nativa de capa superior para diálogos y popovers | nunca |
| Tema leído desde una cookie propia en el servidor | una paleta omite el segundo conjunto de tokens, no las pruebas |
| Imágenes para compartir basadas en archivo, verificadas sobre la respuesta cruda | nunca |
| Polling, no tiempo real | la queja es el retraso de cinco segundos |
| Dos reglas por IP en el edge solo para POST, una por superficie | ninguna superficie pública de escritura necesita más de una |
| Monitoreo externo propuesto después del go-live, cubriendo cada runtime | el dueño ya usa otro servicio; amplía cuando llegue el seguimiento de errores |
| Analítica de comportamiento sin cookies, apagada sin id de proyecto | cualquier cookie no esencial trae el banner |
| Puerta de entrada sin sesión, un home de miembros separado | nunca para la lectura de sesión |
| Páginas legales antes de pedirle algo al primer desconocido | vuelve a verificar las promesas cada vez que cambie el comportamiento |

## El stack por defecto, en términos neutrales

Un framework web renderizado en servidor con código tipado; una capa CSS de utilidades más el kit de componentes propio del producto; un conjunto de íconos fijado en versión; una base de datos relacional alojada; un proveedor de identidad alojado (usuarios, más organizaciones y facturación según declare la forma); un host de build por git push que sirve el edge público; un segundo host de larga duración solo cuando el producto ejecuta un runtime de agentes que lanza un subproceso que un host de funciones no puede correr, o cuando la ejecución de un agente excede el límite de tiempo de la función (`/pm:ai-in-product`); un proveedor de modelos cuando el producto embebe agentes; un proveedor de DNS con el proxy apagado para cada nombre que sirve el host de la app y para los registros del proveedor de identidad (un origen que guarda su propio certificado, como un host de estado o un worker, puede pasar por proxy, y solo los nombres con proxy reciben esa protección); primero los correos propios del proveedor de identidad y después un servicio de correo transaccional para el correo de la app (`references/transactional-email.md`); una herramienta de analítica de comportamiento sin cookies (no para un producto dirigido a menores de 18 años); un seguimiento de errores nombrado y sin conectar hasta que se active su disparador; un servicio de disponibilidad, con una página de estado pública que el dueño confirma antes de que exista; un ejecutor de pruebas unitarias más un ejecutor de pruebas de navegador.

## Todo espacio de trabajo es una organización

La membresía es obligatoria; un usuario solo es una organización de uno y nunca necesita conocer la palabra. Razón: una clase de espacio de trabajo, un conjunto de roles, una pestaña de facturación. Costo: una tarea de onboarding frente a la app, y el inicio de sesión sin interfaz debe llevar las cuentas de prueba más allá de ella.

Reabrir: un producto para usuarios individuales declara la forma individual, con la fila del espacio de trabajo ligada al usuario. Eso mantiene al producto ligado a su propia fila, de modo que un cambio posterior a organizaciones cambia la llave de una sola fila en lugar de cada tabla de dominio, y no necesita administración de organización, segundo rol ni tarea de onboarding. Un producto con equipos sigue siendo una organización; uno individual también puede serlo. La forma individual se construyó una vez sin facturación, así que un producto que cobra sigue siendo una organización hasta que los planes de usuario estén probados (`references/product-shapes.md`).

## La administración de la organización es el modal propio del proveedor

En la forma de organización, ábrela desde la llamada de perfil del proveedor o su selector de organización, nunca desde una página que construya el producto. Su pestaña de miembros invita con cualquier rol que defina la instancia, incluidos los roles personalizados. Lo que le falta al modal se agrega como una página personalizada dentro de él, cuyos datos se mueven solo a través de server actions que vuelven a resolver al solicitante y reverifican el permiso bajo el cual se muestra la página.

Razón: los componentes del proveedor son la superficie; se visten, nunca se reconstruyen. Un formulario de invitación hecho a mano se retiró una vez que el selector de roles del proveedor ofreció el rol personalizado. Reabrir: nunca; la forma individual no tiene organizaciones que administrar.

## Los precios son la tabla del proveedor, con sus planes en un solo archivo

Siempre que un producto con forma de organización cobra, el checkout es la tabla propia del proveedor en la página pública de precios, incluso sin sesión. Sin sesión renderiza tarjetas con precios y sin botones, así que la página aporta su propio llamado a la acción. Los planes, las funciones y los precios viven en un solo archivo de facturación en el repositorio, aplicado a cada instancia por la herramienta del proveedor y releído por una prueba que falla ante cualquier divergencia. Un resumen renderizado en servidor sobre la tabla deriva cada capacidad de un módulo de plan, y una prueba unitaria rechaza cualquier literal de moneda en el código de la aplicación. Los planes viven en la pestaña de organización.

Razón: un precio se escribe una vez, en el archivo que aplica el proveedor; el panel no puede divergir del archivo sin que se note (una prueba de relectura se puso en rojo en el momento en que el archivo y la instancia discreparon en una etiqueta).

Reabrir: la página de aterrizaje puede imprimir sus propias tarjetas de plan cuando la tabla sin sesión oculta la mayoría de las funciones o no trae botón, y debe hacerlo una vez que lleve una etiqueta de analítica, siempre que cada nombre, precio y línea visible se lea del archivo de facturación y la prueba de relectura se cumpla. El checkout sigue siendo la tabla del proveedor. El tipo de pagador organización de la tabla: nunca mientras la membresía sea obligatoria (una organización paga, incluida una de uno; un plan de la pestaña de usuario es inalcanzable entonces). Sin facturación no hay tabla de precios ni código de entitlements. En la forma individual pagaría el usuario, en la pestaña de planes de usuario, que todavía no está construida.

## Cómo saber que funcionó

- La sección de producto lista «Ninguno» o cada valor por defecto reabierto con su disparador, su reemplazo y una entrada fechada en el registro de decisiones.
- Una guarda de código fuente o una prueba fija cada valor por defecto que el producto conserva.
- Nadie vuelve a discutir un valor por defecto sin señalar su disparador.
