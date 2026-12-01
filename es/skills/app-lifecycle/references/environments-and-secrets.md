# Ambientes, configuración y secretos

Mantiene separados desarrollo y producción y explica cómo se mueven entre ellos la configuración y los secretos. Úsalo cuando configures un ambiente, agregues una variable, entregues una credencial a un agente o rotes una llave.

## La separación

| | Desarrollo | Producción |
|---|---|---|
| App | Corre en la máquina del desarrollador, más un sitio de desarrollo desplegado opcional | Se despliega solo desde la rama de producción |
| Identidad | La instancia de desarrollo del proveedor de identidad | Su instancia de producción, con sus propias llaves |
| Datos | Un proyecto de base de datos de desarrollo propio (o, a elección del dueño, una rama de producción) | El proyecto de base de datos de producción |
| Configuración | Un archivo local, nunca versionado | Las variables de entorno propias del host |

- La app se niega a compilar y arrancar con una configuración parcial.
- Nunca emparejes la instancia de identidad de un ambiente con la base de datos del otro, ni siquiera por un día: cada inicio de sesión escribe filas ligadas a los ids de usuario de esa instancia.
- Un placeholder en el documento de ambientes significa "todavía no"; la etapa que crea esa cosa lo llena.

## Registra el mapeo verificado

- Registra qué proyecto, rama o instancia usa cada ambiente, la versión mayor de cada base de datos, la fecha de verificación y el comando que lo mostró. Vuelve a leerlo, nunca lo recuerdes: los mapeos se mueven (una base de datos de desarrollo puede promoverse a producción).
- Nunca infieras el destino a partir de un archivo por máquina (la configuración de un servidor MCP, un enlace de CLI). Lo último que nombró pudo haber sido producción.
- Una rama de desarrollo de la base de datos de producción puede pasar inadvertida: es hija de producción y puede no aparecer en los listados de proyectos. El dueño la lee en la consola del proveedor.
- Una vez que el producto corre más de lo que construye su host, el mapeo se convierte en un inventario de cada cuenta, máquina, runtime, hostname y checkout de operador por ambiente, leído de los proveedores y fechado.

## Ramas y comandos del operador

- La rama del producto es donde aterriza el trabajo. La rama de producción solo avanza en fast-forward, tras el gate local, una revisión independiente y el visto bueno de una persona. Mientras no exista, cada push a la rama del producto despliega, por lo que cada push necesita una revisión antes.
- Al salir a producción, acota el deploy de la rama del producto a valores de desarrollo (una variable por rama) o corre dos sitios que compilan cada uno solo su propia rama. De lo contrario escribe en producción.
- Un checkout de operador por ambiente. El de producción está en la punta de la rama de producción y rechaza un árbol que difiera o tenga cambios locales.
- Las herramientas del operador no tienen un valor por defecto de producción: un comando que no nombra destino se rechaza antes de cualquier petición.
- Rechaza cualquier opción que un comando no lea. Nunca muestres un valor, ni siquiera en un rechazo.
- Un secreto entra por stdin o nombrando su variable, nunca como argumento (historial, listas de procesos).
- Un túnel de vista previa hacia un servidor de desarrollo es público: solo desarrollo, enviado solo al dueño, nunca en la configuración de un runtime desplegado, cerrado después.

## Variables

Toda variable nueva recibe tres cosas en el mismo cambio: un placeholder en el archivo de ejemplo versionado, una fila en el documento de variables y una línea en el esquema que falla cuando falta.

Columnas del documento de variables: nombre, usada por, alcance (servidor, cliente, prueba, ambos), fuente, rotación (qué cuesta), riesgo si se filtra (ninguno, bajo, medio, alto, crítico).

- Ningún secreto está jamás del lado del cliente. Solo el prefijo público del framework llega al navegador, y todo valor así debe ser seguro de publicar.
- El esquema corre en el build y al iniciar el dev, no solo al arrancar, porque los valores públicos se compilan en el bundle. Una cadena vacía cuenta como no establecida. Una falla lista todos los problemas y nunca muestra un valor. Se verifica la forma de cada llave donde el proveedor la da, y una variable pública rechaza un valor con forma de secreto.
- Tipos y manejo: la URL pública de la app (se establece en el deploy; toda URL entregada es permanente); secretos generados (firma de cookies, peppers de tokens: se generan ahora, los de producción se generan nuevos, nunca se copian); llaves irreemplazables (llaves de cifrado, firma de enlaces: guarda una copia fuera de la máquina, lístalas como irreemplazables); llaves secretas de base de datos e identidad (críticas); secretos de firma de webhooks (vacíos hasta que se necesiten); interruptores opcionales (vacío significa apagado, no roto); interruptores solo de desarrollo (una redirección que envía todo el correo a una dirección de descarte: restringida al servidor de desarrollo y a su propia bandera, rechazada por todo build y deploy de producción); pares (ambos establecidos o ambos vacíos); valores del operador (uno por ambiente, leídos solo por scripts).
- Si un build o servidor de desarrollo alguna vez corrió con un secreto en una variable pública, ese secreto fue servido: rótalo.
- El host no lee el archivo local. Un cambio necesita un nuevo deploy (un rebuild para valores de tiempo de build). Marca cada secreto como secreto.

## Dónde vive cada copia, y cómo rotar

Cada titular guarda su propia copia: el host, cada worker, cada caja, los archivos del operador. Cuando hay más de uno, mantén una tabla: secreto, creado por, copias en cada ambiente, leído en tiempo de ejecución por, qué pasa si se pierde. Incluye las copias que no deberían existir (worktrees obsoletos, respaldos de archivos env) y las que faltan.

Una rotación planeada revoca al final:

1. Crea el valor nuevo junto al viejo donde el proveedor permita dos.
2. Ponlo en cada titular, incluidos los archivos del operador, y despliega cada uno. Un push redespliega solo la app.
3. Verifícalo por un camino que use a cada titular (un correo real, un ping real).
4. Revoca el valor viejo. Actualiza el archivo del operador antes del siguiente deploy o el deploy vuelve a poner el valor viejo.

Las llaves que sellan datos almacenados y los secretos de firma de enlaces se rotan solo después de una filtración, con un paso de recifrado o de reemisión. Registra cada rotación.

## Quién guarda el acceso a proveedores

- El dueño crea cada credencial de proveedor que usa el agente; el agente no genera ninguna (se exceptúan los secretos generados por la app).
- Pide el token más pequeño que ofrezca el proveedor, uno por ambiente, y regístralo al crearse (permisos, quien lo creó, vencimiento, costo de rotación); algunos no pueden leer de vuelta su propia política.
- Donde solo existen tokens de toda la cuenta, acótalos en el tiempo y revócalos después de la configuración; cierra también las sesiones de CLI.
- Las llaves secretas de configuración creadas para el agente se eliminan después; si usó las propias de la app, rótalas.

## El dominio, en orden

Cada paso espera a que el anterior esté verificado.

1. El dueño agrega la zona DNS, compara los registros importados con el DNS actual, establece los registros como solo DNS salvo que un host deba quedar detrás del proxy, desactiva DNSSEC antes de cambiar los servidores de nombres y espera hasta que la zona esté activa.
2. Registros de correo y del proveedor de identidad, exactamente como se listan, solo DNS, hasta que estén verificados.
3. El dominio personalizado del host en el sitio que sirve producción. Reapuntar un registro vivo espera el visto bueno del dueño.
4. Llaves de producción en el host solo después de fijar la rama del producto a valores de desarrollo, y luego un deploy nuevo.

Un hostname nuevo falla para algunos terceros durante unos veinte minutos: reintenta con un temporizador. Mantén una tabla de cada hostname, con proxy o sin él, y por qué. Antes de los primeros usuarios: tokens acotados y registrados, llaves de configuración eliminadas, secretos marcados, archivos del operador copiados a un administrador de contraseñas, `robots.txt` servido y leído en cada host con proxy, un monitor externo sobre la ruta de salud y el host de inicio de sesión, y la decisión del dueño sobre TLS mínimo, HTTPS forzado, HSTS (primero un max-age corto), CAA, DNSSEC y política de correo.

## Lista de verificación previa a la salida a producción

- [ ] La identidad y la base de datos de producción tienen sus propias llaves; ninguna compartida, credenciales del operador incluidas.
- [ ] Todo secreto que un archivo env local haya tenido alguna vez en el historial está rotado; ninguno de esos archivos está versionado salvo una plantilla. El historial nunca se reescribe para ocultarlos.
- [ ] Toda variable pública es segura de publicar.
- [ ] Toda variable de deploy está establecida en el host; secretos marcados; secretos generados nuevos.
- [ ] Ningún valor solo de desarrollo existe en un titular de producción; el build de producción rechaza uno.
- [ ] Las llaves irreemplazables tienen una copia fuera de la máquina; el archivo de ejemplo y el documento de variables listan cada variable que lee el código.

## Cómo saber que funcionó

- Cada variable que lee el código tiene una fila que indica dónde vive en cada ambiente.
- Una verificación de una línea nombra qué base de datos e instancia de identidad usa cada ambiente, con la fecha.
- Una rotación ensayada retiró una llave sin que fallara ningún titular.
