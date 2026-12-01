# El esquema de entorno, los valores del host y la auditoría de fugas en el historial

Propósito: El contrato del esquema de entorno, cómo fijar valores en el host de forma segura y cómo auditar el historial del repositorio en busca de secretos filtrados antes del go-live.

Úsalo cuando escribas o revises el esquema, fijes valores en el host, o audites un repositorio antes del go-live. Qué agregar por variable está en `references/variables-and-schema-in-depth.md`.

## El contrato del esquema

La configuración del runtime se valida en un solo módulo de esquema; un valor requerido ausente es una negativa a construir y a arrancar.

- Corre desde la configuración de build en el build y en el arranque de dev, no solo en la primera solicitud: un valor público se inserta en línea cuando corre el build, así que una verificación al arrancar llega después de la fuga y los chunks estáticos se sirven sin ninguna verificación en el momento de la solicitud.
- Mantén el módulo puro (sin marcador server-only) para que la configuración de build y la suite unitaria puedan importarlo; envuélvelo en un módulo server-only para la app.
- Una cadena vacía cuenta como no definida. Descarta los valores vacíos antes de analizar, ya que un `KEY=` pelado copiado del ejemplo pasaría de otro modo una verificación simple de cadena.
- Una falla lista todos los problemas en un solo mensaje y nunca repite un valor.
- Verifica la forma de cada llave donde el proveedor da una, y haz que toda llave con prefijo público rechace un valor con forma de secreto. Una prueba unitaria fija el rechazo y que el mensaje no contenga el secreto. (El archivo de entorno de un producto contenía una vez la llave secreta del proveedor de identidad en la variable publicable; se detectó antes de construir algo con ella.)
- Un build de producción rechaza todo valor solo de desarrollo y un interruptor de evaluación local salvo que la URL de la app sea loopback.
- Un host que aísla los secretos del build igual recibe la mitad pública y lo que el build lee validado en el build; el resto solo de servidor se verifica al arrancar.
- Requerido y opcional difieren y el esquema dice cuál es; un valor opcional ausente apaga una función, fijado en ambas direcciones.
- Los valores solo de prueba y solo de build los verifica su arnés o script, nunca el esquema del runtime.

Si un build o servidor de dev corrió alguna vez con un secreto en una variable pública, ese secreto se sirvió (insertado en cada chunk de cliente o entregado por el servidor de dev). Rótalo.

## Fijar valores en el host

- El host no lee el archivo local. Cada variable que necesita el deploy se fija en el entorno propio del sitio, y los valores públicos deben estar presentes en el build.
- Cualquier cambio surte efecto solo en un deploy nuevo, y los valores de build solo en una reconstrucción.
- Marca cada secreto como secreto. Una variable simple del host puede ser leída de vuelta por cualquiera con acceso al sitio o a un token de cuenta; una marcada como secreta es de solo escritura una vez guardada, así que el archivo del operador puede ser la única copia legible.
- Un secreto nunca va en una línea de comandos. Pásalo por stdin o nombra la variable que lo contiene; los argumentos quedan en el historial del shell y en los listados de procesos. Donde una herramienta toma el secreto solo como argumento (la bandera de cadena de conexión de una herramienta de base de datos), expándelo desde la variable del archivo del operador para que el valor nunca llegue al historial ni a una transcripción, y ejecútala solo donde nadie más pueda leer la lista de procesos: la máquina del operador, o para una cadena de desarrollo solo un runner de CI con el eco de comandos apagado. La cadena de producción se queda en la máquina del operador. Una contraseña que una sesión imprimió se rota el mismo día.
- El trabajo de un agente con un proveedor corre con un token que emite el dueño para ello, con scope a un entorno donde sea posible y registrado, o de lo contrario de vida corta y retirado después (`references/provider-access-who-holds-what.md`); cualquier volcado temporal que haya contenido valores se borra en la misma sesión.
- En el go-live el deploy de la rama del producto recibe valores de desarrollo o escribe en producción.

## Auditoría de fugas del historial del repositorio antes del go-live

- Todo secreto que un archivo local de secretos haya fijado alguna vez en el historial se rota, y ninguno de esos archivos está versionado salvo una plantilla sin secretos.
- Primero completa el clon: confirma que no es superficial (shallow; de lo contrario trae el historial completo), luego trae cada rama y etiqueta y, en los hosts que los exponen, cada ref de pull o merge request. Lista cada archivo de estilo env que alcance cualquier ref con un log de historial completo, sin objetos de reemplazo, restringido a patrones de nombres de archivos env.
- Esa lista no puede mostrar un commit al que ya no llega ningún ref, que el host puede seguir sirviendo por id (una rama con force push o borrada, una etiqueta movida, un merge request vencido, un commit de un fork). Una vez que el código ha estado en un host de código, rota cada secreto aún vigente que un archivo así pudo haber fijado, listado o no. Una llave de desarrollo o de prueba es un secreto; un marcador de posición o un valor público por diseño no lo es. Juzga cada uno sin imprimirlo.
- Rota como en el caso de una llave filtrada, incluida una contraseña dentro de una cadena de conexión. Nunca reescribas el historial para ocultarlos: los clones y forks conservan los commits.

## Cómo saber que funcionó

- Un build con una variable requerida ausente, un par a medio definir o un secreto en una variable pública falla con un mensaje que nombra el problema y no imprime ningún valor.
- Ningún secreto aparece jamás en una línea de comandos ni en una transcripción.
- Una auditoría de fugas lista cada archivo de estilo env en el historial y cada secreto vigente que pudo haber contenido se rotó.
