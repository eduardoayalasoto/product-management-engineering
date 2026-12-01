# Revisión independiente

Propósito: un revisor que nunca vio el trabajo lo lee buscando lo que lo bloquearía o rompería, y se repite tras cada corrección hasta que una ronda sale limpia. Aplica a todo lo que se entrega: código, un modelo de datos, un conjunto de documentos, una configuración.

Úsalo cuando: antes de cualquier versión o paso similar a un deploy, después de cada corrección de algo que una ronda encontró, y siempre que un entregable esté por salir del equipo.

## Quién revisa

El autor nunca da el visto bueno a su propio trabajo. El revisor es una persona nueva o una sesión nueva de un asistente que no formó parte de la construcción: no es una continuación, copia ni ayudante de ella, y no recibe las creencias del autor. Donde las herramientas lo permitan, dale al revisor acceso de solo lectura, sin integraciones con efectos secundarios, sin memoria de sesiones anteriores y con esfuerzo alto. Nombra todo lo que no pudiste desactivar. Un revisor con otra formación encuentra cosas distintas; si solo hay disponible alguien del mismo tipo que el autor, uno nuevo sigue siendo mejor que ninguna revisión. Un repositorio o proyecto puede ordenar a sus revisores preferidos, pero no puede descartar la revisión misma.

## Cuándo

- Antes de cada versión, por pequeño que sea el cambio y por verdes que estén las verificaciones.
- Antes de cada push o publicación que llegue a los usuarios.
- Después de corregir cualquier cosa que una ronda encontró: una corrección es trabajo sin revisar, y las correcciones producen los peores defectos. Nunca reportes que está listo a partir de una ronda tras la cual corregiste algo.
- Por cada fase completada (un conjunto de etapas relacionadas que terminan en algo que el dueño puede probar), no por cada etapa diminuta; una ronda de etapa puede ser solo orientativa y no da el visto bueno a nada.
- Ejecuta todas las verificaciones aplicables antes de revisar un cambio terminado; vuelve a ejecutarlas si hubo una corrección después de la última corrida.

## El sujeto: calculado, no descrito

Calcula el sujeto de forma mecánica a partir del historial de versiones o de la lista de archivos, no de un resumen en prosa, que puede dejar sin revisar un archivo nuevo o un cambio sin aplicar.

- La ronda 1 de una versión cubre todo lo no liberado: de la última versión a hoy, más cualquier cosa sin confirmar o sin guardar.
- Antes de una primera versión cubre todo el historial, incluido el primer cambio.
- Las rondas posteriores cubren solo lo que cambió desde la ronda anterior; da el resto del rango como contexto para leer las interacciones.
- Nunca acotes un rango a mano para que quepa. Si es demasiado grande, divídelo: por etapas consecutivas o por superficie (pública, datos y permisos, pantallas de miembros), y que cada ronda lea su área completa.
- Excluye del sujeto la prosa generada y las notas de trabajo; entrégalas como contexto. Mantén fuera las sospechas y notas de triaje del coordinador hasta que la serie cierre, porque orientan a un revisor nuevo.
- Mantén quieto el sujeto durante toda la ronda. Para revisar mientras avanza la siguiente fase, revisa una instantánea congelada en una copia aparte. Guardar significa "revisado desde aquí"; publicar significa "esta ronda está cerrada".

## Ejecutar una ronda

Escribe un brief de exactamente cinco partes:

1. Qué es el producto en dos oraciones, qué especificaciones vinculantes existen y cómo encajan sus piezas (fronteras de confianza, propiedad, adónde van las escrituras).
2. El sujeto, con el rango anterior como contexto.
3. El modelo de uso: quién usa qué superficie, cuántos, en qué momento; qué sigue siendo grave por exótico que sea el disparador (datos de otro cliente, datos privados en una superficie pública, escrituras perdidas o duplicadas, acceso anónimo a una capacidad de miembro); qué no bloquea.
4. La pregunta: ¿qué bloquearía o rompería esta versión? Etiqueta cada hallazgo como INTRODUCED o PRE-EXISTING y exige la secuencia literal que lo dispara y quién la ejecuta.
5. Una salida numerada: afirmación, ubicación de la evidencia, qué cambiar; escueta, ordenada, sin elogios.

No incluyas hallazgos anteriores, áreas sospechosas, tu argumento a favor del diseño ni una petición de aprobación; un revisor al que se le pregunta si aprueba dirá que sí.

Revisa qué leyó el revisor antes de aceptar una ronda. Una ronda limpia y corta es una ronda fallida: una ronda genuinamente vacía llega ahí argumentando a lo largo de varios párrafos y dice qué leyó y por qué se sostiene. Un revisor que no pudo abrir el material no revisó nada, por larga que sea la respuesta. Una ronda que se quedó sin tiempo y no reportó nada falló. Si ningún revisor calificado puede ejecutarse, detén la versión.

## Triaje (la parte que sale mal)

Los hallazgos y sus etiquetas de severidad son afirmaciones, no resultados. Verifica cada uno contra el material real, incluida la etiqueta INTRODUCED y las ubicaciones citadas.

- **Pregunta cero:** di en una oración qué sale mal realmente para la persona. Si leído en voz alta no suena mal, no hay nada que arreglar.
- **Frecuencia:** pondera con qué frecuencia ocurre el disparador. Un disparador que requiere dos condiciones poco comunes a la vez es Bajo salvo que cruce una línea. Precondiciones raras: dos personas actuando sobre el mismo trabajo en el mismo instante; una falla del sistema en el momento de un acto; dos actos en el mismo segundo; alguien borrando de lo que depende un trabajo en curso; estado que solo una versión no liberada pudo escribir; un dispositivo no soportado.
- **Líneas que vuelven grave a un disparador raro:** datos de otro cliente, datos privados en una superficie pública, trabajo perdido, acción externa irreversible que no fue aprobada, acceso anónimo a una capacidad de miembro.
- **Tres preguntas para cada hallazgo:** ¿Qué secuencia exacta lo produce? ¿El sistema permite esa secuencia? ¿Quién la hace y por qué? Si requiere a alguien que ya tiene la sesión del dueño, esa persona ya tenía la pantalla.
- **Ordena por costo para este producto:** quién lo ve, cuántos, en qué momento.
- **Ponle precio al arreglo.** Un arreglo que no era necesario es en sí un defecto. Prefiere eliminar el caso raro (restringir la entrada, rechazar el estado, elegir un valor por defecto que no pueda producirlo) a darle soporte. Aceptar un hallazgo es un resultado legítimo si el límite está escrito donde el producto guarda sus supuestos y el caso se detiene de forma ruidosa en vez de dar en silencio un resultado erróneo.
- **Prueba el arreglo:** ejecuta su prueba de regresión antes del arreglo; si pasa, el hallazgo era falso, así que revierte el arreglo y conserva la aserción.
- **Hallazgos agrupados:** cuando un mismo mecanismo atrae hallazgos dos rondas seguidas, deja de parchar. Elige por escrito: eliminarlo, rediseñarlo una vez quitando maquinaria, o pausarlo detrás de un interruptor apagado. Si el rediseño agrega maquinaria, decide el dueño.
- Cuando una reparación cambia una oración visible para el usuario, lee las vecinas; cuando cambia un estado descrito en todas partes, busca en todos los documentos la redacción anterior.

Una ronda vacía después del triaje es un resultado ("tres hallazgos, ninguno sobrevive al modelo de uso").

## Regla de paro

Detente cuando la última ronda no tenga ningún hallazgo INTRODUCED por encima de Bajo tras el triaje, no quede abierto ningún Alto o Crítico de cualquier antigüedad y no se haya corregido nada después de ella. Los Bajos van a la lista del dueño y no abren una ronda. Los hallazgos preexistentes van al backlog con un motivo de aplazamiento y un disparador de revisión; los Altos y Críticos se corrigen ahora sin importar su antigüedad. Numera las rondas en una sola secuencia, cita el número dondequiera que aterrice el resultado y registra los hallazgos refutados como erróneos para que las tasas de acierto sigan siendo legibles.

## Cómo saber que funcionó

- La última ronda vino de un revisor nuevo al que solo se le dio el sujeto mecánico y no encontró ningún hallazgo introducido por encima de Bajo.
- No se corrigió nada después de esa ronda, y no hay ningún Alto o Crítico de cualquier antigüedad abierto.
- Cada hallazgo se contrastó con el material real antes de corregirlo o descartarlo; los Bajos aceptados y los puntos aplazados se registran con sus disparadores.
- Existe el reporte de lo que el revisor leyó y es más que un veredicto.
