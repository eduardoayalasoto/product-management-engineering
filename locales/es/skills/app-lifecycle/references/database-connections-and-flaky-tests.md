# Trampas de la base de datos en profundidad: conexiones y un proyecto alojado inestable

Propósito: Trampas de conexión, TLS y proyectos alojados, y cómo clasificar una falla intermitente de integración.

Úsalo cuando escribas una cadena de conexión, configures TLS, te conectes desde una máquina sin IPv6, o una prueba de integración falle de forma intermitente. Las trampas de consultas y funciones están en `references/database-gotchas-in-depth.md`.

## Conexiones

- **El host directo de la base de datos es solo IPv6** salvo que el proyecto tenga el complemento IPv4. Una máquina sin IPv6, incluidas muchas conexiones domésticas y de oficina, no puede alcanzarlo, y la falla parece una contraseña equivocada o un host caído. Desde una máquina así usa el session pooler (el host exacto está en el diálogo de conexión del panel; el login lleva como sufijo el ref del proyecto). El modo de sesión se comporta como una conexión directa; el transaction pooler no admite prepared statements. Mantén las URL guardadas en el host directo donde el runtime tenga IPv6 (el proxy de pooling de un worker, una caja en la nube) y deja que los comandos del operador cambien al pooler por su cuenta.
- **TLS es lo que pida cada URL.** La obligatoriedad viene apagada por defecto, así que una URL sin ssl mode se conecta en claro, incluidas las sentencias de create-role-with-password de un operador.
  - Con el driver de node, require por sí solo no significa lo que significa en libpq: sin el parámetro de compatibilidad con libpq verifica el certificado contra autoridades públicas, y el proveedor firma con su propia CA, así que la conexión falla. Usa verify-full con la CA del proveedor como certificado raíz. Donde el archivo de la CA no pueda enviarse, require más el parámetro de compatibilidad con libpq cifra sin verificar el certificado; registra qué componentes corren así.
  - En la opción de cadena de conexión de la herramienta de línea de comandos, el ssl mode de la propia URL significa lo que significa en libpq, y la herramienta agrega el parámetro de compatibilidad por sí misma, así que agrega verify-full con el certificado raíz (o require para cifrar sin verificar) y nunca agregues el parámetro de compatibilidad.
  - Después activa la obligatoriedad, pero solo cuando cada URL pida TLS, o cortarás las que no lo piden. Registra la postura (obligatoriedad y restricciones de red) en las notas de integración. Una verificación de solo lectura encontró una vez la obligatoriedad apagada en ambos proyectos y en dos componentes, incluidos los comandos que fijan contraseñas de login, conectándose en claro.

## El proyecto de desarrollo alojado falla de forma intermitente, con tres disfraces

1. Una página de error de gateway de CDN (un cuerpo HTML 520 o 522) impresa en la salida de la prueba.
2. Un timeout simple justo en el presupuesto de la prueba: el presupuesto de la prueba se agota antes de que el gateway se rinda, así que nunca llega una página de error.
3. Una aserción que recibió un documento HTML donde esperaba JSON.

Firma: solo pruebas de integración, nunca unitarias; una duración igual al presupuesto; un archivo distinto en cada ejecución, en verde de nuevo minutos después. Qué hacer: busca en todo el log rojo, no solo en la lista de fallas, una etiqueta HTML, el dominio del proveedor y un id de traza de solicitud. Una página de error basta para culpar al proveedor; su ausencia no lo exonera, ni tampoco una sonda ligera que pasa o un listado de estado de ramas que reporta saludable. Una guarda de reintento que conoce un disfraz clasifica mal los otros dos. Registra una causa solo cuando un mecanismo explique tanto los aciertos como los fallos; una correlación no es evidencia. Una ejecución inestable no es una aprobación; juzga una suite sobre una serie. Una vez pasaron siete ejecuciones de la compuerta antes de que la causa se leyera en el cuerpo del log, y una causa escrita después de dos ejecuciones hubo que borrarla después de la tercera.

## Cómo saber que funcionó

- Ninguna URL se conecta en claro; la postura de TLS y el host de conexión quedan registrados.
- Una falla de integración inestable se clasifica a partir del log completo, no de la lista de fallas.
- Una causa se registra solo cuando un mecanismo explica tanto los aciertos como los fallos.
