# Base de datos: conexión de diagnóstico, comportamiento del push y promoción

Propósito: Cómo usar con seguridad una conexión de diagnóstico de solo lectura, averiguar si un push aplica migraciones, y manejar la ventana, la promoción y el rollback.

Úsalo cuando configures una conexión de diagnóstico o promuevas un release que lleva cambios de esquema. La aplicación de migraciones está en `references/database-migrations-and-promotion.md`.

## Una conexión de diagnóstico es para mirar

Instala un servidor de diagnóstico de solo lectura solo cuando necesites los logs o los advisors de desarrollo, en un proyecto de desarrollo separado con su propio token. Para una rama de desarrollo de producción elegida por el dueño, usa su cadena de conexión a través de la herramienta y deja sin configurar el servidor de diagnóstico.

- Nunca apliques una migración a través de él: sella la migración con la hora en que corre, así que el registro y el directorio se desalinean. Sus lecturas tienen el mismo borde: su listado de migraciones responde sobre lo que nombre su configuración y puede dar un visto bueno seguro sobre la base de datos equivocada. Revisa su URL antes de creer cualquier respuesta sobre el esquema; la configuración está en gitignore y es por máquina.
- El dueño emite un token con scope, de solo lectura y solo de desarrollo, definido en una variable de entorno fuera del chat, en el entorno en que arranca el agente (un token pegado en el chat se revoca; si se define después de que el agente arrancó, reinicia la sesión para que lo herede). Registra el servidor con el token referenciado por el nombre de la variable en un encabezado entre comillas simples para que el shell escriba el nombre, no el valor. Verifica sin imprimir: el archivo de configuración del proyecto debe contener la referencia literal a la variable; cualquier otra cosa significa que se escribió un valor, así que quita el servidor y pide al dueño que revoque y vuelva a emitir el token. El inicio de sesión desde el navegador otorga toda la organización; cierra sesión y revoca cualquier token que haya emitido. Mantén su archivo de configuración fuera de git; reinicia, pide al dueño que apruebe el servidor, revisa su URL configurada y confirma que responde sobre el mismo proyecto de desarrollo.

## ¿Un push aplica migraciones?

Di cuál es el caso, con la fecha en que se leyó. Por defecto el deploy de un host construye código y nunca toca la base de datos, y nada avisa; enviar código que llama a una función que producción no tiene es un error de servidor en cada página que la llama. La integración con git de un proveedor aplica las migraciones nuevas en un push a la rama que sigue producción cuando su opción de deploy a producción está activa (una opción, apagada salvo que se configure), sin orden respecto del build del host. Para saber cuál: el dueño lee las ramas del proyecto de producción (si el branching está activo y qué rama de git sigue); cada push a esa rama lleva entonces una verificación de preview; la opción de deploy en sí solo es visible en el panel, así que si nadie la ha leído, trátala como activa. De cualquier forma, aplica con la herramienta antes del push, para que el push no encuentre nada pendiente y un build y una ejecución de migración no compitan.

## La ventana, antes de una promoción, después de un deploy

Las reglas de la ventana (cada build que aún sirve sobrevive al nuevo esquema; expandir y contraer; aparcar las migraciones que contraen; nombrar la ventana en el go/no-go) están en `references/changes-backups-and-recovery.md`. Agrega estas verificaciones.

- **Antes de una promoción:** confirma que cada cambio es un archivo; lee el registro de producción (una columna remota vacía nombra una migración pendiente); revisa el dry run y la ventana de cada fila y runtime pendiente; aplica inmediatamente antes de promover y después del visto bueno del dueño; vuelve a leer el registro y verifica la alineación. En el primer go-live un proyecto de producción nuevo toma todos los archivos en un solo push; lee el registro otra vez antes de promover. Una rama de desarrollo elegida por el dueño conserva su cadena de conexión distinta.
- **Después del deploy:** la verificación del registro es anterior a la promoción, así que no puede probar que el código desplegado se encontró con el esquema desplegado. La prueba es una lectura que llega a la base de datos mediante un id imposible de adivinar que no puede existir: una ruta pública que responde 404 con el not-found propio del producto fue a la base de datos y volvió. Cualquier otra cosa se registra como fallida y su causa se busca a partir del código de error en el cuerpo antes de cualquier escritura en producción. Una solicitud, sin cuenta, sin escritura. Nombra esa ruta en el mapa de cobertura y verifica cada punto de entrada que lee a través de la misma función. Elige la sonda teniendo presentes las trampas de los códigos de estado: el not-found propio de un producto levanta un código de not-found personalizado, y una respuesta de función inexistente también es un 404, así que lee el not-found propio del producto en lo que devuelve la ruta, nunca solo el estado; una respuesta de función inexistente no es por sí sola una migración faltante.
- **Rollback:** el esquema solo avanza; vuelve a desplegar un build anterior solo cuando se sepa que corre contra el esquema actual, restaurando antes los objetos eliminados con una migración hacia adelante probada; luego corrige hacia adelante.

## Cómo saber que funcionó

- Una sonda 404 desplegada para un id imposible de adivinar devuelve el not-found propio del producto.
- El comportamiento del push (si aplica migraciones) está escrito con la fecha en que se leyó.
- Cada migración pendiente nombra su ventana y sobrevive a cada build que aún sirve.
