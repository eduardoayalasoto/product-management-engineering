# Trampas de la base de datos en profundidad: lecturas, funciones y tipos

Propósito: Trampas de consultas, funciones y tipos que fallaron en silencio o parecieron un problema distinto la primera vez. Amplía la lista corta de `references/data-and-database-production.md`; las trampas de conexión y de proyectos alojados continúan en `references/database-connections-and-flaky-tests.md`.

Úsalo cuando escribas una consulta, un RPC o una migración, o cuando un error de la base de datos no tenga sentido. La mecánica es la de una base de datos relacional alojada detrás de un gateway REST; las razones aplican a otras.

## Lecturas y embeds

- **Las lecturas del servidor nunca se guardan en caché.** Los frameworks de renderizado en servidor parchan fetch y el cliente de la base de datos lo usa, así que una lectura puede servirse desde el caché del framework. Fija no-store en el único cliente y fuerza el renderizado dinámico en cualquier página que lea datos en vivo. (Síntoma: una fila escrita que falta en el siguiente render.)
- **El gateway no adivina un embed ambiguo.** Con dos caminos entre las mismas tablas (una llave foránea y una tabla de unión), nombra la relación que querías o recibirás un error de servidor en una página pública.

## Funciones y tipos de retorno

- **Un tipo de retorno no se puede ampliar con create-or-replace.** Elimina primero la firma exacta en la misma migración, y ten presente la ventana: el build desplegado puede seguir llamando a la firma anterior.
- **Los códigos de estado vienen del SQL state, y tres engañan.**
  - No-data-found llega al cliente como un 500, no como un 404. Un raise explícito con ese código lo hace, y también cualquier select-into-strict que no encuentre fila, incluido uno que nunca se pensó como not-found. Un not-found que levanta el producto necesita un código personalizado que se mapee a 404.
  - Una llamada que no coincide con ninguna función que el rol llamante pueda ver en el caché de esquema del gateway se responde con un not-found propio. La función puede faltar, no haberse recargado aún, no ser visible para ese rol, o llamarse con nombres, tipos o cantidad de argumentos distintos, así que no es por sí sola una migración pendiente, y pasa por el not-found propio del producto salvo que también se verifiquen código y mensaje.
  - Levanta tus propios conflictos con un código de conflicto personalizado (el gateway mapea los códigos personalizados al estado HTTP del código y pone el código en el cuerpo), nunca con un código de serialization-failure: en versiones anteriores el gateway lo reintentaba por sí mismo y en una posterior responde 500, así que la biblioteca cliente no recibía ningún código y el mapeo de «cambió en otra pestaña» nunca se disparaba.
  - Las pruebas afirman un rechazo por estado, código y mensaje juntos, con nombres de argumento reales.
- **Los restrict-deletes rechazados cambiaron el SQL state en la versión mayor 18 de la base de datos.** Hasta la versión mayor 17 un delete rechazado sobre una llave restrict levanta foreign-key violation; desde la 18 levanta restrict violation. No-action (el valor por defecto) y un insert que nombra un padre inexistente siguen siendo foreign-key violation. El código que convierte un delete rechazado en un mensaje verifica ambos, y también una prueba que afirme uno. Desarrollo y producción pueden correr versiones mayores distintas y nada avisa del cambio, así que registra la mayor de cada proyecto. Un sustituto local en otra versión mayor, incluido un build embebido, no es evidencia sobre el proyecto alojado; verifica el comportamiento del esquema en el proyecto de desarrollo.
- **Dos errores solo de runtime en procedimientos y drivers.** Una variable de bucle procedural con el nombre de un alias de tabla usado en una consulta dentro del bucle falla con «ambiguous column» solo cuando el bucle corre; da a las variables de bucle nombres que ninguna consulta use. Un driver de node envía un arreglo de JavaScript como arreglo de base de datos, así que un arreglo ligado a un parámetro JSON falla o llega con el tipo equivocado; pasa JSON convertido a cadena y haz cast del parámetro. Ambos pasan la migración y la suite de catálogo; solo una prueba que ejecute la función de punta a punta los atrapa.
- **Pon entre paréntesis la extracción de JSON junto a otros operadores.** Los operadores flecha comparten precedencia con contención y se ligan distinto junto a resta, concatenación y existencia: `doc -> 'details' - ARRAY['note']` se agrupa como `doc -> ('details' - ARRAY['note'])`, y `a -> 'items' @> b -> 'items'` se agrupa de izquierda a derecha como `((a -> 'items') @> b) -> 'items'`. Escribe cada cadena de extracción entre paréntesis. Deja que los errores inesperados escapen de un validador y prueba true y false directamente; un catch-all que devuelve false reporta una expresión rota como entrada inválida (una vez hizo que un primer error rechazara toda entrada).

## Tipos y runtimes

- **Los tipos generados llaman no nulo a todo argumento sin valor por defecto.** Una llamada que realmente pasa null falla el chequeo de tipos. Dilo en el sitio de llamada a propósito en lugar de aflojar el archivo generado. Hasta que se aplique la migración de una función nueva y se regeneren los tipos, una pequeña capa escrita a mano la sustituye, reemplazada por el archivo regenerado en el mismo cambio.
- **El cliente de la base de datos necesita un WebSocket global en Node.** Construye su cliente de tiempo real aunque nadie se suscriba, y falla en la construcción sin uno. Una versión mayor reciente de Node lo tiene; una anterior solo tras una bandera experimental. Ejecuta localmente la versión mayor de Node del host y fija el engine. Donde eso no se pueda garantizar, la configuración de integración agrega la bandera cuando el global no está definido, y todo script de Node que cree un cliente (un script de seed) corre con ella.
- **La herramienta de línea de comandos puede fallar por la política de scripts de instalación del gestor de paquetes.** Las versiones antiguas de la herramienta instalan su binario en un script postinstall, que los gestores de paquetes más nuevos bloquean por defecto o pueden configurarse para bloquear, así que el ejecutor falla. Fija una versión que no tenga tal script, o aprueba la antigua una sola vez.

## Cómo saber que funcionó

- Cada prueba de rechazo afirma estado, SQL state y mensaje con nombres de argumento reales.
- La versión mayor de cada proyecto está registrada.
- Una expresión con operadores JSON está entre paréntesis y un validador deja escapar los errores inesperados.
