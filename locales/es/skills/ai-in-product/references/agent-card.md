# La ficha de agente

Propósito: la plantilla que un dueño acuerda antes de construir un agente, y un ejemplo completo del cual copiar la forma.
Úsalo cuando: redactas, revisas o cambias la ficha de cualquier agente incorporado.

## Plantilla

```md
### Ficha de agente: <nombre del agente>

Trabajo: <un solo trabajo>
Quién le habla y dónde: <roles y superficie, incluidos los agentes que lo llaman>
Qué ve: <lo que tiene enfrente antes de cualquier llamada a herramienta>

| Herramienta | Tipo | Qué hace |
| --- | --- | --- |
| `<tool_name>` | <reads / shows / writes / proposes / asks / wrapper> | <efecto y alcance> |

Nunca: <acciones o datos fuera de su trabajo>
Límites: <pasos por ejecución, dinero por ejecución (por conversación donde el runtime cobre por conversación), ejecuciones por persona por hora, ejecuciones de especialistas por mensaje si hay varios agentes, interruptor de apagado>

| Aplicado en código | Pedido en las instrucciones | Dejado al agente |
| --- | --- | --- |
| <regla y dónde se sostiene> | <instrucción> | <decisión> |
```

Reglas para llenarla:

- **Una ficha por agente**, incluidos los especialistas. Una herramienta de consulta se llama `ask_<agent>` y su destino tiene su propia ficha; la ficha de un especialista no puede listar una herramienta de consulta (sin anidación).
- **Cada herramienta listada, con su tipo.** Las herramientas que agrega un runtime (lectura de archivos, búsqueda o código alojados, servidores externos) son filas `wrapper`. Una herramienta ausente de la ficha es un poder que nadie acordó.
- **Las entradas nunca nombran a una persona, cuenta, cliente, correo o workspace.** La identidad viene de la sesión.
- **Cada número tiene una fuente o se marca "(supuesto)".**
- **Clasifica cada regla según lo que alguien pierde si el modelo la ignora.** Dinero, datos de otra persona, algo enviado o borrado, gasto sin límite: primera columna. Una molestia: segunda. Nada perdido: tercera. Una regla listada en la columna equivocada es el error común: una línea puesta bajo "pedido" que el dueño espera que se sostenga no es una salvaguarda.
- **Para una herramienta de propuesta, di** quién hace clic, cuánto vive la tarjeta de confirmación, que funciona una sola vez y que solo la misma persona puede usarla.

## Ejemplo completo (reemplaza cada fila y cada número)

Un agente de soporte para un producto con membresías de pago.

### Ficha de agente: support

Trabajo: Responder preguntas de facturación de un producto de membresías.
Quién le habla y dónde: Miembros con sesión iniciada en el chat de soporte de la cuenta.
Qué ve: El chat hasta el momento, el correo de quien llama y su plan actual.

| Herramienta | Tipo | Qué hace |
| --- | --- | --- |
| `list_invoices` | reads | Lista las facturas de quien llama. |
| `show_invoice` | shows | Dibuja una fila de factura, después de verificar que es de quien llama. |
| `save_draft_note` | writes | Guarda un borrador privado. Deshacer restaura la versión anterior. |
| `propose_refund` | proposes | Propone un reembolso total. El miembro hace clic en "Reembolsar factura". |
| `proposal_status` | reads | Informa qué pasó con las propuestas recientes de este chat. |
| `list_files`, `search_files`, `read_file` | wrapper | Listan, buscan y leen archivos de políticas. |

Nunca: Cambiar los registros, derechos de acceso o datos de pago de otro miembro.
Límites: 8 pasos por ejecución (supuesto), $0.20 por ejecución (supuesto), 6 ejecuciones por persona por hora (supuesto). Sin especialistas. Un interruptor del servidor detiene las ejecuciones y los reembolsos.

| Aplicado en código | Pedido en las instrucciones | Dejado al agente |
| --- | --- | --- |
| Toda lectura y escritura está acotada a la sesión. Un id de factura se verifica antes de dibujar su fila. | Explicar cómo deshacer un borrador guardado. | Si usar una lista. |
| Solo el miembro que lo pidió puede hacer clic, una vez, dentro de 10 minutos (supuesto). El clic vuelve a verificar la elegibilidad del reembolso. | Señalar el botón; nunca decir que el reembolso ocurrió. | Qué ejemplo explica la política. |
| La ruta y el runner sostienen los límites. El clic verifica también el interruptor de apagado. | Preguntar qué factura, si hay varias. | Cómo redactar una pregunta de seguimiento. |

## Lectura de la ficha con el dueño

Pregunta tres cosas por fila: ¿se quiere este poder?, ¿el límite es correcto? y ¿la regla está en la columna correcta? Donde el dueño diga que una línea debe ser una garantía, pasa a la primera columna y recibe una prueba. Donde el dueño diga que una línea es una preferencia de estilo, pasa a la segunda. Registra las palabras del dueño y la fecha junto a cualquier cambio.

## Cómo saber que funcionó

- Cada herramienta de la ruta aparece en la ficha y cada fila de la ficha existe en la ruta (una prueba las compara).
- Cada límite tiene un número y una fuente o "(supuesto)".
- Un lector puede decir, para cada regla, qué se pierde si el modelo la ignora y qué columna la sostiene.
