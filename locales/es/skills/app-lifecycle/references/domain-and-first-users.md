# El dominio en orden, proxy o solo DNS, y antes de los primeros usuarios

Propósito: El orden en que se levanta un dominio personalizado, qué hosts van detrás de un proxy y qué endurecer antes de los primeros usuarios.

Úsalo cuando levantes un dominio personalizado, elijas proxy o solo DNS por host, o ejecutes la lista de verificación previa a los primeros usuarios. Las reglas de credenciales están en `references/provider-access-who-holds-what.md`.

## El dominio, en orden

Cada paso espera hasta que el anterior esté verificado, porque cada proveedor verifica el DNS antes de emitir nada. Donde un sitio aún despliega la rama del producto, el paso 3 va al final, en la promoción, después de las llaves del paso 4.

1. El dueño agrega la zona y compara los registros importados con el DNS actual (el apex, cada subdominio, registros de correo y de verificación), agrega los que el escaneo omitió y fija cada registro A, AAAA y CNAME importado como solo DNS salvo que la tabla de abajo permita ese host detrás del proxy (los proveedores a menudo los ponen detrás del proxy por defecto cuando se agrega un dominio en el panel). Apaga la firma de la zona (DNSSEC) en el registrador si está activa, porque cambiar los nameservers con ella activa puede dejar el dominio inalcanzable. Luego cambia los nameservers y espera hasta que la zona aparezca activa; vuelve a activar la firma desde el nuevo proveedor después. Algunos DNS provistos por el host no admiten la firma de zona; conservarla significa DNS externo.
2. Registros de correo y del proveedor de identidad, exactamente como los lista cada proveedor y solo DNS, hasta que cada uno aparezca verificado.
3. El dominio personalizado del host en el sitio que servirá producción. Reapuntar un registro que ya sirve algo (el apex, www, un host que usa el sitio o el correo del dueño) espera el visto bueno del dueño. Donde un sitio aún despliega la rama del producto con valores de desarrollo, adjunta el dominio en la promoción, cuando el deploy nuevo de producción sea el que sirve: si se adjunta antes, los desconocidos que encuentren el dominio se registran en desarrollo. Cuando el dominio es el apex o www, los hosts a menudo agregan ambos, así que ambos necesitan registros. El certificado llega una vez que los registros se verifican, típicamente en menos de una hora.
4. Las llaves de producción en el host en el paso de promoción y no antes: después de que la rama del producto esté fijada a valores de desarrollo y exista la rama de producción, porque hasta entonces un push despliega a producción. Luego un deploy nuevo; el dueño borra las llaves secretas propias de la configuración inicial una vez que se verifique el resto del criterio de terminado del go-live, ya que releer la primera cuenta necesita una llave secreta. Las llaves de identidad de producción rechazan el inicio de sesión en cualquier host que no sea el dominio configurado, así que verifica el inicio de sesión en el dominio una vez que se emita su certificado.

Un nombre de host con minutos de antigüedad falla para algunos terceros. Un registro de webhook o una verificación de proveedor justo después de crear el registro puede no resolverse durante unos veinte minutos, y un resolvedor que preguntó antes de que el nombre existiera conserva su respuesta de «no such name» durante el TTL negativo de la zona. Reintenta con un temporizador en lugar de depurar.

## Proxy o solo DNS, host por host

Mantén una tabla en el documento de entornos: cada nombre de host, si pasa por el proxy y por qué.

| Host | ¿Pasa por el proxy? | Por qué |
|---|---|---|
| Host estático o de funciones que no admite un proxy al frente | No, solo DNS | No hay aprovisionamiento de certificados detrás de él y hay un caché que sobrevive a un deploy; por lo tanto no hay firewall de proxy ni sello de origen; los límites de inundación son los propios del host, y solo se confía en el encabezado de IP del cliente del host |
| Host de app de larga duración | Cualquiera | Con proxy, el modo TLS de la zona debe ser el completo (el modo estricto puede no funcionar como se espera); un subdominio anidado permanece solo DNS salvo que la zona tenga un producto de certificado avanzado |
| Un servidor propio con un certificado válido | Cualquiera | Con proxy, con el modo TLS completo estricto; un servidor nuevo tiene su certificado y sus lecturas listos antes de que el registro se mueva |
| Registros de correo, del proveedor de identidad y de verificación | No, solo DNS | los registros del proveedor, exactamente como se listan |

- El modo TLS es un único ajuste para toda la zona salvo que una regla de configuración lo fije por nombre de host, así que una zona que tiene dos tipos de origen necesita esa regla.
- Un host con proxy es lo que hace posible el sello de origen (`references/capability-proposals-rows.md`).
- Un nombre de host con proxy puede recibir el archivo robots propio de la zona; un host solo DNS sirve el del origen sin tocar. Con la sincronización de preferencias de bots activada y una política de crawlers de IA fijada en bloquear, el proxy antepone líneas administradas al archivo del origen o sirve el suyo, y su disallow de entrenamiento nombra un token de crawler que también gobierna el grounding en algunos asistentes, de modo que el sitio desaparece de esas respuestas. Después de que cambien los nameservers, lee el archivo servido en cada host con proxy (no el del repositorio) y conserva el bloqueo solo si el dueño lo quería; el dueño lo apaga en el panel.

## Antes de los primeros usuarios

- Cada token pertenece a un entorno, tiene scope y está registrado; los que tienen límite de tiempo se revocan y se cierra la sesión de la línea de comandos del proveedor de identidad.
- Las llaves secretas de la configuración inicial se borran; donde se usaron las propias de la app se rotan, y se actualiza a cada titular.
- Todo secreto del host está marcado como secreto, sobre todo las llaves generadas irremplazables.
- Los archivos de entorno del operador tienen una copia en un gestor de contraseñas (un titular como cualquier otro, nunca un lugar donde se ejecuta un comando), listada en la tabla de copias y actualizada en cada rotación.
- En cada nombre de host con proxy el archivo robots servido dice lo que el dueño quería.
- Un monitor externo vigila la ruta de salud y el host de inicio de sesión del proveedor de identidad (`/pm:measure-operate`).
- El dueño decide lo que los valores por defecto dejan abierto, cada uno aplicado con su visto bueno: en los nombres de host con proxy un TLS mínimo de 1.2, HTTPS forzado, y HSTS con un max-age corto al principio y sin cláusula de subdominios ni preload hasta que cada subdominio sirva HTTPS (un navegador lo hace cumplir durante todo el max-age; un host solo DNS envía el suyo, así que lee primero el encabezado servido); un registro CAA solo una vez que nombre cada autoridad que emite para el dominio (host, proxy, subdominios de identidad), ya que una omitida impide que ese certificado se renueve; firma de zona donde el proveedor de DNS firma, con el registro DS agregado en el registrador; DMARC más allá de solo monitoreo una vez que cada remitente esté alineado; TLS a la base de datos obligatorio. Una primera auditoría de producto encontró TLS mínimo 1.0, HTTPS no forzado, sin HSTS, sin CAA, sin firma de zona y DMARC solo en monitoreo, todo dejado en los valores por defecto.

Desde la primera promoción, producción cambia solo con el visto bueno del dueño: migraciones, deploys, configuración (`/pm:quality-launch`). Antes de ella, las escrituras del agente en producción son la configuración inicial que nombra la lista de go-live. Desarrollo sigue siendo del agente para cambiarlo mientras nadie más dependa de él. Antes de un CI alojado o de un segundo operador, los archivos del operador reciben una copia en un gestor de contraseñas y cada operador recibe tokens propios; CI recibe tokens solo de desarrollo, y los secretos de operador de producción nunca llegan a CI.

## Cómo saber que funcionó

- El archivo robots servido, el encabezado HSTS y el TLS mínimo de cada host con proxy coinciden con lo que decidió el dueño.
- Los usuarios nuevos que se registran en el dominio aterrizan en la instancia de identidad y la base de datos de producción, no en las de desarrollo.
- Cada nombre de host está en la tabla de proxy con su razón.
