# Directorios: listados que construyen servidores, directorios de conectores, catálogos y listas

Propósito: las reglas de los listados que construyen o sondean tu servidor, los directorios de conectores, los catálogos de contenedores, las listas curadas y los índices, y el orden de actualizaciones tras un cambio de herramientas.

Úsalo cuando: listas en uno de estos o actualizas listados tras un cambio de herramientas. La tabla de tipos, el registro oficial y el directorio puntuado están en `references/directories-and-registries.md`.

## Directorio que construye servidores

- **Dos listados:** el servidor (construido desde el repositorio) y el conector (el endpoint alojado, identificado por el nombre del registro).
- **El listado de servidor construye el paquete y lo inicia en un sandbox,** y sus verificaciones solo necesitan que arranque y responda a la introspección. Por eso el paquete debe arrancar y listar sus herramientas sin credenciales; un token solo se necesita cuando se llama a una herramienta.
- **La compilación generada es una suposición; léela antes de la primera compilación.** Un comando de instalación supuesto para el gestor de paquetes equivocado, y un comando de inicio sin el subcomando de servidor del CLI (un CLI de varios comandos iniciado sin él simplemente termina, así que el directorio no encontró herramientas y no puntuó ninguna) son fallas reales. Reproduce la compilación antes de confiar en ella: en un contenedor limpio, clona, ejecuta los pasos de compilación, ejecuta el comando y envía por pipe el handshake, la notificación initialized y la solicitud de listado de herramientas.
- **Compila desde su propia copia del repositorio, que puede estar desactualizada.** Un "pinned commit" vacío significa el último commit que conoce, no tu head; usa la acción de sincronización.
- **Una prueba de compilación aprobada no es un release.** Las herramientas y la coherencia se puntúan solo para un release publicado hecho por su acción de compilación y release; las puntuaciones llegan minutos después. Hay release automático en cada release del repositorio.
- La verificación de conector usa un perfil de prueba con un token de una organización de prueba. Puntúa cada definición de herramienta, de menor a mayor en guía de uso, y señala "only read operations". Una puntuación de mantenimiento sube con CI en varias versiones de runtime, actualizaciones de dependencias, escaneo de código, alertas de vulnerabilidades, una incidencia de bienvenida fijada, una licencia reconocida y releases semver (no prereleases).
- **Manejar sus páginas de administración** necesita el inicio de sesión del dueño: usa un navegador en el que el dueño haya iniciado sesión y conéctate a él por su puerto de depuración. Sus campos de compilación pueden ser editores de código: selecciona todo, borra e inserta texto en lugar de teclearlo, y luego lee de vuelta los valores de los campos ocultos antes de liberar.

## Directorio de conectores de asistentes

Requisitos que esperar: un servidor HTTPS remoto; inicio de sesión; un título y un hint de solo lectura o destructivo en cada herramienta; cada herramienta llamada una vez como conector personalizado antes de la confirmación del portal; una dirección de documentación, política de privacidad, un contacto de soporte que alguien lea, un ícono; una cuenta de revisor completamente poblada con instrucciones paso a paso; un nombre, una frase, descripción, categorías, casos de uso, prerrequisitos y un slug permanente. El portal señala las herramientas sin títulos antes de aceptar. Hasta que esté en vivo su página no muestra números. Si los revisores objetan los hints, la alternativa es marcar los creates como destructivos (`references/tools.md`).

## Catálogo de contenedores, listas curadas e índices

- **Catálogo de contenedores:** un pull request que agrega una definición, un readme y una lista de herramientas; una entrada remota nombra el transporte, la dirección y un header de autorización alimentado por secretos, un ícono cuadrado y archivos limpios según el formateador. Las credenciales de prueba van por su propio formulario, nunca por el pull request. Las revisiones pueden ser lentas; una entrada escrita antes de que existiera el inicio de sesión describe solo el header bearer, así que actualízala.
- **Listas curadas:** una lista de servidores instalables quiere el paquete, un listado aprobado en un directorio que construye servidores y su badge de puntuación: haz eso primero, luego el pull request (uno abierto antes de tiempo se topó con un bot que pedía una puntuación). Una lista hermana de servidores remotos marca cada entrada como none, key o sign-in, y un bot sondea el endpoint; un 401 se lee como inicio de sesión. Las listas quieren lo que hace el servidor, no por qué comprarlo: una frase neutral. Revisa la fecha del último merge; cientos de solicitudes abiertas y ningún merge significa que no habrá respuesta.
- **Los índices con formularios de incidencias** pueden redactar y hacer merge de su propia solicitud el mismo día; lee los metadatos que generan (un token bearer para un servidor con inicio de sesión es un error típico). **Los bots agregan servidores sin que se les pida** a partir de listas; reclama la entrada.
- **Por formulario:** dirección del repositorio más configuración. Algunos marketplaces están inactivos o no tienen una vía de envío verificada.

## Después de un cambio de herramientas

Un cambio de descripción o de esquema es un cambio de superficie. Tras la promoción, en orden:

1. El paquete y su entrada del registro (`references/companion-package.md`).
2. Directorio puntuado: rescanea. Directorio que construye servidores: actualiza las descripciones del servidor y del conector después de que el dueño apruebe el texto nuevo, sube la versión fijada del paquete si la compilación lo instala y confirma que existe un release nuevo. Directorio de plugins de asistentes tras la publicación: el despliegue basta porque escanea a diario y mantiene vigente la definición anterior de una herramienta cambiada hasta que el cambio pase (`references/assistant-platform-after-publication.md`).
3. La página pública de documentación del producto, el contrato de la API y la página de privacidad si cambió un campo devuelto.
4. El registro de distribución y el rastreador del dueño.

## Cómo saber que funcionó

- Una compilación en contenedor limpio reprodujo la compilación generada antes de su primera corrida.
- Una solicitud a una lista curada se abrió solo después de que pasara el listado prerrequisito.
- Tras un cambio de herramientas, el paquete, la entrada y los listados se actualizaron en orden y se rescancearon.
