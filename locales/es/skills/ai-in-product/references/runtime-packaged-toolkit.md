# Operar un kit de agentes empaquetado

Propósito: qué se filtra por defecto a un runtime de subproceso de motor y cómo cerrar cada fuga: skills, servidores externos, instrucciones, permisos, entorno y alojamiento.

Úsalo cuando: el dueño pidió un kit empaquetado, un agente necesita un shell o las herramientas de archivos del motor, o un producto ya ejecuta uno. El valor por defecto y el contrato compartido están en `references/runtime-choice.md`.

## Kit empaquetado: cierra lo que se filtra

El motor sube desde su carpeta de trabajo recolectando carpetas de configuración e incluye skills propias, así que una ejecución por defecto ve más que el directorio del agente.

- **Skills:** pasa una lista exacta de permitidos con las skills propias del agente en cada llamada, nunca "all". La lista de permitidos oculta las skills no listadas del listado del modelo y de la herramienta de skills, pero sus archivos siguen en disco y son alcanzables mediante las herramientas de archivos y de shell, por lo que importan la protección de rutas y el límite de herramientas.
- **Servidores externos:** los registros a nivel de usuario se filtran, y la fuga es grande (los conectores de un desarrollador pueden agregar decenas de herramientas). Fijar una lista vacía de servidores significa "ninguno adicional", una lista de herramientas permitidas es solo aprobación, y solo la opción de configuración estricta carga exactamente los servidores que pasas en línea. Como desactiva toda fuente basada en archivos, el wrapper lee el archivo de servidores propio del agente y pasa los servidores en línea, expandiendo los marcadores de secretos desde el entorno de la app y convirtiendo la lista de permitidos por servidor en herramientas con nombre completo. Un script de descubrimiento lista lo que ofrece cada servidor sin llamada al modelo.
- **Instrucciones:** el motor carga su propio nombre heredado de archivo de instrucciones, no el tuyo, así que el wrapper lee por sí mismo el archivo de instrucciones del agente y lanza error si falta, y el directorio no contiene ningún otro archivo de instrucciones o el agente corre con dos juegos. Se midió que los archivos de instrucciones de la raíz del repositorio no se filtraban en una versión del SDK; la prueba en vivo es la que lo notaría si eso regresa.
- **Permisos y hooks:** fija el modo de permisos no interactivo con denegación por defecto y restringe las herramientas integradas a read, glob y grep. Un hook previo a la herramienta resuelve cada argumento de ruta (campos de ruta de archivo, path, glob y pattern) contra el directorio del agente y bloquea todo lo que esté fuera de él o cualquier archivo de entorno, porque una protección que bloqueaba solo las referencias al directorio padre y el nombre de archivo de entorno dejó pasar una ruta absoluta. Las herramientas propias de quien llama en la ejecución están exentas: una entrada llamada path ahí pertenece a la app, y la herramienta aplica su propio acceso. Un hook posterior a la herramienta registra cada archivo leído. La superficie de hooks de tiempo de desarrollo funciona como una barrera de producción.
- **Entorno:** la opción de entorno del subproceso reemplaza en lugar de combinar; quita los secretos de la app de él de forma deliberada.
- **Alojamiento:** nunca serverless (límites de tamaño, duración de ejecuciones, sin creación de procesos en el edge). Un producto cuyo sitio se despliega en serverless necesita un segundo host de larga vida, resuelto antes de un despliegue. Espera unos segundos de arranque en frío, un motor por conversación activa (medido en quince a veinte turnos concurrentes en una máquina pequeña; más allá de eso, agrupa sesiones calientes) y usa la exportación de telemetría para la observabilidad.

## Cómo saber que funcionó

- Una corrida en vivo muestra al kit exponiendo solo las skills, servidores y herramientas propias del agente, sin ningún conector de desarrollador presente.
- Una ruta fuera del directorio del agente es bloqueada por el hook, rutas absolutas incluidas.
- El despliegue corre en un host de larga vida, nunca en una función serverless.
