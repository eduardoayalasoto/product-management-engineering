# La tabla de ruteo, las reglas de trabajo y cómo mantener sano el archivo

Propósito: cómo escribir y mantener la tabla de ruteo del archivo de entrada, las reglas de trabajo que lleva todo archivo de producto y las pasadas que evitan que el archivo se pudra.
Úsalo cuando: escribes o cambias filas de ruteo, una regla se pasó por alto en su momento, haces una pasada de release o de errores, o agregas un documento.

## Anatomía de una fila de ruteo

Una tabla de tres columnas: "Cuando estás…" · "La regla que aplica" · "Abre".

| Cuando estás… | La regla que aplica | Abre |
|---|---|---|
| **haciendo push de un cambio que se despliega** ("solo súbelo" es esta fila) | Una ronda de revisión limpia que cubra todo lo que agrega el push; el push la cierra. Nombra de vuelta cualquier precondición abierta en lugar de pasar por encima de ella | la skill de revisión, el procedimiento de release |

- **"Cuando estás…"** es un momento con las palabras que usaría un usuario, o la acción que el agente está por tomar. El inciso nombra la forma coloquial que de otro modo se escaparía.
- **"La regla que aplica"** es la parte fácil de pasar por alto, una o dos líneas: la oración que debe cumplirse ahora, no un resumen del archivo de la columna siguiente. Puede quedar vacía cuando el archivo es todo el punto.
- **"Abre"** nombra el archivo (y la sección) o la skill que se debe leer antes de actuar; varios está bien, y una condición está bien.

Presenta la tabla con dos oraciones: al inicio de cada tarea nueva, encuentra el momento en que estás (pueden aplicar varios) y abre lo que nombran sus filas antes de actuar, incluso un archivo leído antes en la sesión; la columna de la regla es la parte fácil de pasar por alto, el archivo guarda la profundidad.

## Cómo definir las filas

- **Una fila por momento, no por documento.** "Escribir una consulta o una migración" y "tocar ambientes o un incidente" pueden abrir el mismo documento; son momentos distintos con trampas distintas.
- **Usa las palabras del usuario y los verbos del agente** ("corregir un bug", "decir que una etapa está terminada", "agregar una variable", "leer un documento que no coincide con el código"), nunca una etiqueta de tema.
- **Nombra el momento, no el área, cuando la trampa está en el momento** (quitar un git worktree que enlaza a otro checkout merece su propia fila).
- **Nombra el momento de una fila de código como lo muestra un diff** ("tocar el inicio de sesión, los roles o un permiso" se puede leer de un diff; "tener cuidado con los datos" no).
- **Pon en negritas las filas donde un error es público o irreversible.**
- **Toda regla colocada en un documento recibe una fila,** a menos que viva en el archivo que el agente ya está editando cuando aplica.
- **Archiva una regla en el punto de disparo, no en el hogar de su tema.** Ponla en la cadena de la tarea donde debe cambiar una decisión; el archivo temático conserva el registro duradero y una referencia. Una regla alcanzable solo desde la tarea equivocada es inalcanzable (una regla que gobierna una decisión de redacción, archivada en un archivo de estrategia que solo cargan las sesiones de estrategia).
- **Un archivo nuevo rara vez necesita su propia fila;** necesita una referencia desde el archivo correcto de una cadena existente.
- **El material sin momento** (ejemplos resueltos, historial de releases) se indexa en el catálogo propio de los documentos, nunca en el router. El catálogo dice qué contiene cada archivo y cuál gana cuando dos no coinciden; no es un segundo router.
- **Dos formas de apuntar:** filas que nombran varios archivos operativos pequeños, o filas que nombran un archivo de entrada por clase de tarea que es dueño de su propia secuencia de carga. De cualquier forma, la raíz enruta y nunca resume.

## Leer la tabla

El archivo de entrada le dice al agente: clasifica la solicitud antes del trabajo sustantivo; lee los archivos de cada fila que coincida, de arriba abajo, como restricciones duras; si coinciden varias filas, lee todas; si ninguna coincide pero la tarea toca el conocimiento, empieza en el índice de documentos; recarga al inicio de cada tarea nueva, después de una compactación y al iniciar la sesión; autoprueba: ¿puedo citar la regla que aplica a lo que estoy por hacer?

## Cuando una fila falló

- **Ninguna fila coincidió con el momento:** agrega la fila con las palabras que habría usado el agente.
- **Una fila coincidió pero el agente actuó antes de abrir el archivo:** a la columna de la regla le faltó la oración fácil de pasar por alto; ponla ahí.
- **La fila se disparó, el archivo se leyó y la regla se pasó por alto de todos modos:** la prosa perdió; conviértela en una verificación (`references/guardrails.md`).

Escribe la corrección con su recibo.

## Las dos pasadas

**Administra el archivo sin preguntar, excepto para quitar el texto de una regla,** que se propone.

- **Pasada de release:** lee el archivo de arriba abajo en cada release. ¿Quedó obsoleto ahora que existe código (nombra la prueba o la línea del documento que lo sostiene, luego propón quitarlo)? ¿Pertenece a un documento con una referencia? ¿Se necesita en cada sesión o solo en un área? ¿Qué le enseñó esta fase a la siguiente sesión? Luego saca el estatus (quedan tres líneas como máximo), mueve la narrativa del release al historial, corre la revisión de huérfanos y la de presupuesto.
- **Pasada de errores:** cuando la causa de un error fue algo que el archivo debió decir, corrígelo en el momento con el recibo, y luego pregunta qué fila debió dispararse y si pudo ser código.

## Divulgación progresiva y archivado sin acumulación

1. Todo archivo de la capa de conocimiento es alcanzable mediante una cadena desde el router o el catálogo; toda herramienta se referencia desde un índice o desde el documento que la usa; los archivos nuevos se enrutan al crearse.
2. La memoria no es estructura: una ruta o decisión del dueño que vive solo en la memoria es invisible para otros constructores y máquinas.
3. **Separa la evidencia de las reglas.** Un archivo de más o menos 200 líneas que mezcla reglas y datos se divide: las reglas quedan donde apunta el router; las tablas y los postmortems pasan a un archivo de evidencia que se abre solo al revisar una regla.
4. **La acumulación, no el descuido, es el modo de falla.** El archivado por defecto es evidencia bajo una regla existente; una regla genuinamente nueva es rara y suele reemplazar o generalizar una. Mantén dos carriles: el criterio en principios que caben en la memoria de trabajo, y las verificaciones mecánicas como una pasada final corta que nunca hace crecer el criterio. Una regla que nunca ha atrapado nada es sedimento, a menos que proteja un paso irreversible o de cara al exterior; plantéasela al dueño. Cuando una sesión empiece a sentirse atada por reglas, dilo: eso señala una pasada de consolidación.

## Revisión de huérfanos

Un script (o un barrido a mano) parte de los archivos de entrada, sigue cada enlace, ruta entre acentos graves e importación, y lista los documentos que ninguna cadena alcanza. Córrelo tras agregar documentos, tras cualquier reestructura, cuando sospeches que un archivo no se descubre y en cada release. Enruta cada huérfano:

| Huérfano | Enrútalo desde |
|---|---|
| Un documento que contiene una regla | Una fila de ruteo definida por su momento, o un enlace desde el archivo que esa fila abre |
| Un archivo de evidencia | El archivo de reglas al que respalda |
| Un caso de estudio o ejemplo resuelto | El catálogo de los documentos |
| Una herramienta o script | El índice de herramientas, o el documento que le dice al agente que lo corra |
| Ninguno de estos | Propón retirarlo al dueño (borrado, o movido al historial) |

Un archivo que nada alcanza es una regla que nadie sigue; enrutarlo es la corrección, anotarlo no.

## Cómo saber que funcionó

- Después de un error, la corrección nombra la fila que debió dispararse, o la verificación que ahora sostiene la regla.
- La revisión de huérfanos no lista nada y la verificación de presupuesto pasa.
- Una sesión nueva puede citar, antes de actuar, la regla que aplica a lo que está por hacer.
