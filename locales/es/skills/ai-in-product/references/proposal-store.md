# El almacén de propuestas y el flujo de confirmación, como contrato

Propósito: especificar qué guarda las propuestas de las tarjetas de confirmación, para que cualquier almacén de datos y lenguaje pueda implementarlo y una prueba de contrato mantenga a toda implementación con el mismo comportamiento.

Úsalo cuando: implementas o revisas las herramientas de propuesta, la ruta de confirmación o el almacenamiento detrás de ellas. Las reglas de cara al usuario están en `/pm:ai-in-product` (la sección de la tarjeta de confirmación).

## Una definición por acción

Escribe cada acción una sola vez, para preparar y para el clic:

- un **nombre** y una descripción para el modelo;
- una **forma de entrada** que se analiza a sí misma, porque el clic vuelve a analizar los argumentos guardados (una transformación pertenece a prepare y run, no a la forma);
- un **sujeto**: aquello sobre lo que se actúa (por defecto: un hash de los argumentos; nómbralo donde argumentos redactados distinto signifiquen el mismo acto);
- **prepare(input, caller)**: solo lee, verifica que quien llama pueda actuar, lanza un rechazo cuando no es elegible, devuelve el título, las líneas y las palabras de los botones para la tarjeta;
- **run(input, caller, idempotency key)**: verifica de nuevo, luego actúa, y devuelve una oración para la herramienta de estado.

Donde los términos puedan cambiar entre la tarjeta y el clic, muestra al agente una revisión, tómala como argumento y rechaza una desactualizada. Una lista de herramientas por agente es leída tanto por la ruta como por la prueba de la ficha, así que no pueden discrepar.

## El registro guardado

| Campo | Significado |
|---|---|
| id | Aleatorio; lo que aprueba un clic |
| owner | La persona; un id opaco |
| scope | El id de la conversación, o el nombre del agente donde hay un solo chat; el mismo valor en las herramientas, el stream y la carga de la página |
| action, subject | Qué acto, sobre qué |
| args, card | Los argumentos analizados y la tarjeta tal como se mostró |
| state | pending, running, done, refused, failed, dismissed |
| note | Oración con el resultado |
| created, expires, consumed | Marcas de tiempo del reloj propio del almacén |

## Comportamiento que debe tener el almacén

1. **Una tarjeta abierta por dueño, acción y sujeto.** Abierta significa pending o running. Proponer lo mismo de nuevo conserva su id y recibe tiempo nuevo; argumentos cambiados, una tarjeta cambiada u otro chat retiran el id anterior y emiten uno nuevo, de modo que un clic aprueba exactamente lo que se mostró. No vuelve ninguna fila mientras una propuesta con clic para ese sujeto no tenga resultado registrado, así que la persona no puede proponerla de nuevo hasta que alguien la cierre.
2. **Consumir es atómico.** Una llamada mueve una propuesta pending y no expirada de ese dueño a running y devuelve su acción y argumentos; un segundo clic en carrera no obtiene nada. Cuando no tiene éxito dice por qué: gone (descartada o nunca existió), expired o used.
3. **Otro dueño y un id desconocido son indistinguibles.**
4. **Terminar registra el resultado** (done, refused, failed) solo para una propuesta running.
5. **Las propuestas expiradas y descartadas no se pueden usar y no bloquean una tarjeta nueva.**
6. **Recent devuelve solo las últimas diez** de ese dueño y alcance, para la herramienta de estado y la lista de tarjetas.
7. Los roles del navegador no tienen acceso a la tabla ni a las funciones; solo el servidor. Las funciones de propuesta corren con los privilegios de quien llama y una ruta de búsqueda vacía.

## La ruta de confirmación

- Listar por alcance, confirmar por id, descartar por id. El clic es su propia solicitud: consumir, volver a verificar el permiso y el estado actual, ejecutar, terminar. Lanza un rechazo solo ante una falla que ciertamente no hizo nada; cualquier otro error deja la propuesta en running y muestra "Verifica antes de reintentar" sin botón. Registra el id de la propuesta, nunca los argumentos.
- Rechaza las escrituras entre sitios usando primero los metadatos de fetch y el header de origen solo como alternativa (un origen opaco de una página sin referrer debe pasar cuando los metadatos dicen same-origin); limita los bytes de la solicitud sin depender del header de longitud; rechaza campos adicionales.
- Confirmar una propuesta ajena se ve exactamente igual que confirmar una desconocida.

## El stream alrededor de la ejecución

Después de la ejecución del modelo, envía siempre las tarjetas: texto, listas, enlaces, luego tarjetas de confirmación, incluso cuando el modelo nunca menciona una o la ejecución lanza error (primero las tarjetas, luego se reporta el error). Una ejecución vacía igual limpia la lista de tarjetas. Terminar el stream antes de tiempo cierra la ejecución interna. Después de un clic o un descarte, actualiza las tarjetas abiertas.

## Pruebas de contrato que debe pasar toda implementación del almacén

La misma suite corre contra el almacén de producción y uno en memoria o embebido: la misma propuesta renueva su id mientras que argumentos cambiados o una tarjeta cambiada la retiran; dueño, acción y sujeto conservan sus propios espacios y un chat nuevo se queda con la tarjeta; el mismo clic puede reclamar una fila una sola vez, incluso en una carrera; otro dueño y un id desconocido son indistinguibles; las propuestas expiradas y descartadas son inutilizables y no bloquean una tarjeta nueva; recent devuelve solo las últimas diez de su dueño y alcance.

Pruebas de flujo encima: proponer solo guarda una tarjeta, y los clics en carrera actúan una sola vez con la llave de idempotencia; un rechazo en prepare no guarda nada; un permiso perdido antes del clic da un rechazo sin actuar; la confirmación vuelve a analizar los argumentos guardados antes de poder actuar; una entrada que un segundo análisis cambiaría se rechaza antes de que exista una tarjeta; un error de la acción pudo haber actuado, así que queda sin resolver y no puede proponerse de nuevo; una ejecución que lanza error igual termina con las tarjetas; la ruta de confirmación rechaza escrituras entre sitios y acepta same-origin con un origen opaco.

## Cómo saber que funcionó

- La misma suite de contrato pasa en el almacén real y en uno ligero.
- Dos clics en carrera ejecutan la acción una sola vez, y un clic después de que quien llama perdió el permiso no cambia nada.
- Una caída dentro de run deja la propuesta en running sin botón, y la persona no puede proponer el mismo sujeto de nuevo hasta que se cierre.
