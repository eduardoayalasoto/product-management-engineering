# Shell de Windows: codificación, finales de línea, paso de texto y analizadores de comandos

Propósito: cómo las herramientas de Windows dañan el texto en silencio, y cómo pasar texto y evitar las solicitudes de permiso de los analizadores de comandos.

Úsalo cuando la salida llegue ilegible, un diff esté limpio pero las pruebas fallen, o comandos ordinarios se detengan pidiendo aprobación. Las trampas de shell y de rutas están en `references/windows-shell.md`.

## Codificación y finales de línea

1. Nunca edites un archivo UTF-8 con el cmdlet de lectura de archivos de Windows PowerShell 5.1. Decodifica con la página de códigos ANSI, así que una tubería de leer, reemplazar y escribir le da a cada signo de sección un carácter extraño y convierte cada raya en tres caracteres basura; la opción de codificación en la escritura solo hace que parezca seguro, porque el daño ocurre en la lectura. La escritura además agrega una marca de orden de bytes y un CRLF final.
   - Edita con la herramienta de edición propia del agente y pasa el texto de la línea de comandos como archivo (una opción de archivo de cuerpo, o una forma de referencia a archivo que lee bytes).
   - Detecta el daño con `python -I scripts/check_text.py <files>`, que marca mojibake, BOM, CRLF y UTF-8 inválido.
   - Restaura la última versión buena desde el control de versiones y rehaz la edición. No intentes revertir la doble codificación: el rango 0x80 a 0x9F de la página de códigos no hace el viaje de ida y vuelta, así que la reversión pierde caracteres.
2. Configura explícitamente el texto canalizado de Python como UTF-8. De lo contrario las tuberías usan una página de códigos de la configuración regional (una de Europa central u occidental). Define `PYTHONUTF8=1`, o reconfigura stdout y stderr y decodifica stdin como bytes UTF-8 en los scripts canalizados.
3. Una herramienta o un delegado puede reescribir los finales de línea detrás de un diff limpio. Una opción de conversión automática puede normalizar al hacer commit y dejar mal el árbol de trabajo aunque el archivo de atributos especifique LF, así que las pruebas ancladas al código fuente fallan en un archivo que el lote nunca tocó y llevan a un delegado a culpar a la copia de trabajo. Revisa las copias de trabajo con seguimiento con el listado del control de versiones que muestra la información de fin de línea y busca CRLF en el árbol de trabajo; usa `check_text.py` para los archivos sin seguimiento (una búsqueda simple de retornos de carro no es confiable bajo Git Bash); corrige con `check_text.py --fix-crlf <files>`, que no cambia nada más.

## Texto y mensajes de commit pasados a un comando

- Escribe el texto del comando en un archivo y pásalo por ruta: una opción de archivo para el commit, una opción de archivo de cuerpo para los comandos del alojador de código, o una referencia de campo a un archivo. El shell no expande nada en el archivo y un analizador no tiene nada que inferir.
- Escribe con la herramienta de archivos el texto que contenga barras invertidas. Ejecuta los scripts por ruta y pasa otro texto por ruta. Evita los heredocs aun con un delimitador entre comillas, porque una herramienta bash de Windows puede quitar un carácter de escape. Un heredoc con delimitador entre comillas es aceptable donde tu versión lo acepte, pero los analizadores más viejos leían los heredocs como ofuscación y pedían confirmación; reprueba en tu versión.
- Nunca uses `-m` con acentos graves, y nunca uses texto que haya pasado por el cmdlet de lectura de archivos de PowerShell 5.1.

## Analizadores de comandos y solicitudes de permiso

Haz literal en el comando cada ruta, directorio y destino de escritura para que el analizador nunca tenga que inferir nada. Si un comando ordinario se detiene pidiendo aprobación manual, prueba la sonda inofensiva `cd <dir> && sed -n '1,5p' <file>`; si aún se reproduce, aplica las soluciones alternas de abajo y reprueba en cada actualización de la herramienta, descartando aquellas cuya causa ya no existe.

| Evita | Prefiere |
|---|---|
| `cd <dir> && <cmd>` | rutas absolutas, o la opción de directorio de la herramienta |
| variables que guardan una ruta y se usan en una redirección | la ruta literal en línea |
| un ciclo que escribe archivos de bitácora numerados | el ciclo dentro de un script invocado por su ruta literal |
| paréntesis o signos de igual dentro de prosa entre comillas | palabras simples |
| un heredoc alimentado a un comando | el texto en un archivo pasado por ruta |
| rutas con barras invertidas | barras diagonales |
| un comando que nombra muchas rutas o excede unos diez mil caracteres | varias llamadas; briefs largos en un archivo |
| `grep`, `cat`, `ls` a través del shell | las herramientas propias del agente para buscar y leer |

Mantén los pasos independientes en llamadas separadas; usa punto y coma en lugar de `&&` cuando los pasos sean independientes, ya que cada `&&`, tubería, glob y expresión regular entre comillas adicional aumentó la probabilidad de una solicitud. Usa opciones de directorio para los comandos que resuelven la configuración desde el directorio de trabajo (la opción de prefijo de un gestor de paquetes, el `-C` del control de versiones, un node ejecutado por ruta absoluta del script, una opción de directorio de trabajo en las CLI de delegados): un `cd` independiente fuera de la raíz del proyecto de la sesión se revierte en la siguiente llamada. Un script sirve para sacar un ciclo del comando, pero nunca uses uno para ocultar una opción relevante para la seguridad; se queda en disco y se lee.

Reglas del modo automático, que no son específicas de Windows: una configuración de modo automático solo puede leerse de la configuración a nivel de usuario, nunca de la configuración versionada de un proyecto, para que un repositorio no pueda otorgarse reglas a sí mismo. Al extender un arreglo de modo automático incluye el marcador de valores predeterminados integrados; de lo contrario el arreglo reemplaza la lista integrada y elimina en silencio protecciones como los bloqueos de force-push y de despliegue a producción. Lee la razón efectiva del rechazo en la vista de rechazos recientes de la herramienta, ya que el agente puede ver solo "bloqueado por el clasificador".

## Cómo saber que funcionó

- `check_text.py` sobre los archivos modificados no reporta mojibake, ni marca de orden de bytes, ni CRLF no intencionado.
- El texto del commit y del cuerpo se pasa por archivo, no con acentos graves ni un heredoc.
- Los comandos nombran cada ruta de forma literal y usan opciones de directorio en lugar de un cd independiente.
