# Recuperación para creaciones externas no idempotentes

Propósito: hacer que toda escritura a un sistema externo sea segura de repetir tras una falla o una respuesta perdida, cuando el sistema externo no da ninguna garantía de idempotencia. Esta clase fue la mayor fuente de hallazgos graves en series de revisión de herramientas que escriben a servicios externos.

Úsalo cuando: un cambio crea objetos en un sistema que no controlas, antes de que llegue a su primera revisión. Supone que un solo worker ejecuta una operación dada a la vez; varios workers necesitan primero un reclamo.

## Mapea primero cada escritura externa

Para cada escritura externa, pon en una tabla de pasos el estado durable antes y después, y registra qué hace una repetición tras una falla en cada punto.

| External write | Durable state before | Durable state after | What a rerun does |
|---|---|---|---|
| Create an object | Registro de intención con una etiqueta de búsqueda única que la creación escribe en el objeto | El identificador externo, guardado una vez conocido | Después de guardar la intención y antes de guardar el identificador, busca la etiqueta. Después de guardar el identificador, continúa desde ese registro. |

## Reglas

- **Trata una creación como rechazada solo cuando la interfaz documenta que no se creó nada.** Un tiempo de espera agotado, un error del servidor o una respuesta de conflicto que puede significar que el objeto existe deja el resultado desconocido.
- **Cuando el resultado es desconocido, busca la etiqueta que escribió la creación.** Si se encuentra, registra el identificador y reanuda. Si está ausente, retén la operación para una persona e impide que cree de nuevo mientras el resultado sea desconocido.
- **Confirma una prueba de inyección de fallas por cada punto de falla junto con el código.** Ejemplo: deja que el servidor cree el objeto, pierde la respuesta y demuestra que una repetición encuentra el objeto etiquetado con una sola llamada de creación en total.
- **Corrige la clase, no el camino.** Parchar caminos individuales siguió exponiendo fallas en caminos adyacentes; la tabla anterior es la corrección de la clase.
- **Toma un identificador irreversible solo después de que cada paso falible haya pasado una vez** (`references/test-rules-reading-runs.md`).

## Pregunta para el revisor

Al revisar un cambio así, pregunta: para cada escritura externa, ¿qué existe afuera después de una falla entre la escritura y el identificador guardado, y qué línea de la tabla dice qué hace la repetición?

## Cómo saber que funcionó

- Cada escritura externa tiene una fila en la tabla de pasos, revisada antes de la primera ronda de revisión.
- Cada punto de falla tiene una prueba de inyección de fallas confirmada, incluido el caso de respuesta perdida con una sola llamada de creación.
- Una repetición tras una falla simulada no produce ningún objeto duplicado ni intención atascada.
