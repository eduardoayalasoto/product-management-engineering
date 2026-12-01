# Destinos de deploy, cambios de datos y demostrar qué se está sirviendo

Propósito: la mecánica detrás del paso de verificación de una versión: cómo demostrar que la nueva compilación es la que está sirviendo, que código y esquema coinciden, que todo runtime que el push no compila está al día, cómo llegan los cambios de datos a producción y cómo se revierte cada tipo de cambio.

Úsalo cuando: haces deploy por carga, ejecutas workers o trabajos programados junto al servicio principal, cambias un esquema de datos, muestras avances tempranos al dueño o planeas un rollback. La promoción ordenada está en `references/release-readiness.md`. Los cambios de datos, las vistas previas y el rollback están en `references/release-data-and-rollback.md`.

## Cargas y trabajos programados

- **Un host que hace deploy por carga despliega el árbol de trabajo, no una versión registrada.** Trata la carga como el push: cierra primero la ronda de revisión y carga una copia limpia de la versión revisada. Nombra el destino (proyecto, entorno, servicio) cada vez; una carga sin nombre desde una carpeta no vinculada puede ofrecer crear un proyecto nuevo.
- **Marca cada carga con su id de versión** en el campo de mensaje del deploy, para poder comparar los árboles web y de workers. Sin marca, el deploy solo guarda un id de instantánea.
- **Los scripts que leen estado tienen en cuenta las rarezas del host.** Excluye los deploys detenidos al verificar qué está corriendo (uno detenido aún puede aparecer listado como exitoso); ignora los parches vacíos al verificar cambios preparados (leer el área de preparación puede crear un registro vacío).
- **Los trabajos programados locales ejecutan una copia publicada que cambia solo al publicar la versión.** Un trabajo apuntado al árbol de trabajo ejecuta cada edición en su siguiente tick. La copia publicada incluye el código local que el trabajo importa. Lee el comando configurado del trabajo durante la promoción.

## Demostrar la identidad de la compilación

- **Elige sondeos a partir del cambio, no de la página de inicio.** Los recursos nombrados por hash de contenido se mantienen idénticos en una página sin cambios, así que nunca pueden mostrar el cambio. Lee de la respuesta de producción algo que la versión **agrega** y **elimina**; una adición por sí sola puede venir de una caché que guarda dos compilaciones, una eliminación no.
- **Cuenta las ocurrencias con un conteo de coincidencias, no un conteo de líneas**: un documento de producción suele ser una sola línea.
- **Una versión que no cambia ningún byte servido no se puede sondear por contenido.** Escríbelo en lugar de citar un código de éxito genérico, y lee el identificador de compilación que el framework incrusta (cambia en cada compilación, así que la salida del anterior es la eliminación).
- **Detrás de un CDN, sondea una ruta que nunca guarde en caché.** Al mover un origen, haz deploy del nuevo destino y léelo listo antes de reapuntar el nombre.
- **Una compilación fallida puede dejar sirviendo la versión anterior.** Por eso demostrar qué compilación sirve va primero.

## Código y esquema coinciden

- Un registro leído antes de la promoción no puede mostrar que el código desplegado encontró el esquema desplegado. Solicita un identificador imposible de adivinar que no puede existir, mediante una ruta pública que lee a través de la capa de datos: **un 404 con el propio "no encontrado" del producto** demuestra un viaje de ida y vuelta al almacén de datos. Cualquier otra respuesta es un sondeo fallido: registra el estado y el código de error en el cuerpo y encuentra la causa antes de cualquier escritura en producción.
- Una solicitud, sin cuenta, sin escritura; repítela para cada punto de entrada que lee a través de la misma función. Un cambio a la ruta o a la función que sigue pasa por el camino normal (un cambio revisado, una nueva migración, el adelante del dueño), nunca como parte de esta verificación.

## Runtimes que el push no compila

- Un push despliega un runtime; todos los demás conservan su último paquete (workers, hosts de borde, cajas de workers). Mantén una tabla en el documento de arquitectura: cada runtime, qué empaqueta del código compartido, cómo se despliega y cómo leer si está atrasado. Recórrela después de cada push y promoción.
- **Mueve primero el checkout del operador a la punta de la versión**; los comandos de deploy y de estado deben rechazar un árbol que no es la punta o que tiene cambios locales.
- **Lee la identidad de compilación de cada runtime** contra la compilación que genera este árbol. Donde no reporta ninguna, lista las entradas de su paquete que cambiaron desde la versión desde la que se desplegó por última vez (la lista de entradas del empaquetador contra la lista de cambios). Escribe la salida del empaquetador fuera del checkout, o el árbol queda sucio y el deploy lo rechaza. Compara rutas relativas a la raíz del repositorio, ya que los empaquetadores nombran las entradas relativas a donde se ejecutaron. Cuando nada coincide en absoluto, trata el runtime como atrasado. Una dependencia mueve el paquete sin cambiar una entrada rastreada, así que un archivo de bloqueo cambiado cuenta como atrasado. La verificación termina con código distinto de cero cuando está atrasado, así que su código de salida es la evidencia.
- **Despliega los que están atrasados, una flota un host a la vez**, cada uno leído listo (compilación actual, health check, pares) antes del siguiente, y luego lee de nuevo la identidad. Una corrida en seco es un comando aparte.
- **Registra cada deploy de este tipo, con la versión desde la que se compiló,** en el registro de entornos; nada más registra qué ejecuta un runtime.
- **Vuelve a verificar los controles de endurecimiento después de cada deploy.** Un deploy puede cambiar un comportamiento que nada en tu diff tocó (un adaptador sin fijar es una entrada de versión sin seguimiento). Un control transitorio es peor que uno ausente, porque la corrida que pasa es la que citas.

## Cómo saber que funcionó

- El mensaje de adelante muestra un sondeo de adición y un sondeo de eliminación leídos de producción, o declara "no se puede sondear por contenido" con el identificador de compilación leído.
- Una solicitud con un identificador inexistente devolvió el 404 propio del producto en cada punto de entrada que lee a través de la capa de datos.
- Cada runtime de la tabla se leyó actual o se desplegó, con su versión de origen registrada.
- El mensaje de adelante nombra cualquier rollback aún no ensayado.
