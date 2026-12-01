# Reglas de prueba aprendidas de defectos: servidores, navegadores, entorno, archivos generados

Propósito: las reglas que impiden que una suite pruebe la compilación equivocada, el entorno equivocado o un diseño que no puede ver. Cada una existe porque una corrida en verde mintió alguna vez. Las específicas de Windows están marcadas.

Úsalo cuando: una suite de navegador se comporta distinto en otra máquina, una aserción discrepa del código fuente que acabas de editar, detienes una corrida a la mitad o generas archivos de prueba con herramientas. Las reglas de lectura y aserciones están en `references/test-rules-reading-runs.md`. Las reglas de navegador, diseño y mismo origen están en `references/test-rules-browsers.md`.

## Servidores, compilaciones y worktrees

- **Nunca reutilices un servidor existente.** Un servidor reutilizado puede ser una compilación anterior a tu cambio; un puerto ocupado debe hacer fallar la corrida de forma ruidosa. Cuando una aserción discrepa del código fuente que acabas de editar, verifica qué responde en el puerto antes de cambiar código.
  - Detener un shell no detiene el servidor. En Windows un shell detenido puede dejar un proceso hijo reteniendo el puerto y sirviendo la compilación vieja; encuentra el proceso que posee el puerto y detén ese, nunca uno que no iniciaste.
  - Un servidor iniciado a mano no es el servidor del arnés: copia su entorno además de su comando (incluidos los valores de tiempo de compilación) o deja que el ejecutor lo inicie.
- **Detener una compuerta a la mitad deja huérfanos** (scripts de verificación, un servidor, un árbol de navegador headless) que rompen la siguiente corrida de formas ajenas al cambio. Encuentra y detén lo que inició antes de volver a ejecutar.
- **Después de hacer merge de una actualización de dependencias, reinstala en local;** una instalación limpia en otro lugar sigue verde mientras tu árbol local conserva la vieja.
- **Ejecuta las suites de navegador de una en una.** Las suites autenticada y visual comparten un servidor y cuentas de prueba, y cada una restablece lo que esas cuentas poseen.
- **Un constructor aislado en un worktree vinculado puede no poder hacer commit,** porque el índice del worktree vive en los metadatos del checkout principal. Permite esa carpeta, o di en el encargo que el agente de la sesión hace los commits.
- **Nunca elimines un worktree cuya carpeta de dependencias es un enlace a otro checkout.** Una eliminación forzada borra a través del enlace y vacía el otro checkout, matando cualquier compuerta que corra desde él. Borra primero el propio enlace (en Windows, elimina una junction con el comando de eliminación de directorios, que deja intacto su destino), luego el worktree; o dale al worktree su propia instalación. Mientras un árbol esté vinculado, ejecuta solo pruebas unitarias y llámalo evidencia unitaria, nunca evidencia de navegador o servicio.
- **El typecheck cubre las pruebas; mantén amplio el include.** Los ejecutores de pruebas transpilan sin verificar tipos, así que estrechar el include deja pasar indefinidamente errores de tipos en las pruebas. Ejecuta sin caché incremental: una caché sobrante reportó cero errores cuando existían veintidós. Mantén las configuraciones de un solo uso fuera del include o bórralas antes de la compuerta.
- **Un fixture que escucha solo en IPv4 falla donde el nombre local se resuelve a IPv6.** Enlaza ambos o conéctate a la dirección explícita.
- **Una compilación puede editar tu archivo de configuración en silencio,** agregando sus propios directorios de tipos a la lista include. Confirma los globs una vez para los directorios de compilación propios del arnés; revierte ese bloque para una compilación de un solo uso.
- **Una compilación puede detenerse una vez por un aviso conocido en el framework instalado,** de modo que una suite de navegador reporta solo que su servidor no pudo iniciar. La corrección es actualizar, de inmediato cuando es crítico, nunca reintentar pasando por encima.

## El entorno del arnés

- **Un worker hereda el entorno del proceso que lo creó, y nada posterior.** Un token que todo worker necesita se obtiene en la preparación global, que corre antes de que exista cualquier worker.
- **Un proveedor de identidad puede poner una pantalla delante de la tuya.** Un inicio de sesión que tiene éxito y una espera de dirección que de todos modos agota el tiempo es el síntoma de un arnés que no llevó la cuenta más allá de ella.
- **Un valor predeterminado del arnés decide lo que afirma cada prueba.** Un esquema de color predeterminado puede cambiar la paleta de toda suite sin editar ninguna prueba; fíjalo y di por qué.
- **El archivo de entorno local del desarrollador también es un valor predeterminado del arnés: fija cada ajuste opcional en el módulo de servidor compartido.** El servidor carga ese archivo por sí mismo y nunca sobrescribe una llave ya fijada, una cadena vacía incluida. Fija el estado apagado como cadena vacía (el código debe leerla como no definida), el estado encendido como un valor obviamente falso enviado a un sustituto determinista, pon junto a cada pin un comentario que diga qué estado afirma y dónde se cubre el otro, y sostenlo con una prueba unitaria: cada llave opcional está fijada o nombrada en una lista de excepciones con una razón. Sin fijar, una aserción pasa, falla, se vuelve vacua o se convierte en una verificación en vivo de un tercero según la máquina que la ejecute.
- **Todo lo demás que escribe en el entorno de desarrollo compartido es parte del arnés:** un worker en segundo plano, otra sesión con sesión iniciada como cuenta de prueba. Aparta a los workers de desarrollo de los espacios de trabajo de las cuentas de prueba y no dejes que nada más use las cuentas mientras corre una compuerta.
- **Una nueva precondición rompe los arneses que las verificaciones alojadas no ejecutan.** Cuando un cambio agrega algo que una persona debe hacer antes de que el producto arranque (consentimiento almacenado, una conexión), busca en cada arnés que lance una instancia real y haz que cada uno lo siembre (sembrar modela la acción de la persona; omitir la aserción oculta la siguiente regresión). Ejecuta esas suites antes del script de versión.
- **Prueba el inicio de sesión como lo encuentra un usuario nuevo: sin ninguna credencial en la máquina.** Una máquina que ya tiene sesión iniciada pasa un inicio de sesión roto.
- **Nunca pruebes contra datos de producción ni con credenciales de producción.** Solo el smoke test sin escrituras toca producción, y ningún smoke test autenticado usa jamás las credenciales de un usuario real.

## Archivos generados

- **Una prueba puede llegar rota desde la herramienta que la escribió.** Cada capa por la que pasa un archivo generado (heredoc de shell, cadena del intérprete, archivo) maneja escapes y codificación de forma distinta y puede reescribirlo en silencio (una barra invertida seguida de b en una expresión regular se convirtió en un byte de retroceso). Genera a través del menor número de capas, prefiere un pin cuya forma natural sea positiva (una igualdad que falla de forma ruidosa con vacío) y lee los bytes producidos, no la fuente pretendida.
- **Verifica por hash una copia generada o de terceros contra su fuente** en la compilación y en la suite; mantén una ficha generada igual a la salida de su generador y falla ante cualquier referencia de imagen colgante.
- **Pasa los mensajes de commit por entrada estándar o un archivo, nunca como un argumento entre comillas.** Un acento grave dentro de un argumento entre comillas es sustitución de comandos: la palabra se reemplaza en silencio por su salida, y el mensaje no se puede corregir tras la publicación sin una reescritura.

## Cómo saber que funcionó

- Un puerto ocupado hace fallar la corrida, y cada ajuste opcional está fijado o exento con una razón en una prueba unitaria.
- Las afirmaciones de diseño tienen una aserción de geometría y una imagen capturada que una persona abrió.
- Las suites de navegador se ejecutaron de una en una, sin ningún proceso sobrante de una corrida detenida anterior.
- Un archivo de prueba generado se leyó byte por byte, no se confió en su fuente.
