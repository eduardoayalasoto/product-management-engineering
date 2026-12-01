# Modelo de acceso a la base de datos: un solo titular de la llave, deny-all, un login por runtime

Propósito: Un solo titular de la llave privilegiada, seguridad a nivel de fila deny-all y un login separado por cada runtime adicional. Extiende `references/data-and-database-production.md`; las suites de prueba continúan en `references/database-test-suites-and-realtime.md`.

Úsalo cuando configures o revises los permisos de la base de datos, agregues un segundo runtime que necesite la base de datos, o escribas la sección de base de datos del documento de permisos.

## Solo el servidor de la app tiene la llave privilegiada

- Un módulo solo de servidor crea el cliente con la llave privilegiada y sin persistencia de sesión. Márcalo para que una importación del lado del cliente haga fallar el build.
- Ningún navegador sostiene jamás una llave de base de datos: ni biblioteca cliente en el navegador, ni llave pública en el código de la aplicación, ni consultas desde el navegador, sin importar lo que muestren los quickstarts. La llave publicable existe en el entorno solo para las pruebas.
- Ningún otro runtime tiene la llave privilegiada. Un worker, una caja o un trabajo en otro host recibe su propio login. Una llave separada por componente de backend es media respuesta, porque cada una de esas llaves sigue saltándose la seguridad a nivel de fila y llega a todas las tablas; aquí un componente recibe un login que no puede.
- Sus lecturas nunca se guardan en caché: el cliente fija no-store en fetch, y cualquier página que lea datos en vivo fuerza el renderizado dinámico.
- Tiene un timeout por solicitud (una señal de abort en fetch, reintentada solo en llamadas idempotentes), o el backlog tiene una fila que dice por qué no. Sin uno, una llamada estancada consume todo el presupuesto de una prueba y retiene el render de una página hasta que la plataforma la mata.
- Registra en las notas de integración: el único cliente y cómo se conecta, el login y el rol de grupo de cada otro runtime, la postura de seguridad a nivel de fila y la suite que la prueba (cómo llega a la base de datos, a qué proyecto apunta), que las migraciones pasan por la herramienta de línea de comandos con la cadena de conexión propia de cada base de datos, cualquier conexión de diagnóstico y los backups.

## Seguridad a nivel de fila activada, cero políticas, permisos revocados

La seguridad a nivel de fila está activada con cero políticas en cada tabla: deny-all para todo rol que no pueda saltársela, que es toda llave y login excepto el privilegiado. Por tanto no es el aislamiento de tenants; lo son las tres funciones de autorización en el código del servidor, probadas ruta por ruta (`/pm:access-control`). La seguridad a nivel de fila es el respaldo para una llave no privilegiada que se filtre. Rechaza la oferta de una herramienta de un proveedor de escribir políticas que coincidan con tu modelo de acceso: no hay un modelo de acceso en la capa de base de datos con el cual coincidir.

- Revoca los permisos sobre objetos de public, anonymous y authenticated y los privilegios por defecto del creador, para que los objetos posteriores nazcan cerrados.
- Revoca el valor global por defecto de execute-to-public en las funciones nuevas con una sentencia alter-default-privileges que no nombre ningún esquema. Un valor por defecto por esquema solo puede sumar al global, así que una revocación a nivel de esquema deja las funciones nuevas ejecutables por todos.
- Las vistas corren como el invocador; una vista definer corre con los derechos de su dueño y pasa por encima de la seguridad a nivel de fila.
- Ninguna función es security-definer salvo las que llama el login de un segundo runtime y un trigger que escribe para un escritor restringido (como un outbox de correo), cada una fijada por firma. Una función definer en un esquema expuesto es una puerta que el gateway puede abrir.
- Cada función fija un search path vacío y nombra cada relación con su esquema.
- La suite de catálogo enumera cada esquema protegido, incluidos los objetos futuros, en lugar de una lista fija.
- Los permisos heredados son deuda fijada, no un valor por defecto para objetos nuevos: registra su alcance en el documento de permisos y pon el endurecimiento en el backlog con un disparador.
- Los roles propios de la plataforma tienen permisos que tus migraciones nunca escribieron (un rol de servicio puede tener todos los privilegios sobre las tablas; los permisos por defecto del administrador de la plataforma en el esquema public no los puede alterar el rol que migra). Fija ambos en la suite de catálogo como deuda conocida, no como ausentes.

## Un segundo runtime

Cuando algo distinto del servidor de la app debe llegar a la base de datos, se conecta como su propio login y nunca tiene la llave privilegiada.

- Un rol de grupo sin login por componente, con usage sobre su esquema y execute solo sobre las funciones de ese componente; ningún privilegio de tabla, secuencia ni create en ninguna parte. Un login filtrado solo hace lo que hace su componente.
- Sus funciones son security-definer (el grupo no tiene privilegios de tabla con los cuales invocarlas). Cada una fija un search path vacío y califica cada nombre; es ejecutable solo por su grupo, con los roles public, anonymous, authenticated y de servicio revocados; está fijada por firma exacta en la suite de catálogo, que falla ante cualquier función definer que no esté en la lista (escribe la fijación como la imprime el catálogo, sin espacios después de las comas); y de preferencia vive en un esquema que la API de datos no expone.
- Los logins son por entorno y no son contenido de las migraciones, porque un login lleva una contraseña. Las migraciones crean roles de grupo y permisos; los logins de cada entorno los crea un script o se hacen a mano.
  - Cada login es login, inherit, sin superuser, sin create-database, sin create-role, sin replication, sin bypass de seguridad a nivel de fila, miembro de exactamente un grupo, sin permiso directo.
  - Genera la contraseña localmente y nunca la imprimas. Guárdala en el archivo del operador antes de crear el rol, para que una caída no deje un login cuya contraseña nadie tiene. Envíala mediante un archivo SQL temporal fuera del repositorio sobre una URL que pida TLS, y borra el archivo en el mismo paso; nunca en una línea de comandos.
  - El script relee el login (atributos, su única membresía, lista de funciones) y se niega a reutilizar un login existente que tenga más.
- Prueba la frontera con un login real: una prueba de integración se conecta como un miembro sin permisos del grupo y afirma permission denied en cada tabla, en las funciones de otros componentes y en una de las funciones de la app; luego crea una función dentro de una transacción con rollback para mostrar que las funciones nuevas no otorgan nada al grupo.
- Detrás de un proxy de pooling que guarda lecturas en caché, apaga el caché. Esos proxies pueden distinguir lecturas de escrituras por el texto de la consulta, así que un select que llama a una función que escribe puede responderse desde el caché y nunca registrarse. Usa una configuración de proxy y un login por worker.
- Restringir los privilegios de un runtime existente es expandir y contraer (`references/database-migrations-and-promotion.md`).

## Qué registra el documento de permisos

Su sección «seguridad a nivel de fila y permisos» dice: todas las tablas tienen seguridad a nivel de fila activada con cero políticas; la llave privilegiada del servidor de la app es el único cliente que se la salta; el rol de grupo, los logins y las funciones ejecutables de cada otro runtime; el aislamiento de tenants son las tres funciones, no la seguridad a nivel de fila; los permisos de public, anonymous y authenticated, los valores por defecto del creador y el valor global por defecto de las funciones están revocados; las vistas son vistas invoker y las únicas funciones definer son la lista fijada. Nombra la suite de catálogo y cualquier permiso heredado o de la plataforma fijado como deuda con su fila del backlog.

## Cómo saber que funcionó

- Un login real de cada componente es rechazado en cada tabla y en las funciones de otros componentes.
- Toda función definer está en una lista fijada y nada en un esquema protegido queda fuera de la seguridad a nivel de fila.
- Solo un módulo de servidor tiene la llave privilegiada.
