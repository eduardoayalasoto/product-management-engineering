---
name: delegation
description: "Úsala cuando un product manager entrega trabajo a otra persona, equipo o agente de IA, o debe revisar lo que regresa: decidir qué delegar y qué nunca delegar, escribir un brief con el objetivo, las restricciones, las trampas y la prueba de terminado, fijar límites para acciones riesgosas (enviar, publicar, borrar, gastar), conducir varios delegados a la vez y revisar un resultado delegado por su evidencia en lugar de su reporte. Provee una plantilla de brief, una lista de revisión, reglas de operación para agentes de IA, un patrón de archivo de instrucciones del proyecto y un patrón de barandales. El criterio se queda con el dueño."
---

# Delegation: un delegado es un socio

Un delegado solo sabe lo que le entregas. **Hazle el brief del objetivo**, no solo de la tarea. Un brief con el objetivo adentro regresa con criterio ("este paso es redundante, y por qué"); un brief con solo una instrucción regresa con cumplimiento, aun cuando la instrucción esté equivocada. Funciona igual con un colega, un equipo proveedor o un agente de IA.

## Lo que nunca se delega

| Se queda con el dueño | Por qué |
|---|---|
| Lo que el producto debe hacer: tesis, alcance, prioridades, criterio de gusto, lectura de lo que quiere el patrocinador | Solo el dueño tiene la intención |
| Aceptar o rechazar hallazgos y su severidad | Un hallazgo es una afirmación hasta que el dueño lo juzga |
| Todo lo que sale de la casa o no se puede deshacer: enviar, publicar, borrar, comprometer gasto, aprobar, cambiar herramientas compartidas | Ver `references/guardrails.md` |
| La verificación final | Tú revisas la evidencia, no repites la afirmación del delegado |
| Juzgar si un hito está terminado | El traspaso aporta la evidencia para ese juicio; no es el juicio |

## Si vale la pena delegar

Decide el tamaño, no el tiempo. Si el brief sería casi tan largo como el trabajo, haz el trabajo.

| Situación | Quién |
|---|---|
| Sabes exactamente qué cambiar y es mecánico | Tú, directamente |
| Requiere exploración o no estás seguro del mecanismo | Un delegado |
| Un enfoque ingenuo cae en una trampa | Un delegado, con la trampa escrita en el brief |
| El resultado requiere tener todo en una sola cabeza, o necesitas el razonamiento tú mismo | Tú |

Aprovecha el paralelismo o no lo pagues: si solo vas a esperar, tomaste la latencia y nada del rendimiento.

## El brief (tres partes, en este orden)

1. **Objetivo y por qué.** Qué resultado, para quién y qué decisión alimenta ("estamos eligiendo entre A y B"). Es la parte que más se omite y la que un delegado no puede reconstruir.
2. **Restricciones que obligan, incluidos los "no hacer".** Nombra las trampas: el atajo plausible que sería incorrecto y por qué. Nombra lo que no se puede tocar.
3. **Prueba de terminado para este traspaso.** Qué evidencia se aceptará, qué verificaciones harás tú mismo y qué debe reportar el delegado si no pudo verificar algo ("escrito, no ejecutado").

Además: prescribe los medios solo cuando sean requisitos duros; comprime la evidencia, no el contexto; pide al delegado que confirme o refute cada afirmación que sostiene la conclusión contra una fuente primaria; los briefs largos van en un archivo; cuando un dato cambia a media tarea, agrega una sección con fecha "Agregado mientras trabajas" en lugar de un mensaje aparte. Plantilla completa: `references/briefing-template.md`.

## Mientras corre

- No edites aquello en lo que trabaja un delegado. Espera, o dale copias separadas.
- Nunca dos escritores en el mismo documento o registro a la vez; dale a cada uno su propia copia y fusiona de forma deliberada, conservando las entradas de ambos lados.
- Varios delegados a la vez valen la pena solo cuando sus resultados no se traslapan y tienes tiempo de revisar cada uno; la revisión suele ser el cuello de botella, no la producción.
- El trabajo en paralelo comparte más que archivos: cuentas, datos de prueba, números de secuencia, espacios de calendario. Reserva los números compartidos en cada brief.

## Cuando regresa

- Trata el resultado como trabajo sin revisar. Léelo antes de creerle.
- Comprueba que el trabajo exista (el archivo cambió, el registro está) antes de creerle a un reporte que dice que ocurrió.
- Vuelve a ejecutar tú las verificaciones y reemplaza con las tuyas cualquier evidencia que escribió el delegado.
- Separa el traspaso en correcciones que puedes aceptar y decisiones de producto que solo el dueño puede tomar.
- Pon arriba una línea de estatus con fecha cuando recibes un traspaso (aceptado, revisado por quién, qué sigue pendiente), y guarda tus cambios en su propia sección.
- Si la misma corrección correcta sigue fallando, el modelo del problema está mal: deja de corregir y haz una pregunta que distinga entre dos explicaciones.

Lista de revisión y reglas de evidencia: `references/review-of-delegated-work.md`.

## Revisión independiente

Quien produjo el trabajo no lo libera. Usa a otra persona o una sesión nueva de agente que no lo construyó y que reciba el entregable y el objetivo, no tu argumento de por qué es correcto. El brief del revisor omite lo que encontraron revisores anteriores.

## Referencias

| Archivo | Contiene | Léelo cuando |
|---|---|---|
| `references/briefing-template.md` | Esqueleto del brief y el traspaso que el delegado escribe de vuelta | Escribes cualquier brief de más de un párrafo, o lees un traspaso |
| `references/review-of-delegated-work.md` | Cómo revisar un resultado delegado y qué evidencia exigir | El trabajo regresó y debes decidir si lo aceptas |
| `references/ai-agent-operating-rules.md` | Reglas para agentes de IA que trabajan en un producto | Configuras o haces el brief de un agente de IA, o después de que uno se excedió |
| `references/project-instructions.md` | El archivo de entrada del proyecto: decisiones del dueño, índice de documentos, filas de ruteo | Creas o reestructuras las instrucciones que un agente lee al empezar |
| `references/guardrails.md` | Cómo sostener acciones riesgosas con verificaciones, aprobaciones y reglas de herramientas, incluida la mecánica de los hooks | Una regla se sigue rompiendo, o una acción nunca debe ocurrir sin que se pida |
| `references/agent-instructions.md` | Método completo del archivo de entrada: forma, dos secciones, carga, dónde va cada cosa, reglas siempre activas, presupuestos, prosa frente a código, cómo escribir una regla | Creas o reestructuras el archivo de entrada, o un agente ignoró una regla que tenía |
| `references/agent-instructions-router.md` | Filas de ruteo, pasadas de release y de errores, archivado sin acumulación, revisión de huérfanos | Escribes filas de ruteo, una regla se pasó por alto en su momento, o se agregó un documento |
| `references/agent-instructions-rules.md` | Presupuestos, prosa frente a código, cómo escribir una regla, reglas de trabajo, graduación de la memoria | Fijas presupuestos, agregas una regla o escribes la sección de reglas de trabajo |
| `references/handoff-package.md` | Campos de un traspaso entre roles, ejemplos a lo largo de la cadena de un proyecto, aceptación y registro | Un rol termina una etapa, o llega un traspaso y debe aceptarse |
| `references/windows-shell.md` | Ejecutar agentes en una máquina Windows: trampas de shell y de rutas | Los agentes corren en Windows, o un comando falló por entrecomillado o rutas |
| `references/windows-shell-text-and-analysers.md` | Codificaciones de texto, finales de línea e indicaciones de los analizadores cuando los agentes corren en Windows | Un script o un analizador interpreta mal el texto o las rutas en Windows |
| `references/windows-shell-processes-and-versions.md` | Limpieza de procesos, permisos y la tabla de repruebas por versión de herramienta | Los agentes dejan procesos atrás, o el comportamiento cambió tras una actualización |
| `references/scripts.md` | Verificadores neutrales para archivos de instrucciones y texto: presupuestos, alcanzabilidad, codificaciones, sondeo de argumentos | Quieres verificar los archivos de instrucciones del proyecto o encontrar problemas de entrecomillado del shell |

Relacionado: `/pm:records` (niveles de evidencia, decisiones), `/pm:quality-launch` (niveles de verificación), `/pm:risks` (riesgos encontrados al delegar), `/pm:profile-setup` (el perfil que fija rutas escribibles y límites).

## Cómo saber que funcionó

- Cada brief indica el objetivo y la decisión que alimenta, las restricciones obligatorias con sus trampas y la prueba de terminado.
- Ningún resultado se aceptó solo por un reporte: cada aceptación cita evidencia que inspeccionaste o volviste a ejecutar.
- Las acciones de la tabla de lo que nunca se delega las hizo el dueño, y toda decisión de producto encontrada en un traspaso llegó al dueño como decisión, no como corrección.
