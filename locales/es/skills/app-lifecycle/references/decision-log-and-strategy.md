# El registro de decisiones del producto y la estrategia opcional

Propósito: el registro de decisiones es un registro fechado de las decisiones de producto que tuvieron opciones reales; la estrategia dice hacia dónde va el producto, una vez que el dueño la ha confirmado.

Úsalo cuando reabras o registres una decisión, elijas entre opciones que una decisión anterior pudo haber sopesado, o reabras una elección por defecto, y cuando una decisión dependa de la dirección y no de lo que el producto hace hoy.

## El registro de decisiones

Léelo antes de reabrir una decisión. Cuando se reabre una elección por defecto, la sección de producto nombra la reapertura y la entrada aquí contiene el razonamiento.

Reglas:
- Lo más nuevo primero, una entrada por decisión.
- Una entrada es un recibo. Una reversión posterior es una entrada nueva que nombra la que reemplaza; la entrada vieja nunca se edita para convertirla en la respuesta nueva.
- Una pregunta aún no decidida es una entrada abierta (picked: open, con las opciones vistas hasta ahora), que se completa en lugar de reemplazarse cuando el dueño elige. La etapa del brief convierte todo lo que la idea deja abierto en entradas abiertas; la etapa de opciones de pantalla las cierra.
- Cuando una página de propuesta o una pasada de diseño ofrece opciones, las opciones y la elección del dueño aterrizan aquí.
- Una elección que hizo el agente bajo un visto bueno general del dueño es provisional: elegida por el agente, con el visto bueno citado, listada para una sola lectura del dueño. Pasa a ser una elección una vez que el dueño la ha leído, o una entrada nueva donde el dueño diga otra cosa.
- Toda entrada tiene un disparador de reapertura. Una decisión sin condición declarada para revisarla se vuelve a discutir cada vez que alguien nuevo se topa con ella.
- Toda elección dice quién la hizo: el dueño, con sus propias palabras, o el agente, con por qué fue decisión del agente. Un número que propuso el agente se etiqueta como su propuesta hasta que el dueño la confirme. Una elección sin atribución se lee, una semana después, como del dueño.
- El registro registra decisiones. Las preguntas se publican donde el dueño las responde; una vez respondidas, registra la decisión aquí en el mismo turno y cierra la pregunta.
- Solo decisiones de producto. Una regla sobre cómo construir pertenece a las instrucciones del agente; el trabajo diferido pertenece al backlog con su disparador de revisión (`/pm:records`).

Esqueleto:

```markdown
# Product decisions

Newest first, one entry per decision. A later reversal is a new entry that names the one it replaces. A question not yet decided is an open entry, filled in when the owner picks.

## YYYY-MM-DD: <the decision, in a few words>

- Options considered: ...
- Picked: ... (by the owner: "their words" | by the agent: why it was the agent's call | provisional | open)
- Why: ...
- Reopen when: ...
```

Forma según el tipo: para una pregunta sobre si las preguntas de una sala esperan a un moderador, las opciones son siempre moderada, nunca moderada, o la elección del anfitrión al abrir una sala (marcada por defecto). La elección es la del anfitrión, guardada en la sala, con un cambio posterior atómico con la cola que afecta, por el dueño con sus palabras. La condición de reapertura es observable, no «si hace falta».

## La estrategia (opcional)

Hacia dónde va el producto, tal como lo ha confirmado el dueño, con la fecha de esa confirmación. Léela solo una vez confirmada; una estrategia sin confirmar no es un insumo para una decisión.

Reglas:
- Déjala como esbozo hasta que el dueño confirme una estrategia.
- Nunca la llenes con un borrador que el dueño no ha confirmado. El brief describe el producto como debe funcionar ahora; una suposición aquí la leería cada sesión posterior como un compromiso (`/pm:strategy` produce borradores para que el dueño los confirme).

Esqueleto:

```markdown
# Product strategy (optional)

Where the product is going, as the owner has confirmed it. Stub until confirmed.

Confirmed by the owner on YYYY-MM-DD:
<...>
```

## Cómo saber que funcionó

- Toda entrada tiene opciones, una elección con su autor, una razón y un disparador de reapertura, o está explícitamente abierta o provisional.
- Ninguna entrada vieja fue reescrita; las reversiones son entradas nuevas que nombran a su predecesora.
- El archivo de estrategia es un esbozo o lleva una fecha de confirmación.
