# Tablero de estado para trabajo largo o en paralelo

Propósito: mantener el estado escrito donde no se pueda resumir hasta desaparecer, para que el trabajo largo o en paralelo pueda retomarse y reportarse sin depender de la memoria.

Úsalo cuando: el trabajo va a sobrevivir a una sesión o a la memoria de una persona (horas de corridas, trabajos en segundo plano, varios frentes, espera de decisiones), o cuando alguien pregunta "¿dónde vamos?". Omítelo en tareas cortas de una sola sentada.

## Los dos archivos (un par por área de trabajo)

Un área es la unidad sobre la que alguien haría una pregunta de estatus; un repositorio o carpeta puede contener varias áreas.

**STATUS (se reescribe en su lugar; describe solo lo que es verdad ahora).** Nunca agregues al final. Usa las secciones que se ganen su lugar:

| Sección | Contiene |
|---|---|
| Retomar | Dónde vive el trabajo y cómo retomarlo: carpeta, las últimas sesiones con fecha y una línea cada una (descarta la más antigua), y la instrucción de leer este archivo primero |
| En ejecución | Cada trabajo o corrida con su identificador, ubicación del log y de qué depende |
| En cola | En orden, para que la siguiente tarea no requiera criterio |
| Bloqueado | Por qué está bloqueado cada elemento y qué lo desbloquea |
| Retenido | Trabajo terminado que deliberadamente no se entregó, y quién debe la decisión |
| Esperando a [persona o rol] | Preguntas que no puedes responder tú mismo |
| Hecho | Una línea cada uno, suficiente para evitar rehacerlo |
| Evidencia | Mediciones con números reales, fuente y fecha, incluidos los resultados que descartaron una opción |
| Reglas vigentes | Restricciones que un lector nuevo rompería de otro modo |

**LOG (solo se agrega al final).** Decisiones con razones, correcciones, callejones sin salida, cambios de enfoque. El estado responde "dónde vamos"; el log responde "cómo llegamos aquí y qué descartamos ya". Conserva ambos.

Para trabajo que no es código (un estudio de precios, una evaluación de proveedores, entrevistas), usa las mismas secciones: en ejecución lista borradores e investigación en curso; evidencia guarda resultados y su fuente; retenido es trabajo terminado en espera de una decisión para usarlo o compartirlo.

## Las reglas que lo hacen funcionar

- **Actualiza el estado en cada cambio de estado**: un trabajo inicia, termina o falla, llega una decisión, algo se bloquea. No "al final". Un estado que es 80 por ciento verdad es peor que ninguno porque la gente confía en él.
- **Lee cada marca de tiempo del reloj** al escribirla.
- **Lo bastante corto para seguir siendo verdad.** Si mantenerlo es una carga, está demasiado detallado.
- **Registra evidencia, no solo tareas.** Perder el estado de las tareas cuesta una relectura; perder una medición cuesta repetir un experimento o un número equivocado en un reporte. Conserva el esfuerzo de cada fase, las rondas de revisión y los hallazgos junto a su estimación para que el siguiente plan parta de datos reales.
- **Mantén los archivos que se necesitan después de un reinicio en lugares persistentes**, no en carpetas temporales. Mantén protegidos los archivos sensibles del operador y fuera de repositorios compartidos.
- **Después de un reinicio, concilia antes de confiar.** Lee primero el estado, luego las últimas decisiones del log, y verifica que lo que figura como en ejecución realmente esté corriendo. Corrige el archivo si la realidad difiere.
- **Inicia cada fase de un esfuerzo largo en una sesión nueva** y reescribe el estado cuando la fase cierre.

## La vista del dueño

El dueño no está viendo el trabajo. Dale una proyección breve del estado:

- Primero la fase y los hitos, marcando el actual ("3 de 5"). Luego, como máximo tres líneas cada uno: recién construido, en curso, siguiente. Di cuántos elementos esperan por él.
- Un tablero de 5 a 10 elementos de trabajo clave por área, separado de los pedidos.
- **Pedidos solo para lo que lo requiere**: una decisión, un visto bueno para un paso irreversible o una tarea que solo él puede hacer. Nunca pongas entre los pedidos estatus, trabajo terminado ni nada que puedas hacer tú mismo.
- **Cada pedido es autocontenido**: qué se necesita, dónde (liga, archivo o configuración), por qué solo él puede, tu recomendación preseleccionada y qué pasa después de que responda. No remitas a un chat que puede ya no existir.
- **Indica cómo se conoce cada dato detrás de una decisión**: observado, leído en una fuente nombrada o supuesto.
- **Nunca recojas un secreto**; nombra el archivo o la configuración donde va.
- Un reporte de avance es una proyección de este tablero, nunca un relato aparte del trabajo.

Cuando llegue una respuesta: registra la decisión en el registro de decisiones y en el log primero, pon en cola el trabajo que genere, quita el elemento respondido, confirma en una línea y luego actúa. La respuesta a un paso irreversible cuenta solo cuando se da en el canal donde se registra el visto bueno.

## Varias áreas en una sola página

Con varias áreas, mantén un documento de estado por área (con un id corto) más una vista general que liste, de cada área, el nombre, la ubicación, el tipo (código u otro), la fase, como máximo tres líneas de hecho, ahora y siguiente, el conteo de espera y el último toque.

| Campo | Contiene |
|---|---|
| Fase, porcentaje, hitos | Las fases propias del plan (no las tareas), con la actual marcada |
| Hecho, ahora, siguiente | Como máximo tres líneas cada uno; "hecho" es lo que llegó desde la última vez que el dueño miró, en sus términos, reemplazado cada vez, nunca agregado al final |
| Nombre, dónde, tipo, último toque | Etiqueta de la pestaña; carpeta y rama como las da el bloque Retomar; código u otro; fecha de la sesión más reciente |
| Tablero | 5 a 10 elementos de trabajo clave en cuatro columnas: siguiente, ahora, bloqueado, hecho; cada uno con una nota de una línea (por qué está bloqueado, qué terminó) |

Los pedidos van aparte del tablero. Cada pedido tiene: un tipo (decisión, tarea que solo él puede hacer, o compuerta para un paso irreversible), un grupo (ahora, decidir, compuerta, después), el título, qué se necesita en sus términos, los pasos exactos para una tarea, dónde, por qué solo él puede, tu recomendación, las opciones con la recomendada preseleccionada y qué haces después. El trabajo que llega al dueño pero todavía no necesita nada es una línea de "siguiente", no un pedido.

## Consumir las respuestas

- **Revisa en puntos fijos,** porque nada te avisa: cada límite de etapa, mientras corre un build o una revisión, antes de terminar un turno, después de una compactación y cada vez que el dueño diga que respondió. Una sesión inactiva con pedidos en espera programa su propia revisión; para horas sin sesión, puede revisar una pasada programada sin chat (abajo).
- **Para cada respuesta, en orden:** registra la decisión en el registro de decisiones y el razonamiento en el log (con el id y la hora de la respuesta; una respuesta ya registrada no se registra ni se pone en cola de nuevo); pon en cola el trabajo que genere; borra el pedido y su respuesta en una sola escritura (una respuesta sobrevive a su pedido a menos que ambos se borren, y las respuestas huérfanas se acumulan sin verse); actúa a partir de tus registros; confirma en una línea en la conversación. La página nunca lleva una respuesta.
- **Una nota en una compuerta no la cierra; solo la cierra el visto bueno escrito en la conversación.** Registra la nota, respóndela en la conversación, borra solo la respuesta y pon cualquier condición que haya fijado en el texto de la compuerta. Un visto bueno escrito en la página no libera la verificación de permisos de un paso irreversible.
- **Una respuesta dada en la conversación también cierra su pedido** (una compuerta solo cuando es el visto bueno). Un pedido que queda abierto después de que el dueño respondió en otro lado es la línea obsoleta más común. Un pedido que deja de necesitarlo se borra.
- **En una página con varias áreas, consume solo las respuestas de tu propia área;** las demás esperan a sus propias sesiones.
- **Una pasada programada sin chat** solo registra y borra: no hace nada del trabajo que genera una respuesta, nunca pasa una compuerta, nunca construye ni publica la página, y pone su confirmación en el estado para que la repita la siguiente sesión. Conserva en el estado la dirección de la página, el área, el calendario y el archivo de prompt de la pasada, para que una sesión nueva pueda detenerla o reemplazarla; una pasada a la vez, ninguna mientras una sesión trabaja la misma área. Corre las pasadas sin supervisión con las escrituras permitidas, o no consumen nada.
- **Haz confiable el botón Guardar:** di que nada te notifica; en el primer uso cita de vuelta una respuesta guardada.
- **Sin una herramienta de páginas,** mantén un archivo del dueño con la misma forma; aplica la misma regla de consumo.
- **Para trabajo que no es código,** omite los ids de proceso y los pasos de build; las tarjetas bloqueadas nombran qué falta y de quién.

## Cómo saber que funcionó

- Después de una pausa, una lectura del estado dice qué está corriendo, qué está bloqueado y por quién.
- Cada línea sigue coincidiendo con lo que hay en disco y con lo que realmente está corriendo.
- La vista del dueño contiene solo elementos que lo necesitan, cada uno respondible sin otro contexto.
- Las líneas de evidencia llevan números, fuente y fecha.
