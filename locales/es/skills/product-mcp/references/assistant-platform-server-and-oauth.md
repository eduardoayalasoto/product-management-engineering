# Listado en plataforma de asistentes: el servidor tal como lo llama la plataforma

Propósito: lo que una plataforma de asistentes agrega a cualquier servidor MCP remoto: qué lleva cada solicitud, qué necesita su cliente de inicio de sesión, cómo declara una herramienta que necesita inicio de sesión, cómo limitar a llamantes compartidos y cómo probar todo antes de la aprobación.

Úsalo cuando: construyes el endpoint, su inicio de sesión o sus verificaciones de direcciones para una plataforma de asistentes, o pruebas un plugin antes de la aprobación. Las reglas del paquete están en `references/assistant-platform-package.md`; la superficie anónima en sí está en `references/anonymous-surface.md`. La superficie anónima, las direcciones compartidas y las pruebas están en `references/assistant-platform-anonymous-and-testing.md`.

## Qué lleva cada solicitud

La plataforma pone hints en el campo de metadatos reservado de los parámetros de cada solicitud: locale, un hint de user agent, una ubicación aproximada (cualquier parte puede faltar), un id de usuario anonimizado para el rate limiting, un id de conversación anonimizado y un id de organización anonimizado, además de ids de llamada, elemento, progreso, trace y ventana. Los ids de usuario y de sesión también pueden llegar como headers junto a los headers de trace. El initialize de una primera conexión puede no llevar metadatos.

- **Acepta el campo de metadatos en los parámetros de cada solicitud.** El protocolo lo reserva, y un servidor que valida los parámetros de forma estricta y rechaza claves desconocidas responde a cada llamada a herramienta con un error de parámetros inválidos. Un servidor tenía exactamente ese parser, encontrado en el código antes de su primera llamada desde esta plataforma, porque sus otros clientes nunca enviaban metadatos.
- **No conserves nada de eso salvo que una función lo necesite,** y nombra en la página de privacidad lo que se conserva. Basta con registrar nombres de claves, nunca valores, para ver qué llega; registra como "?" una clave que parezca un id, una dirección o una clave, y dale al logging una fecha de fin que la página de privacidad declare.
- **Hints, no hechos.** El user agent y la ubicación nunca son base para una decisión de autorización, y el servidor funciona sin ellos. Un valor por defecto que necesitaba la hora local del usuario salió en UTC porque la ubicación traía un país y no una zona horaria; un producto nombró una sala nueva con el evento en su lugar.
- **El id de usuario anonimizado es una identidad solo cuando la plataforma envió la solicitud** (ver la superficie anónima abajo).
- **La plataforma puede probar primero una versión más nueva del protocolo.** La primera solicitud de una conexión llevó un header de versión más nueva y un header de método; el servidor, que hablaba dos versiones anteriores, la rechazó con un 400, y en segundos la plataforma envió un initialize clásico y continuó con la versión anterior. Ese 400 es en lo que se apoya como alternativa, así que responde con él a un header de versión desconocida, y registra el rechazo.

## Inicio de sesión

La plataforma ejecuta el flujo de código de autorización con PKCE como cliente. El servidor y su servidor de autorización necesitan:

- **El documento de recurso protegido** nombra la dirección MCP exacta como recurso y el issuer exacto del servidor de autorización. Una solicitud sin autenticar recibe 401 con un desafío bearer que apunta a ese documento.
- **Metadatos del servidor de autorización** con la misma cadena de issuer, endpoints de autorización y de token, **una lista de métodos de code challenge que incluya S256** (los servidores no son compatibles cuando se omite o no incluye S256), soporte para documentos de metadatos de cliente (preferidos cuando están disponibles) y/o un endpoint de registro (registrado una vez por conexión y reutilizado), y los métodos de autenticación del endpoint de token que usa el cliente (none para un cliente público, o un método de clave firmada con su conjunto de claves en una ruta well-known en el origen del cliente). La plataforma solicita por defecto los scopes estándar anunciados, así que habilita cada scope anunciado para el cliente.
- **La audiencia.** La plataforma agrega la dirección del recurso tanto a la solicitud de autorización como a la de token. El servidor de autorización la copia al token, y el servidor MCP verifica firma, issuer, audiencia, expiración y scopes en cada llamada.
- **El parámetro issuer en las respuestas es una elección que decide el id de cliente y la dirección de redirección.** Si el servidor de autorización anuncia soporte, devuelve el parámetro issuer en cada respuesta de éxito y de error exactamente igual al issuer, y lista el mismo issuer, la plataforma usa una redirección estable y un id de cliente estable; de lo contrario usa una redirección y un id de cliente por conexión. Anunciar soporte y luego omitirlo en una respuesta, o devolver una cadena distinta, hace que la plataforma rechace esa respuesta, así que activa la bandera solo después de verlo también en una respuesta de error. En cualquier caso, copia la dirección de redirección exacta que muestra la página de gestión de la plataforma en la lista de permitidos del proveedor.
- **Mantén válido al cliente.** Si el servidor de autorización expira, borra o reemplaza el cliente o el secreto registrado, usuarios y revisores reciben un error de cliente inválido.
- **Lo que no puede hacer:** client-credentials, cuentas de servicio o grants bearer de aserción firmada, claves de API personalizadas, certificados de cliente aportados por el cliente. Un servidor cuya única credencial es un token de larga vida necesita un inicio de sesión real antes de poder ser un plugin de directorio.
- **Pide lo mínimo.** A los usuarios se les informa cada permiso solicitado; solicita solo los scopes que usan las herramientas listadas.
- **Vale la pena en un producto con cuentas:** registro dentro de la ventana de inicio de sesión (demuéstralo con un registro nuevo que termine en una llamada exitosa a una herramienta en producción); respetar un hint de token de identidad anterior en la reautorización; una herramienta de perfil de solo lectura, marcada para la plataforma, para que los usuarios distingan las cuentas conectadas; para restricciones de dominio empresarial, descubrimiento de identidad con un claim de correo y un endpoint de user-info que devuelva un correo verificado.

## Qué herramientas necesitan inicio de sesión

Decláralo en cada herramienta, aun cuando todo el servidor tenga una sola política: una herramienta sin la declaración hereda el valor por defecto que anuncie el servidor.

| Declaración | Significa |
|---|---|
| Esquema sin autenticación | Se puede llamar de forma anónima |
| Esquema de inicio de sesión con scopes | Necesita inicio de sesión con esos scopes |
| Ambos | Empieza anónimo; iniciar sesión desbloquea más (tipo de paquete mixed) |

Refléjalo en el campo de metadatos para los clientes que solo leen eso. Para que la plataforma muestre su aviso de inicio de sesión en una herramienta, necesita ambas mitades: las declaraciones más el documento de recurso protegido, y en tiempo de ejecución un resultado de error cuyos metadatos lleven un valor de desafío con un error y una descripción. Sea lo que sea que declare una herramienta, el servidor verifica el token en cada llamada.

## Cómo saber que funcionó

- Una llamada a herramienta que lleva el campo de metadatos tiene éxito (una prueba), y un header de versión desconocida recibe la alternativa del 400.
- Sin inicio de sesión: un listado externo de herramientas tiene éxito y una llamada externa es rechazada. Con inicio de sesión: la conexión del portal tiene éxito con la cuenta de prueba.
- Existe un límite por usuario y el respaldo en el borde está un orden de magnitud por encima del presupuesto de un cliente.
