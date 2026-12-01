# Consultas entre agentes

Propósito: cómo un agente principal consulta a un especialista sin ampliar los poderes del especialista ni perder el tope de costo y de ejecuciones. Una consulta es una ejecución nueva dentro de la llamada a herramienta del principal, con su propia ficha.

Úsalo cuando: una ficha de agente tiene una fila `asks`, se agrega un especialista, o el costo total o el número de ejecuciones de un mensaje deben limitarse. El límite que conserva el especialista está en `references/tool-boundary.md`.

## Cómo funciona una consulta

| Qué | Regla |
|---|---|
| La herramienta | El principal recibe una herramienta `ask_<specialist>` por especialista, construida en cada solicitud, nombrada con los guiones del nombre del directorio convertidos en guiones bajos |
| La solicitud del especialista | Su propio archivo de instrucciones, una línea de contexto opcional escrita por la app y un mensaje de usuario con la pregunta del principal; corre con su propio modelo, límites y herramientas de cierre |
| Las herramientas del especialista | La app construye las herramientas propias del especialista para la misma persona que llama; el wrapper agrega solo herramientas del directorio propio del especialista. La ficha del especialista no puede listar una herramienta `ask_`, así que las consultas nunca se anidan |
| El contador | Todas las herramientas de consulta comparten un contador por mensaje. Reservan una ejecución de forma síncrona antes de iniciarla, de modo que las llamadas en paralelo no puedan excederlo, y cada ejecución terminada registra su agente y metadatos para el registro de costos |
| El resultado | Solo una respuesta terminada y no vacía llega al principal como éxito. Un rechazo por tope, una detención por error o una respuesta vacía le llega como un resultado de error |
| Tarjetas | Las herramientas de propuesta se cierran sobre la misma persona que llama, el mismo almacén y el mismo alcance emitido por la app que el flujo de tarjetas del principal; ese alcance existe antes de que se abra cualquiera de las dos ejecuciones |

## Por runtime

- **Ciclo directo y kit empaquetado:** la ejecución del especialista es un ciclo nuevo dentro de la llamada a herramienta, con la misma señal de cancelación que el turno del principal.
- **Servicio alojado:** dale a cada consulta su propia sesión para que la app controle cada ejecución. La función multiagente nativa del proveedor coloca la lista de agentes en el agente guardado, las anulaciones de sesión no llegan a los agentes de la lista, un presupuesto de sesión cubre todos los hilos, y el coordinador inicia a los delegados mediante herramientas de la plataforma sin un paso de la app que verifique antes el tope. En su lugar la app abre una sesión nueva sobre el mismo agente base con las instrucciones, herramientas propias, contexto, modelo y límites del especialista, envía la pregunta del principal, le da el mismo dueño y la señal de cancelación del turno del principal, la acota con su propio timeout, límite de turnos y presupuesto en centavos enteros, e intenta borrarla en cada salida. Una limpieza a nivel de dueño encuentra cualquier sesión de especialista que haya quedado. Cada una de esas sesiones reporta un costo de lista en centavos enteros, así que las ejecuciones pequeñas pueden leer cero.
- Donde un servicio alojado cobra por conversación o por hora, un presupuesto cubre toda la conversación; dilo en los límites de la ficha.

## Qué poner en la ficha

Una fila `asks` nombra al especialista; el especialista tiene su propia ficha; los límites del principal incluyen un tope de ejecuciones de especialista por mensaje; el tope se verifica antes de iniciar cada ejecución; cada ejecución conserva además sus propios límites. Una herramienta de consulta cuyo destino no tiene ficha, o un especialista que lista una herramienta `ask_`, falla la prueba de la ficha.

## Qué probar

- Las dos listas de herramientas (principal y especialista) son exactamente como dicen las fichas, y una herramienta no ofrecida es rechazada.
- El especialista recibe un prompt nuevo (sus instrucciones, contexto, pregunta) y sus propios ajustes de ejecución.
- Un tope compartido se sostiene bajo llamadas en paralelo; una detención o una respuesta vacía regresa como un resultado de error; los metadatos de la ejecución se registran.
- En un servicio alojado: la sesión del especialista se borra después y la sesión del principal conserva su dueño y herramientas.
- En vivo: el principal obtiene una palabra clave que solo el especialista puede producir (así una corrida aprobada demuestra que la consulta ocurrió), y las solicitudes registradas muestran que a cada agente se le ofrecieron exactamente sus propias herramientas.

## Cómo saber que funcionó

- Ninguna ficha de especialista lista una herramienta `ask_` y cada destino de `asks` tiene una ficha y un directorio, por prueba.
- Diez llamadas de consulta en paralelo contra un tope de tres inician tres ejecuciones.
- Una corrida en vivo devuelve la palabra nueva del especialista y las ofertas de herramientas registradas coinciden con las dos fichas.
