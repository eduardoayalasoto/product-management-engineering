# Etapas 0 a 2 en detalle: brief, opciones de pantalla, diseño

Propósito: las tres primeras etapas: una sección de producto y un brief con la forma declarada, opciones de pantalla opcionales, y el kit de diseño y los artboards.

Úsalo cuando empieces un producto o revises una de sus tres primeras etapas. Las pantallas con datos de ejemplo y el setup están en `references/stages-sample-screens-and-setup.md`. Donde un ejemplo nombra los sustantivos de un producto, lee los tuyos.

## 0. Brief (opcional)

**Produce.** La sección del producto de las instrucciones del agente (corta, porque toda sesión la lee) con la forma declarada, más el brief detrás de ella: segmentos, propuestas de valor, jobs to be done, casos de uso. Todo lo que la idea deja abierto se convierte en una **entrada abierta** en el registro de decisiones. Sin código, sin diseño, sin archivo de entorno.

**Terminado cuando.** La sección del producto y el brief describen el producto con palabras con las que el dueño está de acuerdo, la forma está declarada y cada pregunta abierta es una entrada abierta.

- Pregunta primero lo que necesites; luego escribe, detente y lista las entradas abiertas. La idea son unas pocas oraciones: para quién es, qué hacen con ella, qué obtienen.
- Si el dueño ya aceptó una propuesta y dijo go a cada sugerencia, escribe en su lugar y lista lo que decidiste como entradas provisionales para una sola lectura.
- Donde la idea no resuelve algo, no adivines. Una conjetura escrita en el brief se lee como una decisión; registra una entrada abierta con las opciones que ves.
- Declara la forma (`references/product-shapes.md`). El trabajo de segmentos, curva de valor y propuesta de valor (`/pm:strategy`, `/pm:definition`) puede afinar un borrador; lo que produce es un borrador que el dueño confirma.
- La estrategia permanece como un stub hasta que el dueño confirme una (`references/decision-log-and-strategy.md`).

Sáltala cuando la sección del producto y el brief existan, o un taller te entregue el producto. Plantillas: `references/product-section-and-brief.md`.

## 1. Opciones de pantalla (opcional)

**Produce.** Opciones abiertas de producto y UX dibujadas en pantallas dentro de una página autocontenida, con las elecciones registradas en el registro de decisiones.

**Terminado cuando.** Cada decisión cubierta tiene una elección; la sección del producto y el brief concuerdan con las elecciones.

- Mantén un panel de opciones en la página: cada decisión abierta que una pantalla pueda mostrar, más las opciones encontradas al dibujarla, cada una con una recomendación. El dueño elige en la página o en el chat; cada elección va al archivo de la página y al registro en el mismo turno.
- Muestra el comportamiento que una pantalla oculta. Donde corresponda, añade un panel de permisos por actor (quién puede hacer qué, qué se rechaza). Para agentes embebidos muestra la ficha de cada agente y la pantalla en la que su persona hace clic: qué lee, qué puede hacer, qué espera un clic, qué se rechaza (`/pm:ai-in-product`).
- Captura y revisa la página bajo `/pm:ui-design` antes de que el dueño la vea. Registra cada elección con sus opciones, razón y disparador de reapertura.
- Mantén las pantallas en alta fidelidad, usando el CSS o los tokens del kit, para que la siguiente etapa construya el kit a partir de las elecciones.

Sáltala cuando una propuesta aceptada resolvió las opciones o ninguna elección abierta necesita una pantalla.

## 2. Diseño

**Produce.** El mapa de jobs (cada job en las palabras del usuario, su pantalla, la única pregunta de esa pantalla y su acción principal); el kit (tokens, primitivas y un README que dice qué contiene y por qué); artboards de las primeras pantallas, conservados en el repositorio. O bien dos direcciones para elegir, o bien un diseño existente adoptado. Sin código, base de datos ni archivo de entorno.

**Terminado cuando.** El dueño eligió o adoptó una dirección; el kit, el README y los artboards están en el repositorio; todo agente que construye pantallas carga el método `/pm:ui-design` (sin copia privada en el repositorio); cada valor crudo vive en los tokens y ninguno en la hoja de estilos del kit, sostenido por una prueba de nombres de tokens antes de que exista cualquier pantalla de la app.

- Parte del mapa de jobs; una pantalla sin job se corta. Si el producto reemplaza una herramienta conocida, parte de la estructura de esa herramienta.
- Solo el dueño puede saltar o aplazar el diseño. Un plan que corre primero el setup igual mantiene el diseño antes de cualquier pantalla de la app; registra cualquier excepción y qué trae de vuelta al diseño. Una etapa de diseño saltada sin disparador de regreso produjo bugs de layout que el dueño encontró al hacer clic.
- Diseña las dos primeras pantallas con sus estados vacíos: la pantalla principal del miembro (escritorio) y la del público, si existe (teléfono).
- Muestra dos direcciones genuinamente distintas como especímenes en una página, cada una con lo que optimiza y su contrapartida. Detente; una sola letra del dueño basta.
- Decide el tema con la dirección: una paleta o dos conjuntos de tokens. El harness de navegador fija un esquema de color y los pisos de contraste se prueban para cada conjunto.
- Tras la elección: construye el kit, reconstruye las dos pantallas a partir de él, conserva los artboards, haz commit, detente de nuevo. El layout, el texto, la tipografía, el color y el contenido del kit los propone el agente; usa texto real, un conjunto de íconos, phone first.
- Para igualar algo que existe, extrae sus colores, tipografía, espaciado, radios y movimiento como tokens y su layout como primitivas, y di en el README qué vino de dónde. Donde la fuente rompa una regla del método (un piso de contraste, un valor crudo), conserva la regla y declara qué cambiaste.

## Cómo saber que funcionó

- Cada etapa cumple sus líneas de produce y terminado-cuando con evidencia, no con una línea de estado.
- No existe código, base de datos ni archivo de entorno antes de que la etapa de diseño esté terminada o se registre su salto.
- El registro de decisiones muestra una elección o una entrada abierta por cada pregunta que plantearon las etapas 0 y 1.
