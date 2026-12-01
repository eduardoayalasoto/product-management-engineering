# Migraciones de base de datos: archivos y aplicación contra un destino declarado

Propósito: Cómo se escriben y se aplican los cambios de esquema con la herramienta de línea de comandos contra un destino que declaras. Amplía `references/data-and-database-production.md`; las ventanas y la promoción están en `references/database-diagnostic-connection-and-promotion.md` y los backups en `references/database-backups-keys-and-mapping.md`.

Úsalo cuando escribas o apliques una migración, o construyas un wrapper de operador.

## Solo archivos

- Todo cambio de esquema es un archivo llamado `<timestamp>_<name>.sql`, ordenado e idempotente; el primero es el esquema del primer slice. Una migración aplicada nunca se edita: un cambio es un archivo nuevo y un error se corrige con uno compensatorio.
- Una migración que aún no piensas ejecutar no está en el directorio de migraciones. Un push aplica cada archivo pendiente ahí y una integración con git entrega al proveedor el directorio completo. Aparca la migración en un directorio hermano y devuélvela cuando se cumpla su precondición (cada runtime ejecutando el build que ya no necesita lo que ella elimina). Una vez una revocación quedó junto a la migración aditiva de la que dependía, así que el siguiente push habría aplicado ambas mientras dos cajas de worker aún necesitaban los permisos.
- Un archivo no aplicado cuyo timestamp ordena antes de uno ya aplicado recibe un timestamp nuevo posterior a él; las ramas paralelas producen esto, y de lo contrario el registro lo rechaza o necesita una bandera include-all.
- El panel es de solo lectura; un cambio hecho ahí no existe en ningún archivo. Mantén mínimo el archivo de configuración de la herramienta. El esquema es la fuente, no la memoria: lee las migraciones (las más nuevas primero) y los tipos generados antes de escribir una consulta.

## Aplicadas por la herramienta, contra un destino que declaras

Verifica la cadena de conexión dentro del comando que la usa, porque una verificación ejecutada como comando aparte no detiene nada. Mantén los archivos del operador fuera de git con cada valor entre comillas simples (un ampersand sin comillas en los parámetros de una URL termina la asignación y la variable queda vacía). Usa una subshell que cargue el archivo, verifique que la cadena nombra el proyecto previsto y luego ejecute la herramienta:

- Desarrollo: carga el archivo del operador de desarrollo, verifica (sin imprimir) que la cadena contiene el ref del proyecto de desarrollo, luego lista el registro y haz un dry-run de un push, todo con la opción explícita de cadena de conexión. Si el listado ya está alineado, registra «sin migración» y detente. De lo contrario lee el dry run, luego aplica como comando propio seguido de un segundo listado del registro.
- Producción es su propia ejecución, solo en un release y con el visto bueno del dueño, nunca en el mismo script que desarrollo. Su cadena codificada en porcentaje vive en un archivo de operador sin commit fuera del checkout de desarrollo, bajo un nombre que la app nunca lee. Verifica que pertenece al proyecto de producción registrado. Cárgala solo en el comando que la usa, ya que un entorno de sesión la expone a cada proceso que lanza el agente. Encadena con «and», no con punto y coma: un punto y coma ejecuta el comando después de un archivo que no se cargó, y una opción de cadena de conexión vacía va a la base de datos que nombren las variables libpq del shell, o a localhost. La cadena expandida es visible en la lista de procesos local, así que ejecuta en la máquina propia del operador. Una máquina sin IPv6 usa el session pooler.
- Lee primero (registro más dry run); aplica solo después de leer el dry run y de obtener el visto bueno del dueño en el chat; luego lista otra vez.

Para cualquiera de los dos destinos: lista primero; dry-run; aplica; lista otra vez. El segundo listado es el recibo, no la salida del push, que reporta lo que se intentó. El timestamp del archivo debe ser la versión que registra el registro. Después de aplicar, regenera los tipos desde ese destino y ejecuta las pruebas.

**Por qué cada comando recibe su propia cadena de conexión y nada está enlazado.** El destino debe declararse, nunca heredarse de un enlace o un archivo de configuración que haya quedado apuntando a otro lado. Un push con una bandera de enlace escribió una vez en el proyecto enlazado en lugar del tecleado. Una sonda encontró que la primera solicitud de una opción project-ref tecleada fue al ref tecleado aun estando enlazado a otro, pero no se confirmó adónde fue la conexión a la base de datos en sí, y las banderas de la herramienta no dicen cuál gana. Por eso ningún comando puede depender de cuál gana: nunca enlaces, y da a cada comando, lecturas del registro incluidas, la cadena propia de su base de datos.

- Después de cualquier comando que haya recibido una referencia de proyecto, borra el archivo de enlace que pudo haber escrito y verifica que ya no existe, haya tenido éxito o no el comando. Incluso una lectura de administración puede escribirlo.
- Una versión mayor más nueva de la herramienta puede mover o deprecar las banderas de destino, cambiar las banderas de seguridad de un comando de consulta y apuntar a la base de datos local cuando no se da ninguna. Fija una versión como dependencia de desarrollo para que la versión cuya ayuda leíste sea la que se ejecute, revisa primero la versión instalada y mueve cada comando, wrapper y línea de documentación en un solo cambio cuando actualices. Sin la dependencia instalada, el ejecutor descarga la versión más reciente, incluida una versión mayor nueva.

**Mantenlo en un script.** El wrapper verifica que la URL nombre desarrollo antes de escribir, no pasa ninguna bandera de enlace ni de project-ref, rechaza un ref solicitado que no sea el que nombra la URL, rechaza cualquier opción que no lea (para que una bandera de dry-run mal escrita no pueda convertirse en una ejecución real) y nunca imprime la cadena, su contraseña ni el error crudo de la herramienta.

**Quién aplica.** El agente de la sesión aplica las migraciones de desarrollo sin preguntar mientras nadie más dependa de ese proyecto (ningún compañero, ninguna demo, ningún dato necesario); de lo contrario pregunta primero. Un builder delegado nombra el comando. Las de producción se aplican solo en un release y con el visto bueno del dueño. Las migraciones de desarrollo nunca establecen el estado de producción: vuelve a leer ambos registros.

## Cómo saber que funcionó

- Cada comando nombra su destino por cadena de conexión y nada está enlazado.
- No existe ningún archivo de enlace después de un comando de administración.
- El registro leído antes y después de aplicar coincide con los archivos previstos.
