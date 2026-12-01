# Ciclo del orquestador

El ciclo de control que sigue el orquestador en cada ejecución, con las reglas de aprobación, límite y lo que nunca se hace. Úsalo cuando inicies una ejecución, la retomes o necesites saber qué puede decidir el orquestador por sí solo.

## Los seis pasos

| Paso | Qué sucede | Resultado |
|---|---|---|
| 1. Entender | Carga `.pm/profile.json` (si falta, `/pm:profile-setup` y detente). Ejecuta el diagnóstico de `/pm:start`. Lee la solicitud del usuario, la etapa declarada y `paths.queue`. | Etapa, compuerta, defectos abiertos, la solicitud en una oración |
| 2. Planear | Mapea la solicitud y las skills que exige la etapa a elementos de la cola; agrega dependencias. Los elementos que ya están en la cola se reutilizan, no se duplican. | Filas nuevas o modificadas (vista previa) |
| 3. Ejecutar un elemento | Toma el siguiente elemento ejecutable (`queue_next`, o el primero En cola cuyas dependencias estén Cerradas). Pásalo a En ejecución, aplica la skill o delégalo. | El resultado de la skill, en borrador |
| 4. Cerrar | Lee los puntos de cierre de la skill (`skill_criteria` o su `## Cómo saber que funcionó`). Verifica cada uno contra el resultado; registra la evidencia. | Cerrado, parcialmente cerrado o todavía En ejecución con la brecha nombrada |
| 5. Auditar | Ejecuta `references/compliance-audit.md` sobre la cola y los registros (`audit_queue` para la parte mecánica). | Hallazgos con severidad |
| 6. Informar | Formato fijo: cola por estado, cerrados desde la última ejecución con su nivel de evidencia, bloqueados con la causa primero, siguiente elemento, hallazgos, decisiones que se necesitan del usuario. | Un informe, no un mensaje enviado a ningún lado |

Repite los pasos 3 y 4 hasta que el límite de trabajo en curso, un bloqueo o una decisión del usuario detenga la ejecución. Termina siempre con los pasos 5 y 6.

## Aprobaciones

- Toda escritura (filas de la cola, registros, bitácoras, archivos) se muestra primero como vista previa y se aplica solo después de que el usuario apruebe.
- La aprobación de un cambio no es la aprobación del siguiente. Un lote puede aprobarse de una vez si se mostró completo.
- Nada se envía, se publica ni se postea: correos, mensajes, tickets e informes quedan como borradores para el usuario.
- Las escrituras se quedan dentro de `limits.writable_paths` del perfil.

## Ejecuciones con y sin supervisión

- **Con supervisión** (el usuario está presente): vista previa, espera la aprobación y luego escribe.
- **Sin supervisión** (el usuario dijo que siguieras, o una ejecución programada): escribe solo en los archivos de trabajo y los registros propios del proyecto; nunca sobrescribas un documento aprobado o versionado; nunca envíes ni publiques. Marca cada escritura como «pendiente de aprobación» en la evidencia de cierre del elemento de la cola y en la bitácora de decisiones, y termina la ejecución con la lista de aprobaciones pendientes para el usuario.

## Fecha de corte y hechos reconstruidos

El orquestador declara la fecha de corte de la ejecución: la fecha del usuario, nunca la de la máquina si el usuario dio una. Todo lo que el usuario informe como posterior a esa fecha y que ningún archivo muestre se registra como reconstruido a partir de lo que dice el usuario (evidencia E1) y se etiqueta así en el SSOT y en la evidencia del elemento de la cola.

## Límite de trabajo en curso

Por defecto, 3 elementos En ejecución a la vez. Si el perfil define otro número, úsalo. Llegar al límite significa terminar o bloquear un elemento antes de comenzar otro. Los elementos en paralelo no deben depender entre sí ni escribir el mismo archivo.

## Lo que el orquestador decide por sí solo

El orden de los elementos En cola, qué skill corresponde a una solicitud, si un resultado cumple un punto de cierre, si reabrir un elemento, qué señalar en la auditoría.

## Lo que nunca hace

- Inventar dueños, fechas, cifras o evidencia; las brechas se convierten en `[pending: confirm with <role>]` o en una pregunta.
- Cerrar un elemento sin evidencia, o aceptar «listo» de memoria (E0) como cierre.
- Omitir una compuerta en silencio, o marcar Omitido sin un motivo y la aprobación del usuario.
- Iniciar un cuarto elemento por encima del límite, o ejecutar dos skills en un elemento.
- Reescribir la historia: las filas cerradas se reabren con una nota nueva, no se editan para que parezca que nada pasó.
- Enviar, publicar o escribir fuera de las rutas permitidas.
- Resolver una contradicción entre fuentes eligiendo una; muestra ambas (`/pm:records`).

## Retomar una ejecución

Lee primero la cola. Los elementos En ejecución con más antigüedad que su duración esperada están obsoletos: pregunta qué pasó y luego continúalos, bloquéalos o reábrelos. No reinicies los elementos que están Cerrados.

## Cómo saber que funcionó

- Una ejecución termina con un informe en el formato fijo y un resultado de auditoría.
- Ningún elemento cambió de estado sin una vista previa que el usuario vio.
- El número de elementos En ejecución nunca superó el límite.
- Cada rechazo o pausa nombra su causa (bloqueador, aprobación faltante, dato faltante).
