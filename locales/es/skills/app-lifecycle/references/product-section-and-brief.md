# La sección del producto y el brief del producto

Propósito: dos documentos cortos que se escriben en la etapa 0. La sección del producto contiene lo que toda sesión necesita saber sobre este producto, en el archivo que toda sesión lee. El brief contiene la profundidad detrás de ella: para quién es el producto y qué hace por ellos.

Úsalo cuando escribas cualquiera de los dos documentos, actualices uno tras una decisión o juzgues si un cambio le sirve a alguien.

## La sección del producto de las instrucciones del agente

Está junto a la sección general (cómo se construye cualquier app) en las instrucciones del agente (`/pm:delegation`). Cuando las dos discrepan, la sección general manda en la mecánica y la sección del producto en el producto. Se escribe en la etapa 0, corta, con la forma declarada, y se actualiza cada vez que una decisión cambia lo que dice.

Reglas:
- Solo lo que toda sesión necesita. Los segmentos, las propuestas de valor, los jobs y los casos de uso son el brief; las fases y el estado completo son el plan; las decisiones y opciones son el registro de decisiones. La sección no repite ninguno.
- La forma se declara aquí y la lee cada etapa (`references/product-shapes.md`).
- Las restricciones de datos se enuncian aquí y en ningún otro lado; los demás documentos apuntan aquí. Cada una es una oración contra la que se puede verificar una migración.
- El estado son como máximo tres líneas: etapa actual, qué está en producción, qué espera a quién. Nunca la historia de cómo se llegó ahí; una sección de estado larga crece hasta ser la mayor parte del archivo y hay que sacarla una y otra vez.

Esqueleto:

```markdown
# 2. This app: <product name>

Holds only what every session needs. Brief: <path>. Plan and status: <path>. Decisions and options: <path>.

## 2.1 What it is
<Product name and its complete core journey in one short paragraph: who uses it, what they do, what they get.>

## 2.2 Users
<One line per user group: who they are, how identified. Name the payer if anyone pays and the anonymous public if there is one.>

## 2.3 Product shape and reopened defaults
- Workspace model: <organization (default) | individual>
- Billing: <the provider's billing (default) | none, because the owner makes it free>
- Anonymous public: <yes | no>
- Embedded agents: <no | each agent's name, job, proposed-only actions, card location>
- Member home: <route sign-in lands on>
Reopened defaults: <choice, trigger, replacement, dated decision-log entry; or "None.">

## 2.4 Who can do what
<Table of actor x identity x can x cannot. Permission strings. When the product bills, the entitlement slugs the code gates on and what each unlocks.>

## 2.5 Not in scope
<Adjacent capabilities deliberately excluded.>

## 2.6 Constraints that shape the data
<Invariants, limits, ownership and lifecycle rules, each checkable against a migration.>

## 2.7 Status
<At most three lines.> Full status and phases: <plan path>; shipped releases: <history path>.
```

Ejemplo por tipo. Para un producto de preguntas y respuestas en vivo, "What it is" dice: un anfitrión abre una sala y recibe un código para unirse; la audiencia entra desde sus teléfonos sin cuenta, hace preguntas y vota a favor; los moderadores aprueban, ocultan, fijan y marcan como respondidas; la sala se actualiza en vivo; al cerrarse, el anfitrión recibe la transcripción por correo. Forma: organización, billing del proveedor, público anónimo sí, agentes embebidos no. Usuarios: educadores independientes (primer cliente), equipos pequeños y la audiencia (nunca se registra, nunca es el cliente, siempre es la razón por la que el producto funciona).

## El brief del producto

Léelo antes de planear una fase o etapa, antes de escribir un caso de uso o flujo, y al juzgar si un cambio le sirve a alguien. Se escribe en la etapa 0 con el dueño. Lo que la idea no resuelve se convierte en una entrada abierta del registro de decisiones, no en una conjetura aquí. El trabajo de discovery y estrategia (`/pm:discovery`, `/pm:strategy`) puede afinar un borrador; el dueño lo confirma.

Reglas:
- Los casos de uso se escriben aquí y solo aquí, numerados; los flujos, las pruebas y el plan los señalan por número.
- El brief describe el producto como está pensado para funcionar ahora. La dirección pertenece a la estrategia, y solo una vez confirmada.

Esqueleto:

```markdown
# Product brief

## Segments
<Distinct user groups, one bullet each. Name the first customer; separate the payer from any anonymous public.>

## Value propositions
<One bullet per actor: outcome, the alternative used today, why this is worth choosing.>

## Jobs to be done
<"When ..., I want ..., so ..." statements in the user's voice.>

## The method
<Only when the product implements a published method: steps in order, a source for each, which source the owner calls the authority. Use cases follow this order.>

## Use cases
<Numbered end-to-end journeys, each from an actor and action to an observable result.>
```

Ejemplo por tipo: los segmentos son educadores independientes (primer cliente), equipos pequeños y la audiencia. Una propuesta de valor: cada pregunta en una sola lista ordenada en lugar de un scroll de chat, moderación antes de que algo llegue a la pantalla, nada se pierde al final, frente al núcleo del producto establecido por menos. Un job: cuando estoy presentando quiero que las preguntas se recojan y se ordenen sin tener que vigilar un chat, para responder las que importan. Un caso de uso: un anfitrión abre una sala, la audiencia entra con el código, pregunta y vota, el proyector muestra las preguntas principales ordenadas.

## Cómo saber que funcionó

- La sección del producto cabe en una o dos pantallas y no contiene ningún caso de uso, lista de fases ni discusión de opciones.
- Cada caso de uso existe una sola vez, con número, en el brief.
- Cada pregunta que la idea dejó abierta aparece como entrada abierta en el registro de decisiones.
