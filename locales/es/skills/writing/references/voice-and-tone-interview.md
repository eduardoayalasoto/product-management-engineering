# Entrevista de voz y tono

Propósito: descubrir, en una conversación corta, cómo debe sonar un proyecto ante tres públicos (el equipo interno, las personas que usan el producto y los interesados) y convertir las respuestas en la guía de voz `.pm/voice.md`.

Úsala cuando: `.pm/voice.md` no existe, cambió el producto o el público, o un mismo texto se corrige una y otra vez por el tono.

## Reglas de base

- Haz un bloque de apertura más tres bloques por público, con cuatro preguntas como máximo cada uno. Un bloque por mensaje. Omite lo que la conversación o los documentos existentes ya responden, y di qué dedujiste.
- Pide ejemplos, no adjetivos. «Cálido» significa cosas distintas; una frase que a la persona le gusta, no.
- Las respuestas desconocidas se quedan como `[pending: confirm with <role>]`. Nunca inventes una voz.
- Pregunta a quien es dueño del público. El dueño del producto responde por la voz del producto; quien escribe a la dirección responde por los interesados.

## Bloque de apertura: idiomas y aprobación

1. ¿Qué idioma y configuración regional lee cada público (por ejemplo `en-US`, `es-MX`, `pt-BR`)? Interno, producto, interesados.
2. ¿Quién aprueba la redacción para cada público, y qué tan rápido tiene que salir un texto?
3. ¿Ya hay un glosario, una guía de estilo o una regla de marca vigente? ¿Dónde está?
4. ¿Qué canales llevan texto hoy (chat, correo, documentos, interfaz, reportes, tickets)?

## Bloque 1: equipo interno

1. ¿Qué debe lograr esta voz (rapidez, confianza, claridad, ánimo)? ¿Quién le habla a quién (líder al equipo, entre pares, equipo al dueño del producto)?
2. Persona gramatical y registro: ¿«nosotros», «yo», «tú» o impersonal? ¿Formal, neutro o informal? ¿Se acepta el humor y dónde no?
3. Ritmo y forma: ¿mensajes cortos o con todo el contexto? ¿Saludo y despedida? ¿Se permiten emoji y formato en el chat y en los documentos?
4. Palabras que se prefieren y que se evitan. ¿Cómo manejas los nombres de personas, equipos y clientes, los números y las siglas? ¿Cómo pides algo y cómo le das malas noticias al equipo?

## Bloque 2: el producto mismo

1. ¿Quién lee el texto del producto (rol, experiencia, nivel de estrés cuando lo lee)? ¿Qué debería sentir después de leer un error o un mensaje de éxito?
2. Persona gramatical y registro: ¿el producto dice «tú», «nosotros» o nada? ¿Formal o cercano? ¿Humor nunca, rara vez, o permitido en lugares de poco riesgo?
3. Ritmo y vocabulario: longitud de las frases en etiquetas, botones, errores y estados vacíos; palabras que el producto usa siempre para sus objetos (el glosario) y palabras que nunca usa; cómo aparecen los números, las fechas, las unidades y las siglas.
4. ¿Cómo da el producto una mala noticia (un guardado fallido, una acción bloqueada), pide algo (un permiso, un dato) y maneja los emoji, los signos de exclamación y el formato? ¿Qué diferencias hay entre la interfaz, las notificaciones, los correos y los textos de ayuda?

## Bloque 3: interesados

1. ¿Quiénes son (patrocinador, dirección, cliente, otros equipos) y qué decisión apoya cada texto?
2. Persona gramatical y registro: ¿«nosotros» para el trabajo de equipo y «yo» para los pedidos personales? ¿Formal, o cálido y profesional? ¿Se acepta el humor?
3. Forma: estructura de un reporte o un correo, longitud, saludo y cierre; cómo tratar los números (solo fechas, o también cifras), los nombres (roles en lugar de personas, nombres de clientes) y las siglas.
4. ¿Cómo das malas noticias (causa antes que impacto, el pedido en las primeras líneas), pides una decisión y escalas? Diferencias por canal: correo, reporte, reunión, chat.

## Muestras

Cierra el último bloque con: «Pega un texto corto que te guste y uno que no (de cualquier autor y tema) y di en una línea por qué». Extrae de ellos el ritmo, la persona, el vocabulario y la calidez. Repite por público si las voces difieren mucho.

## Atiende las contradicciones

| Escuchas | Indaga |
|---|---|
| «Formal» y «como un amigo» | ¿Cuál gana cuando la noticia es mala? Ofrece dos frases de ejemplo |
| «Corto» y «con todo el contexto» | ¿Qué canal recibe qué? Por lo general el chat es corto y los documentos completos |
| «Sin jerga» y una lista de siglas obligatorias | Defínelas en el primer uso, o pásalas al glosario |
| La voz del producto dice «nosotros» pero el producto es automático | ¿Quién es «nosotros»? Prefiere enunciados claros sobre el sistema |
| Una sola voz para todos los públicos | Prueba un texto con cada público; por lo general cambia el registro, no los valores |

## Propón y prueba un borrador

1. Redacta cada sección de la guía a partir de las respuestas, usando las palabras de la propia persona para el vocabulario.
2. Toma dos textos reales por público (uno rutinario y uno difícil, como una mala noticia o un error). Reescribe cada uno con la voz declarada y muestra el antes y el después.
3. Pregunta: «¿Lo enviarías?». Corrige la regla que causó cada «no», no solo la frase.
4. Detente cuando dos reescrituras seguidas pasen sin cambios.

## Escribe las respuestas en la guía

Crea `.pm/voice.md` a partir de `assets/voice-and-tone.md`. Llena todos los campos, conserva de dos a cuatro pares de antes y después por público de la etapa de prueba, y registra la fecha de la entrevista y quién la aprobó. Anota las configuraciones regionales en la clave de perfil `languages` (`/pm:profile-setup`). Luego sigue `references/voice-and-tone-guide.md` para ver cómo se usa la guía.

## Cómo saber que funcionó

- Cada público tiene declarados su configuración regional, persona, registro, calidez, regla de humor, ritmo, lista de vocabulario y reglas para números, nombres, siglas, malas noticias y pedidos.
- Cada sección contiene al menos dos ejemplos de antes y después que el dueño aprobó.
- Ningún campo se llenó solo con un adjetivo; cada uno tiene un ejemplo o una regla que alguien podría comprobar.
