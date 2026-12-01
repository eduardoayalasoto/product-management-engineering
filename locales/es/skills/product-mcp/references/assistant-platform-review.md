# Listado en plataforma de asistentes: el portal y la revisión

Propósito: el camino desde la cuenta de publicación hasta los meses posteriores a la publicación, en el orden en que ocurre el trabajo. Extiende `references/platform-review.md` con los pasos que un envío de plugin realmente encontró.

Úsalo cuando: trabajas en el portal de envíos de una plataforma, respondes a una revisión o cambias un plugin listado. Las reglas del paquete están en `references/assistant-platform-package.md`. Los cambios tras la publicación y la lista previa al envío están en `references/assistant-platform-after-publication.md`.

## Antes de la primera subida

- **La identidad de publicación.** Verifícala en la plataforma: verificación individual para publicar con tu propio nombre, verificación empresarial para una compañía. El directorio muestra la identidad elegida al crear el borrador, diga lo que diga el archivo, y **debe ser la entidad que nombran la política de privacidad y los términos** y el autor del manifiesto. Se rechazó un producto verificado como individuo cuyas páginas legales nombraban a una empresa.
- **Permisos.** Los dueños de la organización pueden enviar; otros miembros necesitan un permiso de escritura de gestión de apps, y un permiso de lectura para ver borradores y estado de revisión.
- **Un proyecto con residencia global de datos,** ya que los proyectos con residencia regional pueden no enviar plugins con servidores.
- **Producción sirve el plugin:** un endpoint público y seguro (no uno local ni de pruebas), la superficie habilitada, cualquier modo de prueba apagado.
- **La ruta de verificación de dominio.** El portal muestra un token al momento de conectar. Sirve exactamente ese token como texto plano (no JSON) en la ruta well-known de desafío de la plataforma, en el host MCP o en un dominio padre elegible. Mantenlo en configuración, no en código, con un valor vacío respondiendo 404. Si otro plugin ya usa esa dirección, usa un origen padre o un nombre de host distinto en lugar de reemplazar su token.
- **Las cuatro direcciones del listado** responden con éxito e identifican al mismo publicador; la página de soporte llega a una persona.
- **Un endpoint universal,** no uno por workspace de cliente (las direcciones con plantilla son para desarrolladores con quienes la plataforma ya tiene una relación).

## Crea el borrador

1. Elige subir, escoge la identidad de desarrollador verificada, sube el archivo. Un servidor va en el primer archivo.
2. La vista de metadatos muestra la versión del paquete y los hallazgos; cópialos, corrige el paquete, sube de nuevo. Los escaneos de skills deben terminar antes del envío y pueden tardar hasta dos horas.
3. **Abre la vista de servidores y lee el campo Authentication antes de presionar Connect.** Viene de la configuración `mcp` subida y no tiene editor. Si no es lo que declara el paquete, detente y corrige el paquete antes de cualquier inicio de sesión: un registro de cliente existente puede bloquear los cambios de credenciales, y un borrador tomado como de inicio de sesión se quedó así en una versión nueva; solo un plugin nuevo lo resolvió.

## Conecta y escanea

- **Connect:** verifica la dirección y Authentication, completa el desafío de dominio, luego conecta y autentícate (si el servidor lo requiere) con la cuenta de prueba. Para un cliente provisto, registra primero el callback del portal con el proveedor y escribe el secreto del cliente en el portal.
- **El escaneo importa** el nombre, título, descripción, esquemas, declaraciones de seguridad, metadatos y anotaciones de cada herramienta, los metadatos de cualquier recurso de interfaz con su política, y las instrucciones del servidor, y guarda la instantánea con el borrador. **El envío manda la instantánea,** así que rescanea después del último despliegue y mantén el servidor igual a ella hasta la decisión.
- **"Authorization required" tiene dos causas:** el servidor rechazando al escáner (llamó desde fuera de los rangos de direcciones de la plataforma; ver `references/assistant-platform-server-and-oauth.md`), y el portal tomando un servidor sin inicio de sesión por uno que lo tiene. En el segundo caso, nunca inicies sesión.
- Los errores de configuración requerida y de validación deben resolverse; otros hallazgos automáticos pueden ir al equipo de revisión. Solo un servidor por plugin.

## Información de revisión

Lo que aportó el archivo se muestra de solo lectura y cambia solo con un archivo nuevo; las credenciales del revisor se escriben en el portal y nunca viajan en el paquete.

- **Casos de prueba:** ejecuta los cinco casos positivos y los tres negativos contra la cuenta de prueba antes de enviar. Los rechazos citan salidas que no coinciden con el comportamiento esperado, que agregan información que la solicitud no pidió (identificadores personales incluidos), o que fallan en una de las superficies en las que se ofrece el plugin.
- **El video,** de unos tres minutos y narrado, contra producción: en la web mediante un conector personalizado (un plugin no aprobado solo corre como instalación local), y en cada otra superficie en la que se ofrece el plugin. Muestra cada caso positivo, un caso negativo y la confirmación de la plataforma antes de un paso destructivo.
- **Notas del release:** qué cambió esta versión.
- **La cuenta del revisor,** para un servidor con inicio de sesión: una cuenta de prueba dedicada en una organización de prueba, nunca la de un usuario real, sembrada con datos de ejemplo, con los permisos y el plan que necesita cada caso (el límite de un plan gratuito puede hacer fallar un caso de creación cuando los datos de ejemplo ya usan la cuota); la dirección de inicio de sesión, los detalles del tenant e instrucciones paso a paso; funciona de inmediato sin aprobación de segundo factor, códigos por correo o SMS, enlaces mágicos ni acceso a red privada, así que es una cuenta de correo y contraseña en la que alguien ya inició sesión desde un navegador nuevo en otra red, confirmando que no hay código de dispositivo nuevo; no expira y sigue disponible para revisiones posteriores; si cambian las credenciales o los pasos, envía un borrador actualizado.
- La disponibilidad por país y las traducciones vienen del paquete.

## Envía, decisión, apelación, publicación

- **Envía** a revisión y luego las atestaciones de política. **Solo hay una revisión activa por plugin:** para cambiar algo en revisión, espera o cancela, corrige y reenvía. No se da estimación y no se debe pedir a soporte que la acelere; un primer envío tardó unas tres semanas, y los reportes van de días a meses. Incluye el id del plugin en todo lo que envíes a soporte.
- **El rechazo** nombra las verificaciones fallidas. Comunes: los revisores no pudieron conectarse con la dirección y credenciales; un caso de prueba no produjo el resultado esperado; las respuestas llevan datos relacionados con el usuario que la política de privacidad no nombra; las anotaciones no coinciden con el comportamiento; una identidad de publicación sin verificar o que no coincide. Un primer rechazo citó tres a la vez (identificadores que la solicitud no necesitaba, una política que no nombraba los campos devueltos y anotaciones que no coincidían).
- **Corrige y luego envía un archivo corregido;** o apela respondiendo al rechazo con argumentos e información nueva. Si el plugin rechazado no puede recibir una actualización (un problema conocido), la alternativa es un plugin nuevo: misma identidad y dominio, id nuevo, el paquete corregido, y el campo Authentication verificado de nuevo antes de conectar.
- **La aprobación no publica.** Publica con el visto bueno del dueño. Un plugin publicado se encuentra por enlace directo o nombre exacto; una ubicación más amplia es decisión de la plataforma, nunca se solicita. Antes de cualquier comunicado de prensa o anuncio público, escribe al contacto de prensa de la plataforma para coordinar. Una lista de países permitidos se aplica desde la publicación.

## Cómo saber que funcionó

- La revisión regresó sin solicitud de corrección en ningún elemento verificado arriba.
- El campo Authentication del portal coincidió con el paquete antes de la primera conexión.
- Tras la publicación, cada cambio de esquema fue aditivo y las definiciones retenidas siguieron funcionando.
