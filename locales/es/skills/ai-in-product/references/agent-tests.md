# Pruebas de un agente incorporado

Propósito: las pruebas que corren en la compuerta normal, sin llamada al modelo, y qué fija cada una. Hacen verificables las promesas de una ficha y mantienen honesto al wrapper.

Úsalo cuando: agregas o cambias un agente, su wrapper, sus herramientas o su ficha. Las pruebas que llaman al modelo real están en `references/agent-live-tests.md`; el contrato de la propuesta está en `references/proposal-store.md`.

## La prueba de la ficha

Lee las fichas del documento de automatización por sus encabezados y las compara con las herramientas que la ruta pasa a cada agente. Falla ante:

- una herramienta faltante, sobrante o mal nombrada;
- una herramienta wrapper (de archivos, skills, alojada, de servidor externo) sin fila;
- una entrada de herramienta que nombra a una persona, cuenta, cliente, correo o workspace;
- una fila `asks` y una herramienta `ask_` que discrepan, un destino sin directorio o sin ficha, o un especialista que lista una herramienta `ask_`;
- una regla marcada "enforced in code" sin una prueba que falle sin ella (se verifica por revisión, respaldada por la siguiente sección).

## Una prueba por regla aplicada

Para cada línea de la columna "enforced in code" escribe una prueba que falle cuando se quite el código. Para un reembolso: prepáralo, quita el permiso, haz clic y verifica que el pago no cambió. Quita el código y míralo fallar antes de confiar en ella (verificación de mutación).

## Pruebas del wrapper (sin llamada al modelo)

Escribe el guion del lado del modelo (un transporte falso que devuelve respuestas con guion) y ejecuta contra él el ciclo real de la biblioteca.

| Área | Qué se fija |
|---|---|
| Resolución | Resolución de directorios y validación de nombres |
| La solicitud | Prompt del sistema, marcadores de caché, modelo, esfuerzo, alternativas por modelo, la lista de herramientas, nombres duplicados rechazados, la lista de precios (un modelo sin precio es rechazado) |
| Historial | Enviado como turnos; los turnos vacíos y un turno inicial del asistente se descartan |
| Herramientas de archivos y skills | Confinamiento: referencias al directorio padre, rutas absolutas, enlaces que apuntan hacia fuera, nombres de archivos de entorno, archivos ocultos |
| Servidores externos | Análisis de la configuración, expansión de secretos, una variable faltante que falla por su nombre, solo se exponen las herramientas en lista de permitidos |
| La ejecución | Las herramientas corren; eventos; aritmética de costo; las herramientas de cierre terminan la ejecución solo cuando la respuesta tiene texto y no llama nada más; ambos topes detienen antes de que corran las herramientas; el rechazo y el corte son errores; un error de herramienta planeado y la oración fija para cualquier otra excepción; los reintentos agotados lanzan error |
| Consultas | Las dos listas de herramientas, una herramienta no ofrecida rechazada, el prompt nuevo y los ajustes de ejecución del especialista, un tope compartido bajo llamadas en paralelo, errores por detención y por respuesta vacía, metadatos de la ejecución |

## Verificaciones de mutación

Quita cada una de estas por turno y confirma que al menos una prueba unitaria se pone en rojo: el tope de turnos, la protección contra excepciones, la resolución de ruta real, la regla de archivos de entorno, el filtro de archivos ocultos, la rama de cierre, su condición de texto, el "every" de su condición (reemplázalo por "some") y la llamada que ejecuta las herramientas de cierre.

## Adiciones para servicio alojado

Las ofertas de herramientas de ambas sesiones, una herramienta no ofrecida rechazada, la propiedad (la conversación de otra persona responde como una inexistente), la ejecución que ignora eventos anteriores a su mensaje y se detiene cuando empieza otro mensaje, los límites que terminan la ejecución, el borrado de la sesión en cada salida y el tope bajo consultas en paralelo.

## Lo que la compuerta normal no puede mostrar

Cualquier cosa sobre el modelo real: que se siguen las instrucciones, que los rechazos se sostienen, que se entiende la redacción de la ficha. Eso es trabajo de la suite en vivo, fuera de la compuerta porque cuesta dinero.

## Cómo saber que funcionó

- La prueba de la ficha falla cuando se agrega una herramienta a la ruta y no a la ficha.
- Cada mutación de arriba pone en rojo al menos una prueba unitaria.
- Ninguna prueba de la compuerta llama al modelo real.
