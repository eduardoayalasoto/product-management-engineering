# Liberar el paquete complementario

Propósito: el procedimiento de release, el CI y la salud del repositorio, y lo que un release del producto le debe al paquete.

Úsalo cuando: liberas el paquete local, configuras su CI, o un release del producto cambia la superficie de herramientas. Qué es el paquete y sus reglas están en `references/companion-package.md`.

## El procedimiento de release

1. **Fija la versión nueva** en cada archivo de arriba.
2. **Revisión independiente de todo lo ocurrido desde el último release del paquete** (el tag de su release más reciente, nunca uno que vino con un historial iniciado en otra parte; todo el historial antes del primero), más el árbol de trabajo, desde una sesión nueva sin lista de verificación, repetida hasta que no quede ningún hallazgo introducido por encima de Low y ningún High o Critical de cualquier antigüedad abierto (`/pm:quality-launch`). **Antes del tag, no después:** un release es público, y un defecto de redacción encontrado minutos después de un release obligó a una segunda versión.
3. **Ejecuta el script de bundle,** luego registra y haz push: la entrada del registro ahora lleva el hash nuevo.
4. **Publica el paquete.** Con autenticación de dos factores el dueño confirma en un navegador con una llave de seguridad, así que este paso es del dueño. Precede al registro, que verifica el manifiesto publicado.
5. **Etiqueta la versión revisada, haz push del tag y luego libera desde él** con el bundle adjunto. Usa el identificador completo, no uno corto, para el destino. Un release es público, así que ejecútalo una vez que el dueño haya aprobado explícitamente los releases en ese repositorio; sin esa aprobación una verificación de permisos lo rechaza. Con el release automático a directorios activado, el release también inicia una compilación del directorio.
6. **Ejecuta verify-release,** luego **inicia la versión publicada como lo hace un usuario, en un sistema operativo distinto del tuyo:** envía por pipe el handshake, la notificación initialized y la solicitud de listado de herramientas al comando instalado en un contenedor limpio y cuenta las herramientas de la respuesta. Una corrida en tu propio sistema no demuestra nada sobre el punto de entrada.
7. **Inicia sesión en el registro y publica;** el dueño ingresa el código de inicio de sesión, así que este paso también es del dueño.
8. **Luego los directorios** (`references/directories-and-registries.md`).

## CI y salud del repositorio

- **CI en las versiones de runtime compatibles:** instalación limpia, pruebas y un paso de humo que envía por pipe el handshake y el listado de herramientas al servidor con un token vacío, verificando que la salida tenga el nombre del servidor y una herramienta, **y verificando el estado de salida** (un `|| true` dejó una vez pasar una caída siempre que se hubieran impreso las cadenas esperadas).
- **Los finales de línea se fuerzan a una sola forma** en cada checkout: una versión empaquetada con conversión automática envió finales equivocados tanto en el paquete como en el bundle. Un pack no debe depender de la máquina.
- Actualizaciones de dependencias, escaneo de código y alertas de vulnerabilidades activados; el archivo de ignorados del bundle deja fuera pruebas, scripts, la entrada del registro, instrucciones y el archivo del mantenedor; la lista de archivos del manifiesto limita el paquete al código fuente, el README y la licencia.

## Después de un release del producto

**El paquete sigue la interfaz de producción, nunca al revés,** así que se actualiza después de una promoción. Un release que toque la superficie de herramientas debe, en orden: las mismas herramientas en el código fuente del paquete, la tabla y los ejemplos de su README y la lista de herramientas del manifiesto de escritorio; una versión nueva mediante el procedimiento; luego los directorios.

**Un cambio en las descripciones o los esquemas de salida de las herramientas alojadas es un cambio de superficie.** Una lista de disparadores que nombraba solo herramientas agregadas, eliminadas o que devolvían algo distinto dejó pasar sin release del paquete un release que dio un esquema de salida a cada herramienta; el paquete siguió declarando ninguno, y la superficie que puntuó un directorio ya no era la que ofrecía el paquete.

**Lo que el paquete no puede seguir es el inicio de sesión.** La interfaz sigue siendo solo con token, así que el paquete sigue necesitando un token. Cuando el servidor alojado gane inicio de sesión, cambia el README y la entrada del registro (el header remoto pasa a ser opcional).

## Cómo saber que funcionó

- El paquete publicado, instalado en un contenedor limpio en otro sistema, lista las herramientas esperadas con un token vacío.
- Ningún release se etiquetó antes de que su ronda de revisión independiente quedara limpia.
- Un cambio en la superficie de herramientas llegó al paquete, luego a la entrada del registro, luego a los directorios, en ese orden.
