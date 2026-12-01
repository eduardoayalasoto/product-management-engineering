# Handover

Propósito: escribir la nota que la siguiente sesión, turno o persona lee primero, para que el trabajo continúe desde lo que es verdad y no desde lo que la sesión anterior recuerda.

Úsalo cuando: una sesión o turno está por terminar, su contexto está por perderse, el trabajo pasa a otra persona o asistente, o te ausentas varios días.

## Paso 1: Concilia con la realidad antes de escribir

Un reporte heredado es una afirmación, incluida tu propia memoria. Contrástalo con el estado real.

- **Archivos y versiones:** qué cambió en disco, qué está guardado, qué está solo en un borrador, qué aún no se comparte. Nombra como tal el trabajo sin guardar o sin enviar.
- **Cosas en ejecución:** cada trabajo, importación, build, tarea programada o solicitud pendiente iniciada en esta sesión sigue corriendo, terminó (lee su resultado real en el log, no en la notificación) o desapareció.
- **Estado del proyecto:** el plan, el tablero de estado, el backlog y el handover anterior. Donde la realidad los contradiga, corrige esas líneas en lugar de copiarlas.
- **Elementos en espera:** respuestas que esperabas, aprobaciones pendientes, tickets abiertos. Di cuáles llegaron.

## Paso 2: Escribe lo que necesita la siguiente sesión

| Sección | Contiene |
|---|---|
| Objetivo | Para qué es el trabajo, en una línea, y quién lo pidió |
| Dónde está | Lo que es verdad ahora: redactado, guardado, compartido, aprobado, entregado, cada uno dicho con claridad |
| Evidencia | Lo que realmente se ejecutó u observó: la verificación, su resultado, el número, el veredicto. Lo que no se verificó lo dice |
| Por hacer | En orden, cada elemento lo bastante pequeño para empezar |
| Decisiones abiertas | Cada una con opciones, una recomendación y quién decide |
| Dónde están las cosas | Carpetas, archivos, ligas, tickets, procesos que siguen corriendo y cómo detenerlos |
| Siguiente acción | Un primer paso concreto: un archivo que abrir, un comando que ejecutar, una persona a quien escribir. Nunca "continuar" |

Mantenla lo bastante corta para que siga siendo verdad, pero nunca omitas la evidencia: la evidencia es lo más caro de perder. Repetir una medición cuesta tiempo o dinero, y un número repetido de memoria es como llega uno equivocado a quien decide.

## Paso 3: Ponla donde el proyecto guarda estas cosas

Usa primero la convención del propio proyecto: su tablero de estado, las líneas de estado de su plan o un archivo de traspaso existente. Si no hay ninguna, mantén un archivo de handover en la raíz de la carpeta de trabajo o en la sección de bitácora de trabajo de la fuente única de verdad, reescrito en su lugar cada vez. Dice lo que es verdad ahora, no la historia.

Para trabajo que corre por horas a lo largo de varias sesiones, usa un tablero de estado en lugar de una sola nota (`references/status-board.md`).

Nombra dónde se guardan los secretos y las credenciales sin escribirlos en el handover: sin llaves, contraseñas ni tokens.

## Paso 4: Dile al dueño cómo arrancar la siguiente sesión

Termina con la línea de arranque y lo que haya quedado corriendo. Ejemplo: "Lee el archivo de handover y arranca desde su siguiente acción. La importación nocturna sigue corriendo; termina más o menos a la hora de siempre y su log está en la carpeta de trabajo."

## Plantilla

```
# Handover - [fecha]

Objetivo:
Dónde está:
- ...
Evidencia:
- [verificación] -> [resultado] (verificado / no verificado)
Por hacer:
1. ...
Decisiones abiertas:
- [Decisión] - opciones A, B - se recomienda A - decide [rol]
Dónde están las cosas:
- ...
Siguiente acción:
- ...
```

## Cómo saber que funcionó

- Un lector nuevo, con solo la nota, puede decir para qué es el trabajo, qué está verificado y qué no.
- El lector puede ejecutar la siguiente acción sin preguntar qué pasó.
- Cada afirmación de "hecho" en la nota se contrastó con el estado real, y el trabajo sin guardar o sin enviar está etiquetado como tal.
- Ningún secreto aparece en la nota.
