# Comandos de operador, ramas y cómo mostrar desarrollo al dueño

Propósito: las reglas que deben mantener en código los scripts que tocan un entorno, cómo se mapean las ramas a deploys, cómo registrar el mapeo de entornos verificado y cómo mostrar con seguridad un servidor de desarrollo al dueño. Extiende `references/environments-and-secrets.md`.

Úsalo cuando escribas scripts de operador (migrar, desplegar un worker, aprovisionar una máquina, rotar una key), configures deploys por rama, registres un mapeo de entornos o compartas una app de desarrollo en ejecución para una vista previa.

## Nunca infieras el destino, y registra lo que verificaste

- Registra el mapeo que verificaste con la fecha en que se revisó y el comando que lo mostró: qué proyecto, rama o instancia usa cada entorno y la versión mayor de cada base de datos.
- Una rama de desarrollo de una base de datos de producción puede pasar inadvertida: es hija del proyecto de producción y no aparece en los listados de proyectos. La lectura que hace el dueño de las ramas del proyecto de producción (dashboard o un token de producción de solo lectura con tiempo limitado) la muestra y señala a qué rama de git está ligada.
- Nunca infieras el destino a partir de un archivo de configuración por máquina. La configuración de un servidor de diagnóstico, un enlace de línea de comandos o algo similar está en gitignore, es por máquina, y lo último que nombró pudo haber sido producción. Revisa su URL antes de creer cualquier respuesta sobre el schema. (Una configuración de diagnóstico una vez nombró producción mientras las reglas aún permitían escrituras de migración a través de ella.)
- Los mapeos se mueven: una antigua base de datos de desarrollo fue una vez promovida a producción y se creó una nueva rama de desarrollo. Un mapeo en el documento es un recibo del día en que se revisó.
- Una vez que el producto corre más de lo que construye su host (un worker, una máquina, un login por componente), el mapeo se convierte en un inventario: cada cuenta, máquina, runtime y sus vínculos, hostname y checkout de operador, por entorno. Léelo de las APIs de los proveedores por nombre, con fecha; compara los valores en memoria y nunca escribas uno. (Una pasada de infraestructura que hizo esto encontró credenciales compartidas entre entornos que ningún documento mencionaba.)
- Al go-live el documento registra el mapeo de producción verificado con su fecha; esa línea es parte del terminado del go-live.

## Ramas

- La rama del producto es donde aterriza el trabajo de las etapas. La rama de producción (solo fast-forward, después de la puerta local, la revisión independiente y un visto bueno humano) es lo que el host despliega a producción. Hasta que exista la rama de producción, el host despliega la propia rama del producto, así que cada push a ella necesita antes una ronda de revisión.
- Al go-live la rama del producto se convierte en un deploy por rama: limita su entorno a los valores de desarrollo o empezará a escribir en producción. Fíjala antes de que entren los valores de producción, y vuelve a desplegar producción después de que entren. Los valores por rama existen en todos los planes de los hosts típicos; solo los scopes más amplios (builds, funciones, runtime) pueden ser una función de pago.
- O corre dos sitios, cada uno construyendo solo su propia rama, con deploy previews y deploys por rama apagados, de modo que no pueda existir un build de la rama del producto en el sitio de producción. Algunos hosts ignoran los ajustes de omitir y de ramas permitidas cuando un sitio se crea mediante su API, así que defínelos justo después de la creación y léelos de vuelta.
- Escribe los nombres de las ramas una sola vez, en el documento de release del producto, en el primer push.
- Si el repositorio es en sí un starter del que se copian los productos, su rama main es el starter reutilizable y nunca la línea de producción de un producto; en un producto hecho a partir de él, main suele ser la rama del producto.
- Una integración de base de datos ligada a una rama de git puede ejecutar migraciones en cada push: registra a qué rama está ligada y si aplica migraciones, con la fecha en que se leyó.

## Comandos de operador

Los scripts que corren contra un entorno son donde un destino equivocado hace más daño, así que mantienen estas reglas en código.

- El checkout elige el entorno. Los scripts leen el archivo de entorno del directorio donde corren, así que mantén un checkout de operador por entorno y di en la salida de cada comando cuál es. El checkout de producción está en la punta de la rama de producción, detached, y todo comando que construye o despliega un bundle allí rechaza un árbol que no sea esa punta o que tenga cambios locales: una promoción mueve la rama, no el checkout. (Un deploy desde un checkout de producción desactualizado una vez envió el código del release anterior, y su verificación de estado, corrida contra el mismo árbol viejo, aun así se leyó como actual.)
- Sin valor por defecto de producción. Una configuración que no nombra ningún destino se rechaza antes de hacer cualquier solicitud; nunca recurre a los nombres de producción. (Dos entornos que compartían una zona DNS significaban que una configuración de operador sin host nombrado podía haber redirigido los registros de producción.)
- Rechaza cualquier opción que un comando no lea, por comando, en lugar de ignorarla. (Una bandera de dry-run que se ignoraba desplegó de verdad el worker de desarrollo; una lista compartida de opciones permitidas una vez dejó pasar una opción de project-ref por un comando que nunca la leía.)
- Nunca repitas un valor, ni en la salida ni en un rechazo: un `--name=value` repetido imprime lo que se haya pegado ahí, incluida la contraseña de una cadena de conexión.
- Un secreto entra por stdin o nombrando la variable que lo contiene, nunca como argumento (`references/env-schema-and-host-values.md`).

## Mostrar desarrollo al dueño

Para una vista previa del dueño cuando el cambio no está en una URL de desarrollo desplegada, usa un quick tunnel de una herramienta de tunelización hacia tu servidor de desarrollo: imprime una dirección pública aleatoria que responde mientras el comando corre, sin cuenta ni DNS.

- Los servidores de desarrollo rechazan sus propios recursos de desarrollo (canal de hot-reload, chunks) a un origen que no conocen, así que a través del túnel la página nunca se hidrata y los scripts del proveedor de identidad nunca cargan. Permite el dominio del túnel en el ajuste de allowed-dev-origins de la configuración del framework (solo el servidor de desarrollo lo lee, así que producción no cambia), con un comentario que dé la razón.
- El comodín es un riesgo aceptado, dicho en voz alta: confía en cada host bajo el dominio del proveedor del túnel, no solo en el tuyo, siempre que el servidor de desarrollo corre, así que una página que alguien más sirva por un túnel y abra en tu navegador podría cargar los scripts de tu servidor de desarrollo. Se acepta porque requiere un señuelo dirigido y llega solo a desarrollo, mientras que nombrar el host de cada túnel significaría editar la configuración en cada vista previa.
- El inicio de sesión funciona a través del túnel con una instancia de identidad de desarrollo.
- La dirección es pública: cualquiera que la tenga llega a la app de desarrollo, con keys de desarrollo y la base de datos de desarrollo. Por eso tuneliza solo desarrollo, nunca nada que contenga datos de producción; envía el enlace al dueño y a nadie más (nunca un commit, un documento, un issue o un canal público); nunca lo pongas en la configuración de un runtime desplegado (una base de enlaces definida con una dirección de túnel la graba en cada enlace que ese runtime envía, y todos se rompen cuando el túnel se cierra; un worker de desarrollo se desplegó así una vez); y cuando el dueño termina, detén el túnel y el servidor de desarrollo y dilo.
- En un worktree cuya carpeta de dependencias es una junction hacia otro checkout, el bundler por defecto puede negarse a correr; arranca el servidor con la bandera del bundler alterno.

## Cómo saber que funcionó

- Cada comando de operador imprime a qué entorno apunta y se rechaza cuando no nombra ninguno.
- El checkout de producción se niega a construir desde un árbol que no sea la punta de la rama de producción.
- Después de una vista previa, el túnel y el servidor de desarrollo están detenidos y la dirección no aparece en ninguna parte del repositorio.
