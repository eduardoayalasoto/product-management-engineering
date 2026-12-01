# Directorios, registros y catálogos

Propósito: qué exige, puntúa o rechaza cada tipo de listado, y cómo mantener los listados al día. Los directorios cambian sus reglas sin aviso: relee la página de cada uno antes de enviar, registra la fecha y corrige este archivo cuando discrepe.

Úsalo cuando: eliges dónde listar el servidor, preparas un envío, respondes a una puntuación de escaneo o actualizas listados tras un cambio de herramientas. El empaquetado está en `references/companion-package.md`; los portales de revisión de plataforma están en `references/platform-review.md` y en los archivos assistant-platform. Los listados que construyen servidores, los directorios de conectores, los catálogos, las listas curadas y el orden de actualización están en `references/directories-server-building-and-lists.md`.

## Antes del primer listado

- **Producción sirve lo que describe el listado.** Tras una promoción el orden es el paquete, luego su entrada del registro, luego los directorios, cada uno describiendo lo que el anterior ya sirve. El README de un paquete anuncia el inicio de sesión solo cuando el inicio de sesión ya está activo en producción.
- **Una cuenta para todo:** la del dueño. El namespace del registro y el derecho a editar un listado después vienen de ella. Verifica con qué cuenta tiene sesión una línea de comandos antes de cualquier publicación.
- **El README y la descripción del repositorio son lo que leen los directorios:** abre con lo que hace el servidor, no con "rastreador de incidencias".
- **El endpoint de miembros responde a una sonda:** una solicitud sin autenticar recibe 401 con el desafío de metadatos de recurso, y los documentos de descubrimiento responden 200. El bot de una lista clasifica la autenticación exactamente a partir de eso. Una superficie anónima responde al descubrimiento sin desafío y rechaza las llamadas a herramientas en su lugar.
- **Una cuenta de revisor que no sea real:** una organización de prueba separada con datos de ejemplo en un plan que permita que todas las herramientas tengan éxito (en un plan gratuito un create puede fallar por un límite del plan cuando los datos de ejemplo ocupan la cuota). La verificación de conector de un directorio recibe un token de esa organización, nunca uno real.
- **Una página pública de documentación del servidor,** que enlace los listados (algunos directorios piden una dirección de documentación; una verificación busca un backlink). Fija sus enlaces con una prueba.
- **Assets:** un ícono cuadrado (un catálogo de contenedores pide 512 por 512; agregar un ícono personalizado suma un punto de puntuación), una política de privacidad, términos, una página de soporte que llegue a una persona (`/pm:legal-privacy`).

## Los tipos de listado

| Tipo | Lista | Exige | Tiempo típico |
|---|---|---|---|
| Registro oficial | Endpoint alojado, un paquete, un bundle de escritorio | Un archivo de entrada en el repositorio complementario y una herramienta de publicación | Minutos |
| Directorio puntuado | El endpoint alojado, escaneado sobre el inicio de sesión | Descripciones de argumentos, esquemas de salida, campos del listado, un ícono | El mismo día |
| Directorio que construye servidores (listado de servidor) | El paquete, construido e iniciado en un sandbox | Una configuración de build, un archivo de mantenedor, un release publicado | El mismo día |
| Directorio que construye servidores (listado de conector) | El endpoint alojado | Un token de perfil de prueba de una organización de prueba | El mismo día |
| Directorio de conectores de asistentes | El endpoint alojado | Inicio de sesión, un título y hints en cada herramienta, una cuenta de revisor | Semanas, a veces sin respuesta |
| Directorio de plugins de asistentes | Un paquete que nombra un endpoint alojado | Verificación de identidad, un ZIP con materiales de revisión, un escaneo de herramientas limpio | Semanas hasta una primera decisión |
| Catálogo de contenedores | El endpoint alojado, header bearer | Un archivo de definición mediante pull request; credenciales de prueba mediante su propio formulario | Semanas, a veces sin revisión |
| Listas curadas | El paquete, o el endpoint | Un listado aprobado en un directorio que construye servidores y su badge de puntuación; el marcador de autenticación correcto | Días hasta el merge; algunas listas están inactivas |
| Formularios e índices | Cualquiera | Una dirección de repositorio y configuración | El mismo día hasta sin respuesta |

## Registro oficial

- **El archivo de entrada** vive en el repositorio complementario, contra el esquema que nombra. Nombre, descripción y versión son requeridos; descripción y título tienen como máximo unos 100 caracteres; el nombre lleva el namespace de la cuenta del publicador.
- **Puede listar tres formas de entrar al mismo servidor:** la dirección alojada (streamable HTTP, con un header de autorización marcado como requerido solo mientras el inicio de sesión no esté activo), un paquete (tipo de registro, la versión del paquete, transporte stdio, variables de entorno con una bandera de secreto) y un bundle de escritorio (la dirección del asset del release y su SHA-256).
- **Los metadatos propios del paquete deben llevar un campo igual al nombre de la entrada, y el registro rechaza la entrada hasta que el gestor de paquetes muestre la versión.** Un gestor de paquetes puede responder a una publicación como aceptada y procesarla durante segundos o minutos, así que el script de release verifica la versión y ese campo, y se detiene hasta que existan ambos.
- **Publica iniciando sesión mediante la herramienta de publicación,** que imprime un código que el dueño ingresa en un navegador tras verificar que la página de autorización muestre la cuenta del dueño, de modo que ningún token pase por el shell del agente. Ejecútala con cualquier variable de entorno de token sin definir: cuando está definida, la herramienta inicia sesión con ella y no imprime código. Otra cuenta es rechazada al publicar.
- **Las versiones son inmutables;** un cambio es una versión nueva, y una versión reemplazada antes del paso del registro simplemente nunca aparece ahí.
- Los registros posteriores que se dice que ingieren el oficial no están verificados; no prometas que aparecerás.

## Directorio puntuado

- Un listado de dirección externa del endpoint alojado, escaneado sobre el inicio de sesión: el dueño inicia sesión en el directorio y luego en el inicio de sesión propio del producto para que el escáner pueda conectarse.
- **Puntúa el servidor.** Un servidor pasó de los cuarenta y tantos, a los setenta y tantos con los campos del listado llenos, a unos noventa una vez que cada argumento tuvo una descripción y cada herramienta un esquema de salida (cada uno puntuaba cero de diez), a los noventa y tantos altos con un ícono personalizado.
- **Rescanea después de cada cambio de herramientas.** Una insignia de verificado puede requerir un release, una puntuación alta, una página de inicio, un registro de dominio, un backlink y un plan de pago.

## Cómo saber que funcionó

- Cada listado tiene una fila con estado, fecha y cómo se actualiza, y la fecha de la relectura de la página del directorio.
- Una compilación en contenedor limpio reprodujo la compilación generada por el directorio que construye servidores antes de su primera corrida.
- Tras un cambio de herramientas, el paquete, la entrada y los listados se actualizaron en orden y se rescancearon.
