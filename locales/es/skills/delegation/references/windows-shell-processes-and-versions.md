# Shell de Windows: procesos, rutas largas, versiones de otras herramientas y reverificación

Propósito: detener procesos en segundo plano, rutas largas, permisos y bloqueos, el contrato de la herramienta de línea de comandos de alguien más y la tabla de repruebas para datos que dependen de la versión.

Úsalo cuando un servidor no se detenga, falle un borrado o un cambio de nombre, una ruta sea demasiado larga o una herramienta se comporte distinto en la máquina de destino.

## Servidores y procesos en segundo plano

Detén un servidor en segundo plano de Windows por su id de proceso o por el puerto en el que escucha. Detener la tarea puede terminar solo su envoltorio de shell y dejar el servidor corriendo. Encuentra el proceso del servidor, deténlo y confirma que el puerto esté libre antes de reportarlo detenido. Revisa si quedan procesos hijos y archivos bloqueados (un puerto retenido o una bitácora bloqueada) antes de volver a ejecutar o de limpiar; los errores de permisos al borrar o renombrar suelen significar que un proceso aún retiene el archivo.

## Rutas largas, permisos y bloqueos

El límite predeterminado de longitud de ruta de Windows (260 caracteres) rompe los árboles de dependencias muy anidados y las carpetas generadas; mantén la copia de trabajo cerca de la raíz de una unidad o habilita las rutas largas a nivel del sistema operativo y en la configuración de rutas largas del control de versiones, lo cual requiere derechos de administrador en la máquina. Las carpetas sincronizadas en la nube pueden reemplazar archivos internos del control de versiones con copias más viejas, dejando el repositorio irreconocible; mantén los repositorios fuera de las carpetas sincronizadas. Las herramientas que requieren derechos de administrador (entornos de ejecución de contenedores, configuración del sistema) suelen no estar disponibles en máquinas administradas; verifica antes de que un plan dependa de una y prefiere una alternativa a nivel de usuario. Un archivo abierto por otro programa (una hoja de cálculo, un visor de PDF) no se puede sobrescribir; ciérralo o escribe un archivo nuevo y dilo.

## Aquí funciona, allá se rompe: la CLI de alguien más

Cuando llamas a otro programa desde un shell, su versión en la máquina de destino es el contrato. Las pruebas locales y la revisión pueden pasar contra herramientas distintas a las del destino.

1. Sondea el destino antes de construir sobre un binario de terceros, en la máquina real, no en la de desarrollo (un comando cuesta un minuto). Prefiere la superficie más antigua que responda la pregunta, una que toda versión plausible tenga. Bifurca según el código de salida, nunca según stdout: un error puede ser JSON él mismo, y tratarlo como éxito puede reportar un usuario llamado `{`. Codifica el contrato más antiguo en el doble de prueba (rechaza una opción como lo hace la versión vieja).
2. Un valor nuevo en un mensaje existente no es aditivo. Un tipo de mensaje nuevo sí es aditivo, porque un receptor viejo no lo reconoce y lo descarta; un valor nuevo en un campo existente llega a la rama por defecto del manejador viejo. Lee qué hace con un valor no reconocido (lo rechaza, es seguro; lo mapea a un valor por defecto; o lo maneja a medias), y pon los dos últimos casos detrás de una bandera de capacidad como se haría con un tipo nuevo.
3. Las herramientas de la máquina de desarrollo forman parte de lo que una revisión puede ver. Avisa al revisor cuando el destino difiere y reproduce el comportamiento del destino en la prueba (por ejemplo, un `mv -n` de GNU más reciente termina con 1 cuando se niega a sobrescribir, mientras que el de Git Bash termina con 0).

## Reverificar

Vuelve a probar cada dato que depende de una versión antes de arrastrarlo y reemplaza cualquier línea cuyo comportamiento cambió, con su fecha. Borra una solución alterna cuya causa ya no existe en lugar de conservarla junto al dato nuevo.

| Dato | Reprueba |
|---|---|
| El analizador detiene `cd && cmd`, heredocs o variables | en modo automático en tu versión, ejecuta `cd <dir> && sed -n '1,5p' <file>` y luego un heredoc |
| Git Bash convierte los argumentos `/path` | `python -I scripts/probe_argv.py /x` |
| PowerShell divide `-c.a.b=c` sin comillas | `probe_argv.py -c.a.b=c` desde cada PowerShell |
| El cmdlet de lectura de archivos de 5.1 lee ANSI, la escritura agrega un BOM | haz un viaje de ida y vuelta con un archivo UTF-8 y luego ejecuta `check_text.py` sobre él |
| El stderr nativo redirigido es terminante bajo stop-on-error | una llamada nativa que advierte por stderr, con stderr redirigido |
| Una variable de entorno vacía se elimina | asígnale `x`, luego vacío, y prueba si existe |
| Las tuberías de Python usan la página de códigos ANSI | imprime `sys.stdout.encoding` a través de una tubería |
| Una herramienta de shell limita una llamada a diez minutos | lee la documentación de la herramienta o ejecuta una espera larga |
| El código de salida de `mv -n` difiere entre GNU y Git Bash | ejecútalo donde el destino exista en cada máquina y lee el código de salida |

## Cómo saber que funcionó

- Un servidor detenido deja su puerto libre y sin procesos hijos sueltos ni archivos bloqueados.
- Cada dato que depende de una versión tiene una fecha y un comando de reprueba.
- Una herramienta de terceros se sondeó en la máquina de destino antes de construir algo sobre ella.
