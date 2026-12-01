# Ejecutar agentes y scripts en una máquina Windows

Propósito: trampas de shell, de rutas y de entrecomillado que hacen que un comando signifique una cosa en una máquina y otra en la siguiente. La raíz común es el entorno que nadie midió. La codificación, los analizadores de comandos y el paso de texto continúan en `references/windows-shell-text-and-analysers.md`; los procesos, las rutas largas y las versiones de herramientas, en `references/windows-shell-processes-and-versions.md`.

Úsalo cuando una ruta se reescriba, una opción se divida en dos, un script funcione en una máquina y se rompa en otra, o un agente delegado reporte una falla que no puedes reproducir.

## La regla detrás de todo

Cuando algo funciona aquí y se rompe allá, sospecha del entorno que no mediste. Un agente en Windows corre a través de Git Bash, PowerShell o el símbolo del sistema clásico. Cada uno divide los argumentos, expande los caracteres, convierte las rutas y decodifica el texto de manera distinta, así que un comando que es correcto en uno puede llegar con otro significado en otro. Mantén constante la invocación (shell, versión de la herramienta, escritura de la ruta, finales de línea) antes de culpar a la configuración. Fecha cada dato que dependa de una versión y vuelve a probarlo antes de confiar en él.

## Primero, sabe qué shell ejecuta el comando

- Muchas herramientas de agentes usan Git Bash (un shell de MSYS2) cuando está instalado y recurren a PowerShell cuando no, y algunas permiten que PowerShell sea el principal. Confirma cuál usa realmente tu herramienta.
- Los hooks en forma de shell y los comandos con script pueden correr a través de un shell distinto al interactivo (PowerShell en algunas herramientas, un campo de comando específico de Windows en otras). Revisa la documentación de cada herramienta para el lado de los hooks (`references/guardrails.md`).
- Windows PowerShell 5.1 (`powershell.exe`) viene con Windows. PowerShell 7 (`pwsh`) es una instalación aparte y a menudo no está. Una instrucción que dice `pwsh` falla donde no existe.
- Mide en lugar de razonar: ejecuta `python -I scripts/probe_argv.py <the same arguments>` en el mismo shell. Imprime exactamente lo que recibió el programa, su directorio de trabajo y las codificaciones de sus tuberías (`references/scripts.md`).

## Rutas

1. Usa barras diagonales en todo lo que lea un shell bash. La barra invertida es ahí un carácter de escape. `C:/tools/python.exe` funciona en Windows. Las barras invertidas también confunden a algunos analizadores de comandos y causan solicitudes de permiso innecesarias.
2. Escribe en mayúscula la letra de la unidad para cualquier herramienta que tome su raíz del directorio de trabajo. Una unidad en minúscula puede hacer que un ejecutor de pruebas no encuentre pruebas, reporte cero y termine con 1. Mantén constante la forma del comando al comparar ejecuciones; las formas cambiadas pueden hacerse pasar por un precipicio en el número de procesos de trabajo o por un conjunto de pruebas roto.
3. Evita que Git Bash reescriba los argumentos con barra inicial que se pasan a programas nativos. Reescribe cualquier argumento que empiece con `/` como una ruta de Windows primero, así que una llamada a la API de un alojador de código para `/repos/owner/name` llega como una ruta bajo el directorio de instalación de Git, y `--flag=/etc/x` llega con el mismo prefijo. Quita la barra inicial, o define `MSYS_NO_PATHCONV=1` para ese único comando.
4. Convierte la escritura `/c/x` de Git Bash antes de que la abran los programas de Windows: para Windows es `C:/x`. Las rutas de archivo de entrada de los hooks pueden llegar con barras invertidas incluso bajo Git Bash; normaliza antes de comparar.
5. Un archivo generado y escrito con los separadores del host no debe tener seguimiento. Quítale el seguimiento en lugar de hacer commit de la copia de un solo sistema operativo; un manifiesto generado con separadores nativos puede contener escapes que el compilador de la otra plataforma rechaza. El error es darle seguimiento al archivo generado.
6. Una unión (junction) hace que un borrado llegue a otro lugar. Instalar dependencias con una opción de prefijo desde una copia de trabajo distinta puede crear una unión de la carpeta de paquetes hacia esa copia, y entonces un borrado recursivo de la carpeta, o la eliminación forzada de un worktree, pasa a través de ella y borra el original. Ejecuta las instalaciones con el destino como directorio de trabajo del proceso. Antes de borrar, lista la carpeta de dependencias en busca de uniones y elimina primero la unión misma (quitar el vínculo no lo sigue). Luego elimina el worktree sin la opción de fuerza.

## Argumentos y entrecomillado

1. Los acentos graves dentro de un mensaje de commit entre comillas dobles son sustitución de comandos. La palabra entre acentos graves se ejecuta y se reemplaza por su salida, normalmente nada, sin ninguna advertencia. Pasa el texto por archivo (ver la sección sobre texto pasado a un comando).
2. PowerShell divide un token sin comillas como `-c.section.key=value` en dos argumentos (reproducido en 5.1). Ponlo entre comillas y fija la escritura entrecomillada con una prueba. Una matriz de ejecuciones puede romperse a medias y parecer terminada; revisa los activos, no la ejecución. Una opción que nunca se ha pasado nunca se ha probado.
3. Juzga las llamadas nativas de PowerShell por la variable del código de salida, con stderr no fatal a su alrededor. Bajo la preferencia stop-on-error, 5.1 convierte el stderr nativo redirigido en un error terminante: un programa con código de salida 0 que escribió una advertencia, llamado con stderr redirigido al flujo de salida, terminó el script.
4. En PowerShell una variable de entorno asignada a una cadena vacía se elimina, así que un cargador que completa las variables faltantes desde un archivo la vuelve a llenar, y una ejecución supuestamente sin base de datos llega a la base de datos configurada. Bash pasa un valor vacío en su lugar. Asigna un solo espacio cuando el código recorta los valores a ausentes, o pasa una opción explícita. Cuando un intento pudo haber tocado un sistema real, dilo en el traspaso.
5. Lanza scripts largos de PowerShell desde la herramienta bash con un tiempo límite largo, usando la forma no interactiva (`powershell.exe -NoProfile -ExecutionPolicy Bypass -File <script>`). Una herramienta de PowerShell puede limitar una llamada a diez minutos, lo cual puede matar un lanzamiento entre una etiqueta y sus instaladores; la forma lanzada desde bash sostuvo ejecuciones de dieciséis minutos.

## Cómo saber que funcionó

- `probe_argv.py` ejecutado en el shell que realmente ejecuta el comando muestra que el programa recibió los argumentos y las rutas que pretendías (`references/scripts.md`).
- Las rutas de los comandos leídos por bash usan barras diagonales y los argumentos con barra inicial sobreviven intactos.
- Ninguna carpeta de dependencias se borra a través de una unión.
