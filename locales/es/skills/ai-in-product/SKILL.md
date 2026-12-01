---
name: ai-in-product
description: "Úsala cuando un producto vaya a incluir un asistente o agente de IA dentro de él ('agrega un agente', 'un asistente de IA en la app', 'qué puede hacer', agentes que llaman a otros agentes). Ayuda a un product manager a acordar con el dueño una ficha de agente antes de construir nada: las herramientas exactas, qué hace cumplir el código y qué solo piden las instrucciones, quién confirma las acciones irreversibles, los límites de costo y de pasos, y cómo comprobar que lo que dice la ficha es lo que hace el código."
---

# IA en el producto: diseña un agente incorporado

**Acuerda una ficha de agente con el dueño antes de construir el agente.** La ficha dice para qué sirve un agente, cada herramienta que tiene, qué hace cumplir el código y qué espera el clic de una persona. Cada agente tiene su propia ficha, incluidos los especialistas. Abajo aparecen dos fichas: la *ficha de agente* describe a un agente; la *tarjeta de confirmación* es en la que hace clic una persona.

## Cuándo escribirla

- **Pon un borrador de la ficha en la propuesta o en la discusión misma.** "El asistente maneja la facturación" esconde la decisión. Lista las herramientas exactas. Para una acción que espera un clic, di quién hace clic, cuánto vive la tarjeta de confirmación, que funciona una sola vez y que solo la misma persona puede usarla.
- **Acuerda la ficha antes de planear el trabajo.** Guárdala en el documento de automatización del producto, el registro de lo que puede hacer cada agente (`/pm:records`).
- **Elige el runtime después de la ficha.** La ficha es la misma sin importar cómo se ejecute el agente (un ciclo de llamadas directas al modelo en tu propio servicio es la opción por defecto; un kit de agentes empaquetado o un servicio de agentes alojado solo cuando el dueño lo pida o el agente necesite su capacidad especial).
- **Cambia primero la ficha cuando cambie una herramienta, un prompt o un límite.** Un nuevo poder se acuerda antes de programarse. Una corrección de redacción que no cambia ninguna regla no requiere cambio de ficha.

## La ficha de agente

Escribe la lista exacta de herramientas y cada límite que el dueño acordó. Da a cada número su fuente, o márcalo como un supuesto. Cada herramienta tiene un solo tipo:

- `reads` devuelve datos que quien llama puede ver.
- `shows` hace que la app dibuje algo, como una fila marcada o un enlace.
- `writes` cambia algo que la persona puede deshacer; su fila dice cómo.
- `proposes` guarda una solicitud que solo un clic ejecuta.
- `asks` ejecuta a otro agente, que tiene su propia ficha.
- `wrapper` es una herramienta que agrega el runtime (herramientas de archivos, alojadas o de servidores externos).

Plantilla y un ejemplo completo: `references/agent-card.md`.

**Clasifica cada regla según lo que alguien pierde si el modelo la ignora.** Pregunta al dueño: "si el modelo ignorara esta oración, ¿qué perdería alguien?" El dinero, los datos de otra persona, algo enviado o borrado, o un gasto sin límite van en el código. Una molestia va en las instrucciones. Donde nadie pierde nada, déjalo al agente. Solo la primera columna es una salvaguarda; una oración en un prompt es una petición.

**Limita el mensaje completo cuando los agentes pueden llamar a otros agentes.** Cuenta cada ejecución de especialista que inicia un mensaje y verifica el tope antes de iniciar una; cada ejecución conserva además sus propios límites.

## Acciones e identidad

- **Dale al agente una herramienta de propuesta para cada acción que no se pueda deshacer:** mover dinero, enviar hacia fuera, borrar, cambiar accesos o el registro de otra persona, publicar. Una herramienta `writes` es solo para lo que la persona puede deshacer, con el acuerdo del dueño.
- **Nombra en la ficha quién puede hacer clic en cada propuesta.** La tarjeta de confirmación es para la persona que está en el chat. Cuando otra persona aprueba, la herramienta registra una solicitud y esa persona decide en su propia pantalla (`/pm:access-control`).
- **Construye las herramientas en cada solicitud alrededor de quien llama, tomado de la sesión.** Ninguna entrada nombra a una persona, cuenta, cliente, correo o workspace. Un id de recurso que pasa el modelo se verifica contra el acceso de quien llama. El agente puede ver el correo de quien llama en el contexto y no puede pasarlo a una herramienta.

## La tarjeta de confirmación

- **Dibújala a partir de lo que el código guardó, nunca del texto del modelo.** Un paso de preparación lee el registro, verifica que quien llama pueda actuar sobre él y devuelve el título, las líneas y las palabras de los botones. Un argumento del modelo se muestra solo donde la preparación lo coloca, a propósito. Escapa cada valor como texto; muestra como texto plano una URL que escribió el modelo.
- **Muestra las tarjetas de confirmación abiertas después de cada turno y al cargar la página**, en el orden texto, listas, enlaces, tarjetas de confirmación, incluso cuando la ejecución falla. El último evento de tarjetas reemplaza la lista, incluso vacío; tras un stream roto, obtén la lista de nuevo.
- **Exige un clic aparte de la misma persona antes de que expire.** Un "sí" escrito no ejecuta nada. El clic es su propia solicitud: consume la propuesta, vuelve a verificar el permiso y el estado actual, y luego actúa. Una herramienta de estado le dice al agente qué pasó.
- **Una propuesta usada está usada aunque el resultado sea desconocido.** Como máximo una vez. Una caída o un timeout la deja "running", mostrada como "Verifica antes de reintentar" sin botón; alguien la revisa y la cierra. Lanza un rechazo solo ante una falla que ciertamente no hizo nada. Pasa el id de la propuesta como llave de idempotencia de la llamada externa.
- **Un alcance por chat, reutilizado en todas partes**: el id de la conversación (o el nombre del agente donde hay un solo chat). Un sujeto tiene una tarjeta de confirmación abierta; la misma propuesta de nuevo conserva su id y recibe tiempo nuevo; argumentos cambiados, una tarjeta cambiada u otro chat retiran la anterior, de modo que un clic aprueba exactamente lo que se mostró.
- **Escribe cada acción una sola vez, para preparar y para el clic.** Donde los términos puedan cambiar entre la tarjeta y el clic, muestra una revisión y rechaza una desactualizada.

## El límite y los topes

La lista de herramientas es el límite; cada capa se fija con una prueba. Detalles: `references/tool-boundary.md`.

## Pruebas y la verificación de lo previsto contra lo implementado

- **Prueba cada ficha contra las herramientas que pasa la ruta.** La verificación lee las fichas del documento de automatización y falla ante herramientas faltantes, sobrantes o mal nombradas, herramientas wrapper sin fila, entradas que nombran a una persona y herramientas de consulta cuyo destino no tiene ficha o que se anidan.
- **Da a cada regla marcada "enforced in code" una prueba que falle sin ella.** Para un reembolso: quita el permiso después de preparar y verifica que el clic deja el pago sin cambios.
- **Antes de liberar cualquier cambio de agente, prompt o modelo, ejecuta la suite en vivo** contra el modelo real, registra la corrida en el mapa de cobertura y compara cada ficha con el código (`/pm:quality-launch`).

## Referencias

| Archivo | Contiene | Úsalo cuando |
|---|---|---|
| `references/agent-card.md` | La plantilla de la ficha, tipos de herramienta, un ejemplo completo, la tabla de código contra instrucciones | Redactas o revisas la ficha de cualquier agente |
| `references/tool-boundary.md` | Las cinco capas del límite, especialistas, herramientas de conocimiento y de servidores externos, historial, alojamiento, topes de costo, las verificaciones de release | Conectas un agente, explicas su límite, o antes de que salga de la máquina de un desarrollador |
| `references/runtime-choice.md` | Las tres formas de runtime, qué posee todo wrapper, campos de la solicitud, cambiar entre runtimes, reglas de alojamiento | Eliges o cambias cómo corre un agente, o explicas la elección |
| `references/runtime-direct-loop.md` | Límite de herramientas, herramientas de conocimiento y de skills, servidores externos, cómo termina una ejecución, conteo de costo, qué medir | Escribes o cambias el wrapper por defecto |
| `references/runtime-packaged-toolkit.md` | Fugas que cerrar en un runtime de subproceso de motor: skills, servidores, instrucciones, permisos, entorno, alojamiento | El dueño pidió un kit empaquetado, o un agente necesita un shell |
| `references/runtime-hosted-service.md` | Sesiones, un turno, llamadas sin respuesta, borrado, gasto, herramientas alojadas, la pantalla de chat en un servicio de agentes alojado | El dueño pidió un runtime alojado, o un agente necesita un sandbox alojado |
| `references/agent-consultations.md` | Las reglas de la herramienta `ask_`, el contador compartido de ejecuciones, el manejo por runtime, qué probar | Una ficha de agente tiene una fila `asks`, o las ejecuciones de un mensaje deben limitarse |
| `references/proposal-store.md` | El flujo de confirmación como contrato: definición de la acción, registro guardado, comportamiento del almacén, ruta, pruebas de contrato | Implementas o revisas las herramientas de propuesta y su almacenamiento |
| `references/agent-tests.md` | La prueba de la ficha, pruebas por regla, pruebas del wrapper, verificaciones de mutación | Agregas o cambias un agente, su wrapper o su ficha |
| `references/agent-live-tests.md` | Las verificaciones con el modelo real, cuándo corren, qué demuestra cada una | Antes de liberar un cambio de agente, prompt, herramienta o modelo |

Relacionadas: `/pm:access-control` (quien llama, permisos, clase de amenaza para agentes), `/pm:product-mcp` (exponer el producto a agentes externos), `/pm:delegation` (instruir a agentes que construyen), `/pm:risks`.

## Cómo saber que funcionó

- El dueño acordó una ficha cuyas herramientas coinciden con las de la ruta, por prueba.
- Una tarjeta de confirmación sobrevive a un turno fallido, y dos clics en carrera ejecutan la acción una sola vez.
- Cada fila "enforced in code" tiene una prueba que falla cuando se quita el código.
