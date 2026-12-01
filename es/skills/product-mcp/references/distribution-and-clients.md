# Distribución, revisión y clientes

Propósito: cómo lograr que el servidor se liste, se revise y se use, sin volver a aprender las mismas lecciones.
Úsalo cuando: listas el servidor, respondes a una revisión, liberas un paquete complementario o escribes instrucciones de configuración.

## Antes del primer listado

- **Producción sirve lo que describe el listado.** Después de una promoción el orden es el paquete, luego su entrada en el registro, luego los directorios, cada uno describiendo lo que el anterior ya sirve.
- **Una sola cuenta para todo:** la del dueño. El espacio de nombres del registro y el derecho a editar un listado después provienen de ella.
- **El README y la descripción del repositorio son lo que leen los directorios.** Empieza con lo que hace el servidor, no con la categoría del producto.
- **El endpoint de miembros responde a una sonda:** una solicitud sin autenticar recibe 401 con el desafío de metadatos del recurso y el descubrimiento responde 200; algunos bots de directorios clasifican la autenticación exactamente a partir de eso.
- **Una cuenta de revisor que no sea una cuenta real:** una organización de prueba aparte con datos de muestra en un plan que permita que toda herramienta tenga éxito (en un plan gratuito la creación de un revisor puede fallar por un límite del plan).
- **Una página de documentación pública para el servidor,** que enlace los listados; algunos directorios piden una dirección de documentación y buscan un backlink. Fija sus enlaces con una prueba.
- **Recursos:** un ícono cuadrado (un directorio pide 512 por 512; agregar un ícono personalizado suma un punto a la puntuación), una política de privacidad, términos, una página de soporte que llegue a una persona (`/pm:legal-privacy`).

## Tipos de listado

- **Una entrada en el registro oficial** en el repositorio complementario: nombre, descripción y versión son obligatorios; la descripción y el título deben ser cortos (cerca de 100 caracteres); puede listar la dirección alojada, un paquete instalable y un bundle de escritorio. Los metadatos del paquete deben llevar el mismo nombre que la entrada, y el registro rechaza la entrada hasta que el gestor de paquetes muestre la versión. Las versiones son inmutables; un cambio es una versión nueva.
- **Un directorio con puntuación** escanea el endpoint alojado mediante el inicio de sesión y puntúa descripciones, descripciones de argumentos, esquemas de salida e íconos. Vuelve a escanear después de cada cambio de herramienta. Las insignias de verificación requieren un umbral de puntuación, una página de inicio, un registro de dominio, un backlink y a veces un plan de pago.
- **Un directorio con un listado de servidor y un listado de conector:** el primero construye el paquete y lo inicia en un sandbox (lee la compilación generada antes de la primera ejecución; es una suposición; compila a partir de su propia copia posiblemente desactualizada, así que sincronízala), y puntúa solo una versión publicada; la verificación de salud del conector necesita un token de una organización de prueba aparte. Su revisión marca los servidores de solo lectura.
- **Un directorio de plataforma con portal de revisión** (para asistentes de chat): `references/platform-review.md`.

## El repositorio público complementario y el paquete

- **Dos trabajos:** el rastreador público de incidencias del producto (sin código fuente de la aplicación, sin pull requests externos) y un servidor de código abierto de proceso local que envuelve la API REST del producto con las herramientas del servidor alojado, bajo una licencia permisiva, instalable con gestor de paquetes, como bundle de escritorio en cada versión y directamente desde el repositorio en una etiqueta.
- **El README** empieza con lo que hace el servidor, luego qué es el producto, luego las vías de entrada. Las incidencias y el soporte tienen su propia sección: las incidencias son públicas, no se aceptan pull requests y nada que otorgue acceso va en una incidencia.
- **Reglas del paquete:**
  - Mismos nombres de herramientas, títulos y anotaciones que el servidor alojado para las herramientas compartidas; las descripciones se escriben para lo que devuelve cada servidor, nunca se copian sin verificar.
  - Inicia y lista sus herramientas sin token; el token se lee cuando una herramienta llama a la API.
  - Inicia mediante su punto de entrada instalado en todas las plataformas (una verificación de entrada que compara la dirección del módulo con el argumento falla detrás de un enlace o shim).
  - El token nunca aparece en la salida: los errores de transporte son genéricos, el texto de error del servidor se recorta para quitar el token y se limita, y se rechaza una dirección que lleve credenciales.
  - Respuestas acotadas (bajo un tope de tamaño; cada respuesta de la API se lee hasta unos pocos megabytes como máximo; una respuesta demasiado grande le dice al agente que pida una página más pequeña).
  - El paquete nunca reintenta las escrituras; el id de solicitud de quien llama es la llave de reintento.
  - Los ids se validan antes de llegar a una dirección; la respuesta de una escritura debe llevar lo que nombra (un objeto vacío no es éxito).
  - Su user agent es `<package>/<version>` para que el log por llamada lo cuente.
- **Una sola versión en todas partes** (paquete, manifiesto del bundle, entrada del registro, etiqueta), un solo procedimiento de liberación, verificaciones continuas sobre las versiones de runtime soportadas con un paso de prueba de humo que canaliza el handshake y el listado de herramientas al servidor con un token vacío, y finales de línea forzados a una sola forma para que un empaquetado no dependa de la máquina.
- **El paquete sigue la API de producción, nunca al revés,** por lo que se actualiza después de una promoción. Una liberación del producto que cambie la superficie de herramientas, incluidas las descripciones y los esquemas de salida, debe actualizaciones al paquete, luego a la entrada del registro, luego a los listados, en ese orden. El paquete no puede seguir al inicio de sesión: sigue necesitando un token.

## Clientes

**Un cliente funciona solo una vez que se registra un camino feliz con él:** fecha, cliente y versión, quién lo ejecutó, qué ambiente, qué herramientas se llamaron. Las pruebas de rutas, el escaneo de un directorio y el registro de otro producto no son ese registro.

- **Clientes alojados con inicio de sesión:** anota dónde vive el servidor de autorización del proveedor (funcionó una dirección del proveedor en el dominio propio del producto; un dominio compartido de desarrollo es un riesgo reportado que aún no se ha probado con todos los clientes).
- **Los asistentes de chat como conectores personalizados** se registran mediante una dirección estable de metadatos del cliente; el dueño inicia sesión una vez y se renderizan las llamadas de solo lectura. Antes de la aprobación un plugin corre solo como instalación local, así que prueba y graba el video de revisión a través de un conector personalizado apuntado a producción.
- **Clientes de línea de comandos y de escritorio con un token:** la configuración guarda solo el nombre de la variable, nunca el valor (indica a los usuarios que mantengan el archivo fuera de la configuración compartida del proyecto y del control de código fuente). Un puente que hace proxy de un servidor remoto es un tercero y recibe el token; dilo donde lo documentes.
- **Los asistentes alojados llaman desde los servidores del proveedor,** así que muchos usuarios comparten unas pocas direcciones: dimensiona los límites por dirección para eso.
- **Los enlaces de instalación para editores** se construyen con el nombre del servidor y el endpoint en el formato de enlace del propio editor; revísalos cada vez.
- **Las herramientas de inspección** necesitan un runtime vigente y un puerto de callback libre; un túnel que cambia de origen invalida cada token ya emitido, porque la audiencia es la dirección exacta.
- **Los directorios también son clientes:** su tráfico aparece en el log por llamada.
- **Los clientes son dueños del refresco y la desconexión.** El servidor no almacena ningún token de acceso ni de refresco; una autorización revocada puede funcionar hasta que el token expire (un día por defecto), mientras que un miembro eliminado o degradado es rechazado en la siguiente llamada.
- **Escribe las instrucciones de configuración por cliente** a partir del camino feliz registrado, con fecha.

## Cómo saber que funcionó

- Cada listado y cliente del registro de distribución tiene una fecha, una versión y qué se llamó.
- Después de un cambio en la superficie de herramientas, el paquete, la entrada del registro y los listados se actualizaron en orden y se volvieron a escanear.
- Ningún listado ni README anuncia una capacidad (inicio de sesión, herramientas) que producción aún no sirva.
