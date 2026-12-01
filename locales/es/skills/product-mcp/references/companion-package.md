# El repositorio público complementario y el paquete local

Propósito: operar el repositorio público que aloja el rastreador de incidencias del producto y el servidor de código abierto de proceso local que envuelve la interfaz REST del producto: README, reglas del paquete, una sola versión en todas partes, procedimiento de release, CI.

Úsalo cuando: el dueño eligió un repositorio complementario (`/pm:app-lifecycle` dice cuándo proponerlo) y construyes, liberas o actualizas el paquete. Los listados están en `references/directories-and-registries.md`. El procedimiento de release, el CI y lo que un release del producto debe están en `references/companion-package-release.md`.

## Qué es

- **Dos funciones:** el rastreador público de incidencias del producto (sin código fuente de la aplicación, sin aceptar pull requests externos) y un **servidor de código abierto de proceso local (stdio) que envuelve la interfaz REST** con las herramientas del servidor alojado, bajo una licencia permisiva y una versión mínima de runtime declarada.
- **Tres formas de instalar:** el gestor de paquetes, un bundle de escritorio adjunto a cada release, y directamente desde el repositorio en un tag de versión.
- **Sus propias instrucciones para el asistente** contienen las reglas y el procedimiento de release del paquete y no dicen nada sobre la aplicación privada más allá de su interfaz pública.
- **Estructura:** el cliente REST (lecturas, acciones, paginación, cualquier texto que construyan las herramientas); el servidor (herramientas, mapeo de errores, el tope de tamaño de respuesta); pruebas sin red; el manifiesto de escritorio; el archivo de entrada del registro; un script de bundle; un archivo de mantenedor para directorios; un archivo de ignorados para el bundle; atributos de finales de línea; CI y actualizaciones de dependencias.

## El README

- Abre con lo que hace el servidor, luego qué es el producto, luego las formas de entrar (iniciar sesión en el servidor alojado, el servidor alojado con un token, el paquete local).
- Dice lo que el servidor no puede hacer, a partir de la lista de nunca expuesto del producto.
- Una tabla de herramientas por tipo (lecturas, escrituras) que coincida con las herramientas del servidor.
- **Incidencias y soporte en una sección propia:** las incidencias son públicas, los pull requests no se aceptan, y nada que otorgue acceso va en una incidencia (un README dijo una vez a los usuarios que publicaran un código de sala, lo que permite a cualquiera unirse; envía esos datos por la página de soporte).
- Badges para la tarjeta del directorio y el CI; enlaces de instalación de un clic sin probar hasta que alguien registre una corrida (`references/client-setup.md`); una incidencia de bienvenida fijada sobre cómo reportar un error.

## Las reglas del paquete

- **Mismos nombres, títulos y anotaciones de herramientas que el servidor alojado para las herramientas compartidas.** Las descripciones se escriben según lo que devuelve cada servidor; nunca copies una de uno a otro sin verificar (un paquete cuya lectura devuelve un solo documento de texto sin ids debe enviar al modelo a su propia lectura para obtener ids, no a un resultado estructurado y paginado que no tiene).
- **Arranca y lista sus herramientas sin token;** el token se lee cuando una herramienta llama a la interfaz. Las verificaciones de los directorios lo arrancan sin credenciales reales, y lo mismo hace el paso de humo del CI.
- **Arranca mediante su punto de entrada instalado en todas las plataformas.** Los gestores de paquetes inician un punto de entrada a través de un enlace en algunos sistemas y de un shim en otros. Una verificación de entrada que compara la dirección del módulo con el argumento nunca coincide a través de un enlace (una primera versión no hacía nada en dos sistemas mientras una prueba en un solo sistema pasaba); compara rutas reales resueltas.
- **El token nunca aparece en la salida.** Los errores de transporte se reportan de forma genérica (pueden citar headers); al texto de error del servidor se le corta el token y se limita (unos 500 caracteres); una dirección base que lleve usuario o contraseña se rechaza antes de cualquier solicitud y nunca se repite (su origen sí, en el error de una respuesta que no es de la interfaz del producto). Las pruebas fijan cada una.
- **Respuestas acotadas:** una respuesta bajo un tope de tamaño (la biblioteca del protocolo rechaza unos diez megabytes), cada respuesta de la interfaz leída hasta unos pocos megabytes como máximo; una respuesta demasiado grande le dice al agente que pida una página más pequeña.
- **El paquete nunca reintenta las escrituras;** el id de solicitud de quien llama es la clave de reintento.
- **Valida los ids antes de que lleguen a una dirección** (por ejemplo identificadores en el formato que usa la interfaz).
- **La respuesta de una escritura debe llevar lo que nombra:** un objeto vacío no debe contar como una sala o encuesta creada.
- **Su user agent es `<package>/<version>`,** para que el log por llamada del producto lo cuente.
- La documentación mantiene el token fuera del historial del shell (pídelo en silencio); una anulación de dirección base para una instalación autoalojada acepta direcciones seguras, y las inseguras solo para loopback.

## Una versión en todas partes

La versión vive en el manifiesto del paquete, su archivo de bloqueo (nivel superior y la entrada del paquete raíz), el manifiesto de escritorio, la entrada del registro (su propia versión, la versión del paquete y la dirección del bundle) y el pin de tag del README. **El script de bundle se niega a empaquetar hasta que todos coincidan,** empaqueta con una herramienta de bundle fijada a una versión exacta, y escribe el SHA-256 del bundle en la entrada del registro. **Un script verify-release** descarga el asset del release y compara su hash con la entrada, luego verifica que el gestor de paquetes muestre la versión con el campo de nombre de registro correcto. Cada uno de estos derivó, o casi, en un día de release antes de que existiera el script.

## Cómo saber que funcionó

- El script de bundle se niega a empaquetar ante una discrepancia de versión, y verify-release compara el hash del asset y el campo de nombre de registro.
- El paquete publicado, instalado en un contenedor limpio en otro sistema, lista las herramientas esperadas con un token vacío.
- Ningún release se etiquetó antes de que su ronda de revisión independiente quedara limpia.
