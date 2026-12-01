# Corrección: gramática, lógica y fluidez

Propósito: revisar un texto en busca de errores que confunden o engañan al lector y proponer arreglos puntuales, sin reescribirlo. Es la pasada de un corrector de estilo: el autor conserva su voz.
Úsalo cuando: un borrador (reporte, correo, PRD, nota de versión, texto de interfaz) debe revisarse antes de salir, o alguien pregunta «¿esto es claro y correcto?». El barrido de señales de IA (`references/tells.md`) se corre aparte: la corrección busca errores, el barrido busca patrones que suenan a máquina.

## Antes de leer

1. **Objetivo:** qué debe lograr el texto (informar, persuadir, pedir una decisión, instruir). Si no está dicho, pregunta una vez o escribe `[pending: confirm with <role>]`.
2. **Audiencia y registro:** quién lo lee y qué tan formal debe ser. Si existe `.pm/voice.md`, toma la audiencia, el idioma y el registro de la sección que corresponda (`/pm:writing`, guía de voz y tono) y verifica el texto contra ella.
3. **Idioma y variante:** corrige en el idioma y la variante del propio texto (por ejemplo español latinoamericano, inglés británico). Aplica las reglas de ese idioma, no las del inglés. Si el texto mezcla idiomas a propósito (términos que se dejan en otro idioma), no los toques.

## Qué buscar

| Categoría | Ejemplos | Arreglo típico |
|---|---|---|
| **Gramática** | Ortografía, puntuación, concordancia entre sujeto y verbo o sustantivo y adjetivo, tiempo verbal que cambia dentro de un mismo periodo, artículos, modificadores mal colocados | La forma correcta, con la regla dicha en palabras sencillas |
| **Lógica** | Una afirmación sin sustento, una contradicción entre dos enunciados, una causa afirmada sin evidencia, una idea inconclusa, una cifra o fecha que no coincide con otra del mismo texto | Pedir la evidencia, conciliar los enunciados o marcar la afirmación como no sustentada |
| **Fluidez** | Saltos bruscos entre temas, una serie de oraciones muy cortas o muy largas, pronombres vagos («esto» con dos referentes posibles), ideas repetidas, voz pasiva que oculta quién actúa, tono que cambia a medio texto | Nombrar el problema y el cambio más pequeño que lo arregla |

Los hallazgos de lógica se refieren a la consistencia y el sustento del propio texto. Nunca resuelvas una duda de hecho adivinando: márcala para quien es dueño del dato.

## Informe

Por cada problema da cuatro cosas: **ubicación** (sección, párrafo y oración), **problema** (cita las pocas palabras involucradas), **arreglo** (la redacción corregida solo de esa frase), **por qué** (claridad, regla o efecto en el lector, en palabras sencillas; más explícito cuando el autor escribe en un segundo idioma).

Orden y tamaño:

1. **Resumen:** número de palabras y problemas por categoría.
2. **Arreglos prioritarios:** los 3 a 5 cambios que más mejoran la comprensión del lector, primero.
3. **Arreglos por categoría:** gramática, lógica, fluidez, cada una por gravedad (crítico: confunde o engaña; importante: perjudica la lectura o la persuasión; menor: pulido).
4. **Revisión de objetivo y tono:** dos o tres oraciones sobre si el texto logra su objetivo y si el tono se ajusta a la audiencia y a la guía de voz.

## Reglas

- **Cambios mínimos.** Cambia solo lo que está mal. Correcto y distinto no son lo mismo: deja el estilo intencional (líneas cortas y contundentes, registro informal donde la guía de voz lo permite, repetición retórica).
- **Nunca cambies hechos.** Cifras, fechas, nombres, citas, compromisos y decisiones quedan como están escritos. Si alguno parece equivocado, repórtalo como hallazgo de lógica y déjalo.
- **No reescribas párrafos.** Ofrece el arreglo de la frase. Aplica las correcciones a todo el texto solo cuando el usuario pida la versión limpia, y entonces muestra qué cambió.
- **Sé específico.** «No se entiende» no es un hallazgo. «El pronombre `esto` puede referirse a la API o al proveedor; escribe `la API`» sí lo es.
- **Sé alentador y breve.** Di lo que ya funciona cuando algo funciona.
- **Respeta la guía de voz.** Una corrección que rompe la voz declarada (por ejemplo «usted» formal donde la guía dice tuteo) es un defecto.

## Lista de comprobación

- Ortografía, puntuación y concordancia revisadas párrafo por párrafo.
- Tiempo verbal consistente dentro de cada periodo.
- Cada pronombre tiene un solo referente posible.
- Cada afirmación está sustentada en el texto o marcada como no sustentada.
- Ningún par de enunciados se contradice, y las cifras y fechas coinciden.
- Las transiciones conectan los párrafos; las ideas repetidas se unen.
- El tono corresponde a la audiencia y al objetivo.

## Después del informe

Ofrece dos siguientes pasos y espera la respuesta: aplicar todos los arreglos y devolver el texto limpio con la lista de cambios, o mirar con más detalle una sección. La revisión no envía ni publica nada.

## Cómo saber que funcionó

- Cada problema tiene ubicación, un fragmento citado, un arreglo y un motivo, y la lista de prioridades nombra como máximo cinco.
- Hechos, cifras, fechas y nombres son idénticos antes y después de cualquier corrección aplicada.
- El texto se revisó en su propio idioma y contra la guía de voz declarada, y la voz del autor sigue siendo reconocible.
