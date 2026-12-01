# Datos y base de datos en producción

Principios para operar una base de datos relacional alojada detrás de un producto construido con IA: quién guarda qué credencial, cómo se hace cumplir y se comprueba el aislamiento, cómo se entregan los cambios de esquema y las trampas de consultas y conexiones. Úsalo cuando agregues una tabla, consulta, migración o credencial de base de datos, o cuando un error de base de datos no tenga sentido.

Donde los valores por defecto o los quickstarts de un proveedor contradigan este archivo, gana este archivo. Usa las skills de agente propias del proveedor para el detalle de la API, fijadas en un lockfile y actualizadas deliberadamente.

## Principios en cualquier base de datos alojada

- Cada runtime guarda su propia credencial; solo el servidor de la app guarda la que omite la seguridad a nivel de fila.
- El aislamiento vive en código que puedes probar, no en políticas que esperas que estén bien.
- El esquema son archivos, aplicados a un destino que tú declaras, nunca uno que un archivo de configuración recuerda.
- Un deploy y una migración son dos actos separados, a menos que una integración los una. Sabe cuál tienes.

## Las decisiones

1. **Un módulo solo de servidor guarda la llave privilegiada**, sin persistencia de sesión. Ningún navegador guarda jamás una llave de base de datos: sin consultas desde el navegador, sin llave pública en el código de la app. Cada otro runtime (worker, job, caja) recibe su propia credencial, nunca esa llave.
2. **La seguridad a nivel de fila está activada con cero políticas en cada tabla**: denegar todo para cada rol que no pueda omitirla. Por lo tanto no es el aislamiento de inquilinos; lo son las funciones de autorización y sus pruebas (`/pm:access-control`).
   - Revoca los permisos públicos, anónimos y autenticados y los privilegios por defecto del creador, incluido el valor global de ejecutar-para-público en funciones nuevas (una revocación por esquema lo deja).
   - Las vistas se ejecutan como el invocador.
   - Ninguna función de definidor privilegiado salvo las que llama la credencial de un segundo runtime y un trigger que escribe para un escritor restringido, cada una con ruta de búsqueda vacía y fijada por firma exacta.
   - Una prueba de catálogo enumera cada esquema protegido, incluidos los objetos futuros. Los permisos heredados son deuda fijada, nunca un valor por defecto.
3. **La base de datos nunca ve el token del proveedor de identidad.** Las escrituras se quedan del lado del servidor. Reabre solo si llega el tiempo real desde el navegador.
4. **Los cambios de esquema son solo archivos de migración**: ordenados, idempotentes, nunca editados una vez aplicados. El panel es de solo lectura. Lee las migraciones (la más nueva primero) y los tipos generados antes de escribir una consulta.
5. **Una migración la aplica la CLI contra un destino que declaras**, nunca mediante un servidor MCP y nunca por un proyecto vinculado. Fija la versión de la CLI; cada comando nombra su propia base de datos con cadena de conexión. Nunca dependas de qué bandera gana cuando un enlace y un destino escrito discrepan.
6. **MCP es para mirar**, solo lectura, para logs o asesores en un proyecto de desarrollo separado. Verifica su URL antes de creer cualquier respuesta.
7. **Sabe si un push aplica migraciones**, y lee el registro de migraciones antes de cada promoción (`references/changes-backups-and-recovery.md`).
8. **Mantén el esquema nuevo compatible con cada build que sigue sirviendo**, y mantén las migraciones que contraen estacionadas fuera del directorio de migraciones.
9. **Proyectos de desarrollo y de producción separados, cada uno con su propio juego de llaves.** Registra el mapeo verificado con su fecha.

## Aplicar una migración

1. Lista primero el registro de migraciones. Si está alineado, registra "sin migración" y no ejecutes ninguna escritura.
2. Haz un dry-run para ver exactamente qué archivos correrían.
3. Aplica. Producción solo tras el visto bueno del dueño.
4. Lista de nuevo. El segundo listado es el recibo, no la salida de la aplicación.
5. Regenera los tipos desde ese destino y corre las pruebas.

- Carga la cadena de conexión desde el archivo del operador solo en ese comando y verifica, sin imprimirla, que nombra el proyecto previsto, dentro del mismo comando.
- Desarrollo se aplica sin preguntar solo mientras nadie más dependa de él. Un constructor delegado nombra el comando; el coordinador lo ejecuta.
- Después de cualquier comando que tomó una referencia de proyecto, elimina el archivo de enlace que pudo haber escrito y comprueba que ya no existe.
- Una migración que no piensas ejecutar todavía no está en el directorio de migraciones. Un archivo sin aplicar que se ordena antes de uno aplicado toma una nueva marca de tiempo posterior.

## Un segundo runtime

- Un rol de grupo sin login por componente, con uso sobre su esquema y ejecución solo de las funciones de ese componente; ningún privilegio de tabla, secuencia ni creación en ningún lugar. Un login por ambiente, que nunca omite la seguridad a nivel de fila.
- Sus funciones son de definidor privilegiado, cada una con ruta de búsqueda vacía.
- Los logins son por ambiente y no forman parte del contenido de las migraciones, porque llevan una contraseña: genérala localmente, guárdala primero en el archivo del operador, establécela mediante un archivo SQL escrito fuera del repositorio, elimínalo en el mismo paso y nunca escribas la contraseña en un comando. Redespliega ese componente en el mismo minuto.
- Prueba el límite con un login real: debe ser rechazado en cada tabla, en las funciones de otros componentes y en las funciones de la app, y una función nueva no debe concederle nada.
- Detrás de un proxy de pooling que almacena lecturas en caché, apaga el caché, o una llamada a función que escribe podría responderse desde el caché y no registrarse nunca.
- Restringir los privilegios de un runtime existente es expandir y contraer.

## SQL programado

Un trabajo programado llega a cada base de datos que alcanza su migración, incluidas las ramas de desarrollo, y corre con el rol de su programador. Si ese rol omite la seguridad, el SQL del trabajo es su única autorización. Afirma en la prueba de catálogo el nombre, el horario y el comando de cada trabajo, registra la hora de la última ejecución exitosa en la transacción que hace el trabajo, reporta su antigüedad en la ruta de salud y dale un testigo externo (un ping de heartbeat al tener éxito, con la URL secreta guardada en el almacén de secretos, nunca en una migración versionada).

## Proyectos, llaves y backups

- Variables: la URL de la base de datos (baja), la llave privilegiada (crítica: toda la base de datos), una llave pública solo de pruebas (nunca en el esquema del runtime), URLs por componente y la cadena de conexión de administrador de producción (solo operador, crítica). Ninguna lleva jamás el prefijo público.
- Rota la llave privilegiada creando una nueva junto a la vieja, actualizando a cada titular, verificando y luego eliminando la vieja (la eliminación es irreversible).
- Lee la postura de backups y si la recuperación a un punto en el tiempo está activada; con solo backups diarios, el punto de recuperación es de hasta un día. Ensaya la restauración (`references/changes-backups-and-recovery.md`).
- Registra cada configuración del panel con su fecha de verificación: vínculos de ramas, la integración y su opción de deploy, configuración de backups, exigencia de SSL, restricciones de red. Una captura de pantalla registra la intención, no el valor vivo.

## Trampas

- Las lecturas del servidor nunca deben almacenarse en caché: pon no-store en el fetch del cliente y fuerza renderizado dinámico en las páginas que leen datos vivos.
- El tipo de retorno de una función no puede ampliarse con create-or-replace.
- Un borrado rechazado sobre una llave restrict cambió su SQLSTATE en Postgres 18 (la violación de llave foránea pasó a ser violación de restrict). Registra la versión mayor de cada proyecto; pueden diferir y nada anuncia el cambio.
- El estatus HTTP de un RPC se deriva de su SQLSTATE: no-data-found aparece como error de servidor, una firma de función faltante parece not-found, y un código de falla de serialización puede llegar sin ningún código. Lanza tus propios not-found y conflict con códigos personalizados que se mapeen a los estatus que quieres.
- Una variable de bucle procedural con el mismo nombre que un alias de tabla falla solo en tiempo de ejecución. Un driver envía un arreglo de JavaScript como arreglo de base de datos, así que enlaza una columna JSON con JSON convertido a texto y un cast.
- Pon entre paréntesis la extracción de JSON junto a otros operadores.
- El host directo de la base de datos puede ser solo IPv6; desde una máquina sin IPv6 usa el session pooler, cuya falla de otro modo parece una contraseña equivocada. Los transaction poolers no soportan prepared statements.
- TLS es lo que pida cada URL, y los drivers difieren en lo que significa "require". Verifica el certificado donde sea posible y activa la exigencia solo cuando cada URL pida TLS.
- Un proyecto de desarrollo alojado falla de forma intermitente: busca en todo el log rojo cuerpos de error HTML antes de culpar a una prueba.

## Cómo saber que funcionó

- Cada cambio de esquema llegó a cada base de datos por una migración del repositorio, con un registro de migraciones leído antes y después.
- Una prueba de catálogo demuestra que ninguna llave de cliente puede leer una tabla directamente.
- Cada configuración del panel está registrada con fecha.
