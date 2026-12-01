# Identity: la suite de navegador con sesión real

Propósito: la parte del proveedor de identidad de una suite de navegador con sesión real: global setup por forma, inicio de sesión, locators y reglas surgidas de bugs. Extiende `references/identity-production.md`.

Úsalo cuando construyas o depures la suite con sesión iniciada. Los encabezados y keys están en `references/identity-headers-and-public-keys.md`; las trampas están en `references/identity-gotchas-and-records.md`.

## La suite autenticada

Corre una instancia de desarrollo real y una sesión real: inicio de sesión mediante el componente propio del proveedor, las pantallas propias del miembro, una cuenta por rol en una organización (forma de organización) y el público anónimo junto a ellas. Solo simula el correo, usando correos con subdirección de prueba y un código fijo. Dos variables, un valor por definir: un correo de prueba con la subdirección de prueba, y el código de verificación que acepta una instancia de desarrollo mientras el modo de prueba está activo. Toda otra cuenta se deriva de la primera, así que no hay buzón ni persona real. Ninguna está en el schema de la app; la suite las verifica. Usa solo instancias de desarrollo y cuentas de prueba, nunca las credenciales de un usuario real, nunca producción.

**Global setup, forma de organización.** Antes de que se abra cualquier navegador: obtén el testing token del proveedor (la protección contra bots rechaza a un navegador headless sin él); crea los usuarios de prueba si faltan; crea una organización para cada uno y déjala más allá de la tarea de elegir organización (la membresía obligatoria hace que una sesión sin organización quede pendiente, tratada como sin sesión); da a cada rol secundario su membresía en la organización del primer admin para que miembros reales con poderes distintos ejerciten la matriz; elimina todo lo que esas cuentas posean. El teardown lo elimina de nuevo. Una corrida parte de cero y no deja nada, y correrla dos veces seguidas es la verificación.

**Global setup, forma individual.** Rechaza arrancar a menos que el correo de prueba lleve la subdirección y estén definidos el código y la secret key; obtén el testing token; encuentra al usuario mediante la API del backend y créalo si falta, omitiendo contraseña y verificaciones legales. Sin organización, sin tarea, sin segundo rol. Nunca crea la fila del workspace: la costura de sesión lo hace al verlo por primera vez, el camino que sigue un usuario real. El reinicio aún no está comprobado en esta forma; una suite cuyas aserciones dependen de filas que dejó una corrida anterior elimina lo que posee el workspace de prueba en el setup y en el teardown.

**Inicio de sesión.**
- Inicia sesión mediante el componente de inicio de sesión propio del proveedor, no un helper que lo evada: esta suite tiene que darse cuenta cuando el componente deja de funcionar.
- Espera el evento "prepare first factor" antes de llenar el código, nunca a que aparezca el campo: la caja se renderiza mientras el código aún se está enviando.
- Después de cada navegación espera a que cargue el cliente del proveedor antes del primer clic. Envuelve el goto del fixture para que ninguna prueba pueda olvidarlo. El token de sesión almacenado para entonces está vencido hace mucho y el script lo reemplaza una vez cargado; una acción de servidor enviada antes responde sin sesión.
- Registra cualquier respuesta de acción de servidor que lleve un encabezado de estado de autenticación sin sesión y lanza un error en afterEach. Eso nombra el rechazo silencioso de una instancia de desarrollo; no lo previene.
- Afirma la puerta de entrada: el inicio de sesión aterriza directamente en el inicio del miembro; una visita con sesión a la landing se queda; una solicitud sin sesión al inicio del miembro aterriza en el inicio de sesión con un parámetro de redirección.

**Capturas de pantalla.** Un token de inicio de sesión (API del backend, por usuario de prueba) abierto como parámetro de ticket en la URL de inicio de sesión permite que un crawl de captura entre a una cuenta de prueba de desarrollo. Córrelo después del global setup, con el testing token, como un usuario que ya aterrizó más allá de la tarea de elegir organización (un crawl headless no puede terminarla, así que una sesión pendiente significa que el setup no corrió y el crawl se detiene). El token es una credencial: mantenlo fuera del chat, de los traspasos y de los commits.

**Locators.** La redacción del proveedor se carga desde su CDN en tiempo de ejecución y no está en tu árbol, así que no es contrato: un release reformula un botón y todo locator de texto falla contra un producto que funciona, sin nada en el control de versiones que lo explique. Localiza los controles por clase de element-key, las mismas keys a las que apunta el ajuste de apariencia, y mide las keys, clases de estado y superficies pintadas de un proveedor desde el DOM renderizado, nunca desde tipos, documentación o nombres. Por debajo de su breakpoint el perfil de la organización oculta la navegación en lugar de desmontarla; abre primero el menú y limita la búsqueda a elementos visibles.

**Reglas surgidas de bugs.**
- Un worker de navegador hereda el entorno del proceso que lo generó y nada posterior, así que obtén el testing token en el global setup, no en un proyecto de setup.
- Un inicio de sesión que tiene éxito mientras la espera de la URL del miembro agota el tiempo es el síntoma de cuentas que no aterrizaron más allá de la tarea de elegir organización.
- Descarta primero el modo de prueba cuando la suite con sesión se pone roja en el inicio de sesión mientras la suite pública está en verde: con él apagado el proveedor envía por correo un código real y todo inicio de sesión se estanca en el paso del código con "incorrect code", mientras el usuario y las keys se ven bien. El testing token es protección contra bots, no modo de prueba.
- Corre las suites con sesión y visual una a la vez: comparten cuentas de prueba y cada una restablece lo que poseen.
- Nunca crees un cobro real; revisa un nivel de pago a mano una vez con la tarjeta de prueba.

Terminado cuando la suite con sesión pasa dos veces seguidas, la suite pública sigue pasando sin ninguna variable de prueba, los documentos de pruebas y el mapa de cobertura describen lo que existe, y el documento de permisos contiene una matriz que el dueño pueda leer más una sección de "aún no implementado" que él crea. Da forma al recorrido para uso real: una secuencia con más de un actor al mismo tiempo (un miembro en un escritorio y el público anónimo en teléfonos en una misma sala).

## Cómo saber que funcionó

- La suite con sesión pasa dos veces seguidas y falla ruidosamente cuando el modo de prueba está apagado o se rechaza una acción de servidor.
- La suite pública pasa sin ninguna variable de prueba definida.
- Los locators usan clases de element-key, nunca la redacción del proveedor.
