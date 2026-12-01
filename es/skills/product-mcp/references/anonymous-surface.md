# Quién puede llamar al servidor, y la superficie anónima

Propósito: quién puede conectarse, y lo que cuesta una superficie anónima.
Úsalo cuando: decides si algo responde sin inicio de sesión, o quién puede conectarse.

## Quién puede llamarlo

**Lo predeterminado es un servidor en el que cada llamada está autenticada, incluido el handshake inicial:** ya sea un token de inicio de sesión del flujo OAuth del proveedor o un token de API del workspace (prefijo, identificador, secreto; almacenado como hash con llave: `/pm:access-control`), distinguidos por el prefijo del token y verificados antes de leer el cuerpo. Los directorios listan y puntúan un servidor así sin problema.

**Una superficie anónima es una decisión de producto registrada con sus costos.** Ejemplo: un plugin que permite a un usuario de chat crear una sala en vivo sin cuenta. Cuesta:

- **Un nuevo tipo de llamante.** El modelo tiene una sesión de miembro y una cookie anónima, nunca mezcladas; la afirmación de una plataforma sobre su propio usuario no es ninguna de las dos. Dale su propia entrada en el archivo de entrada y en el documento de permisos, diciendo qué es y qué no es.
- **Una identidad que la plataforma debe avalar.** Un id de usuario anónimo proporcionado por la plataforma es afirmación de la plataforma solo cuando la solicitud viene de sus rangos de direcciones publicados; refresca la lista de forma programada, conserva la lista anterior si falla un refresco y rechaza cuando no exista ninguna.
- **Condiciona la llamada a la herramienta, no el endpoint: el descubrimiento responde a cualquiera.** El escáner de un directorio llama desde fuera de esos rangos; un endpoint que lo rechaza no se puede escanear ni enviar. El handshake, el ping y el listado de herramientas responden a cualquiera; la llamada a la herramienta está condicionada.
- **Decláralo como sin inicio de sesión antes de la primera subida, y nunca completes un inicio de sesión para él.** Un portal puede leer la autenticación declarada de un paquete, y una conexión existente puede bloquearla.
- **La dirección verificada debe ser la de quien llama.** Poner un proxy delante del host hizo que el host viera al proxy como cada llamante: la verificación propia de la plataforma fue rechazada y todos los límites por dirección cayeron sobre unas pocas direcciones compartidas.
- **Una segunda puerta de entrada** con su propio tipo de workspace, límites diarios, vigencia (salas que cierran a las 48 horas, por ejemplo) y superficie de abuso.
- **Un modo de prueba que nunca debe llegar a producción.** Fuera de la plataforma no llega ninguna identidad, así que las verificaciones locales necesitan una bandera que admita a cualquier llamante, con la cual cualquiera puede reclamar los datos de cualquier usuario. Ponla detrás de su propia bandera junto a la que habilita la superficie, protege contra ella el esquema de configuración en producción y pruébalo en ambos sentidos.
- **Una carga de divulgación que el listado hace cumplir.** Una primera versión fue rechazada por devolver identificadores que la solicitud no necesitaba, y campos que la página de privacidad no nombraba, incluidos datos anidados y de depuración.
- **No se requiere inicio de sesión para escribir, pero la confirmación es para lo que no se puede deshacer;** una herramienta marcada como destructiva recibe la confirmación de la plataforma.

**Quién puede conectarse.** Un llamante OAuth admitido recibe la autorización completa que lleva un token de API nuevo, en exactamente un workspace. Admite por el permiso que emite ese token, verificado mediante las tres funciones en cada solicitud contra la membresía vigente, sin caché de membresía: una degradación surte efecto en la siguiente llamada, porque la verificación de tokens sin conexión no puede ver una autorización revocada hasta que expira.

## Cómo saber que funcionó

- El registro de decisiones registra la elección y sus costos.
- El descubrimiento responde a cualquiera; el paso condicionado es la llamada a la herramienta.
- Un miembro degradado es rechazado en la siguiente llamada.
