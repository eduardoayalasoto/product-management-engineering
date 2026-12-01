# Elegir el sujeto de la revisión y ejecutar junto a la siguiente fase

Propósito: las reglas sobre qué lee una ronda de revisión cuando el rango es inusual (una primera versión, un sujeto demasiado grande, merges, código eliminado) y cómo revisar una instantánea congelada mientras la siguiente fase se construye.

Úsalo cuando: planeas la revisión de la primera versión, un rango es demasiado grande para una ronda, el historial empezó en otro lugar o quieres seguir construyendo durante una serie de revisión. El método central está en `references/independent-review.md`; `scripts/review_subject.py` calcula el sujeto (`references/scripts.md`).

## Primera versión o historial que empezó en otro lugar

**Antes de la primera versión, revisa todo el historial.** Las series de revisión de fases anteriores cubren sus fases; no reemplazan la revisión de todo el producto. El sujeto lista el autor y el mensaje de cada commit, cada archivo que contiene la cabeza y cada línea que su historial eliminó. Incluye el primer commit: un push envía todos los commits, y un rango que empieza en el primer commit lo omitiría. Una copia cuyo historial empezó en otro repositorio usa el mismo sujeto de historial completo; las etiquetas y ramas de la fuente no son versiones de este producto. Antes de cualquier versión nada está en vivo, así que el encargo marca todo hallazgo como introducido, incluido el código que vino con el historial.

## Dividir un sujeto demasiado grande

Divide, nunca acortes, de una de dos formas:

- **Por commits cuando el historial se divide en etapas.** Cada ronda recibe un segmento contiguo y el resto del rango como contexto, del más antiguo al más reciente; las rondas posteriores leen los segmentos anteriores en busca de interacciones.
- **Por superficie cuando el historial no se particiona** (una primera versión que cubre todo el producto, o commits que tocan todo cada uno). Cada ronda toma todo el rango y lee completa su área asignada, con las demás áreas nombradas como contexto: superficies públicas; datos, permisos y dinero; pantallas de miembros. En conjunto, las áreas cubren cada archivo modificado. Las rondas por área leen una sola instantánea quieta y se ejecutan en paralelo, cada una con su propio encargo y archivo de salida para que las rondas concurrentes no lean todas el último encargo escrito.

## Archivos sin seguimiento, documentos generados, notas del coordinador

- Todo archivo sin seguimiento por debajo de un tope de tamaño se incluye con su contenido, así que un directorio de archivos pequeños generados entra completo (datos copiados, fixtures, salida desechable, artefactos de compilación sin reglas de ignorado). Borra solo lo que esta sesión generó; de lo contrario ignóralo o pregunta al dueño antes de la ronda. Un sujeto mucho más largo de lo que sugiere el tamaño del cambio suele significar esto.
- Da los documentos generados como contexto para preguntas sobre el código, no como sujeto de revisión; la prosa puede agotar una ronda que cabe para el código y las pruebas.
- **Mantén las notas del coordinador fuera del sujeto hasta que la serie cierre.** Los defectos sospechados y el triaje en curso orientan a un revisor nuevo. Confírmalos solo después de la ronda final que libera el código, o mantenlos fuera del repositorio.

## Merges, código eliminado, rutas excluidas

- **Un rango que contiene un merge también lleva el diff acumulado del rango,** porque un registro con parches muestra un merge sin su diff y omite las resoluciones de conflicto o ediciones dentro de los merges. Una referencia de cabeza sola no necesita ninguno. El diff acumulado casi duplica el sujeto; dimensiona la ronda en consecuencia.
- **Envía el diff neto cuando un rango escribió código y luego lo eliminó,** reemplazando el parche de cada commit con el diff acumulado más cada línea que su historial eliminó, que un push aún envía. Excluye las rutas que no son el cambio (notas de trabajo de series anteriores).

## Tamaño y cadencia de las fases

Dimensiona las fases para agentes: unas pocas horas de turnos del constructor, que terminen en algo en lo que se pueda hacer clic y desplegable; una primera versión suele necesitar de dos a cuatro. Una etapa es una pieza consistente y probable dentro de una fase. Declara la división de fases, la cadencia de revisión y la estimación aproximada de horas del constructor en el plan antes de construir; las instrucciones del repositorio o el dueño pueden fijar otra cadencia, registrada en el plan.

## Antes del primer push o de un push con efectos secundarios

- **El primer push va solo adonde nombró el dueño.** Lista cada dirección de push del remoto con las credenciales eliminadas; cada una debe nombrar ese repositorio. Si alguna difiere, no hagas push de nada y pregunta.
- **Un push puede tener efectos secundarios más allá del deploy** (una integración aplica cambios de datos, un hook publica). Completa los prerrequisitos antes de hacer push para que no encuentre nada pendiente; un cambio de datos de producción espera el adelante del dueño. Mantén fuera de cualquier lugar de recolección los archivos que no pretendes ejecutar.

## Ejecutar una ronda junto a la siguiente fase

**Commit significa "revisado desde aquí". Push significa "esta ronda está cerrada".** El historial local es estado de trabajo; una línea que despliega recibe solo el estado que una serie de cierre liberó. Las rondas de etapa de carácter consultivo no liberan nada.

1. Pruebas en verde en tu propia corrida, luego congela el sujeto: haz commit y anota el id de la instantánea.
2. Dale al revisor su propio checkout de esa instantánea exacta, bajo un nombre que ninguna otra sesión de la máquina use.
3. Revisa allí mientras la siguiente fase se construye en el árbol principal. En ese checkout el rango termina en la instantánea, nunca en el nombre de una rama, que se mueve cuando la siguiente fase hace commits.
4. Cuando una ronda cierra sin ningún hallazgo introducido por encima de Bajo y sin ningún Alto o Crítico de cualquier antigüedad, haz push de la instantánea **que esa ronda revisó**, nunca de la punta de la rama. Si una corrección siguió a la última corrida completa de la compuerta, la compuerta completa pasa primero sobre esa instantánea. Lee el id de la instantánea desde el checkout de revisión (un shell nuevo lo perdió) y rechaza un valor vacío, que convertiría el push en un borrado. Una ronda que encontró algo que el umbral nombra se corrige, se vuelve a probar, se vuelve a tomar instantánea y se revisa de nuevo.
5. Elimina el checkout de revisión. **Si enlazaste una carpeta de dependencias en él, borra primero el enlace;** una eliminación forzada borra a través del enlace y vacía el checkout principal (`references/test-rules-environment.md`). El revisor solo lee, así que su checkout no necesita carpeta de dependencias.

**El checkout es la parte que soporta la carga.** Hacer commit por sí solo no aísla nada; el revisor lee deliberadamente el árbol de trabajo y el diff, y apuntarlo al árbol del constructor produce hallazgos sobre código a medio escribir que ya no existe.

**La ronda de versión de rango completo es distinta:** la revisión en paralelo encuentra problemas contra código que se ha movido, las correcciones aterrizan en un árbol cambiado y un hallazgo estructural puede costar el trabajo más reciente. Ese intercambio es justo en un límite de fase con una base asentada, nunca al final; la ronda de rango completo debe verlo todo junto.

## Cómo saber que funcionó

- El sujeto de cada ronda fue calculado por un script o un comando registrado, y una ronda de primera versión cubre todo el historial, incluido el primer commit.
- Un rango demasiado grande se dividió por commits o por superficie con cada archivo modificado en el área de alguna ronda.
- Lo que se envió con push es igual a la instantánea que revisó la última ronda limpia, y el checkout de revisión se eliminó sin vaciar otro árbol.
