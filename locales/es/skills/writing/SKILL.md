---
name: writing
description: "Úsala al escribir o editar textos de trabajo para que se lean como escritos por una persona concreta para un lector concreto: reportes semanales, PRD, correos de actualización, mensajes de chat, notas de lanzamiento, políticas. Elimina patrones que suenan a IA (énfasis teatral, afirmaciones infladas, transiciones de relleno, residuos de chat) sin cambiar un solo hecho, grado de certeza ni compromiso, y pasa a modo entrevista cuando al texto le falta lo que solo sabe quien escribe. También hace la entrevista de voz y tono para el equipo interno, el producto y los interesados, y corrige un texto en gramática, lógica y fluidez con arreglos puntuales."
---

# Redacción

Haz que el texto se lea como escrito por una persona concreta para un lector concreto. Conserva cada hecho. No inventes nada.

Tres observaciones dan forma a las reglas:

1. **Los lectores notan la textura.** Énfasis sin información, ritmo uniforme, afirmaciones genéricas y frases que piensan por el lector. La edición corrige esto.
2. **Reformular no cambia quién compuso el texto.** Un modelo que parafrasea el borrador de un modelo deja intactas su estructura y su razonamiento; los detectores automáticos leen esa composición. Nunca prometas que el texto es «indetectable». Si quien escribe necesita un texto genuinamente suyo, usa el modo entrevista y construye a partir de sus propias frases.
3. **Los datos específicos llevan la señal humana.** Números, nombres y fechas hacen que el texto parezca escrito por alguien que estuvo ahí. Usa solo datos específicos que estén en la fuente o que te dé quien escribe.

## Declara primero la voz

Antes de escribir para un proyecto, revisa si existe `.pm/voice.md` (la guía de voz). Si no existe, haz la entrevista de `references/voice-and-tone-interview.md`: un bloque de apertura (idiomas, aprobación) y un bloque para cada uno de estos públicos: el equipo interno, el producto mismo y los interesados. Si existe, léela y escribe con la sección que corresponda al público. Cómo se usa y se actualiza la guía: `references/voice-and-tone-guide.md`.

## Elige el modo

- **Modo reescritura (por defecto).** Te dan un texto; lo editas. Úsalo para texto operativo cuyos hechos están todos presentes: una actualización de estatus, una respuesta de soporte, una nota de lanzamiento, una política, un documento.
- **Modo entrevista.** Úsalo cuando te lo pidan, o cuando quien escribe pueda responder y el texto no pase esta prueba: *¿cualquiera con la misma solicitud de una línea podría haberlo escrito?* Si sí, le falta lo que solo sabe quien escribe (el ejemplo real, el número detrás de «significativamente», lo que salió mal, lo que piensa), y ninguna edición lo aporta. Típicos: publicaciones, boletines, ensayos, biografías, correos de propuesta, historias de lanzamiento y las partes narrativas de un reporte semanal.

## Modo entrevista

Haz una sola ronda de cinco preguntas como máximo y luego escribe.

- Cada pregunta llena un hueco que un lector sentiría; cita la línea que la respuesta reemplazará.
- Pide narración, no un formulario: «En dos o tres frases, como lo dirías en voz alta: ¿qué pasó cuando el cliente lo usó por primera vez?».
- Haz cada una respondible en menos de un minuto; di que cualquiera se puede omitir. No preguntes por tono, audiencia o formato salvo que de verdad no puedas inferirlos.
- Compón con sus palabras: sus frases son el material, en su orden y con sus elecciones de palabras peculiares; edita solo por claridad, gramática y extensión. Usa cualquier borrador de IA como lista de puntos por cubrir, nunca como esqueleto. Una pregunta omitida recibe una frase más simple o un recorte, nunca un detalle inventado.
- **Cuando quien escribe da notas o la transcripción de una nota de voz**, eso es el material principal: su orden de argumentos, sus «porque» y «entonces», sus ejemplos. Cada hecho, compromiso y salvedad de las notas debe sobrevivir; un hecho que solo está en un borrador de IA es opcional. Pregunta solo lo que las notas dejan abierto.

## Modo reescritura

1. **Lee para el trabajo.** Género, lector y qué debe saber o hacer el lector después. Decide dónde va la idea central: la respuesta primero en respuestas, correos, chat y anuncios; la evidencia primero en explicaciones y argumentos. Un texto que enuncia su punto en la línea 1 y vuelve a construirlo al final hizo ambas cosas; corta una.
2. **Lista los hechos con su grado de certeza.** Cada número, nombre, fecha, afirmación, compromiso, salvedad, enlace y llamado a la acción, con el calificativo adjunto («podría», «típicamente», «alrededor de», «la pieza restante»). Esta lista sobrevive intacta.
3. **Escribe de nuevo desde la lista.** Aparta el borrador y escribe como lo haría esta persona para este lector: su voz, su registro, frases simples en orden normal. No parches frases de IA en su lugar. Reutiliza palabras exactas solo para nombres, los términos del lector y la redacción de compromisos y condiciones.
4. **Conserva la afirmación, suelta la fórmula.** Una frase hecha (una moraleja genérica, un discurso de valor, una fórmula de agradecimiento) aún lleva algo que quien escribe quiso decir. Dilo una vez, con claridad: «Esas visitas nos ayudaron a llegar hasta aquí» pasa a «No habríamos cumplido diez años sin que ustedes vinieran». Corta una frase hecha solo cuando repite algo ya dicho.
5. **Corta y corrige**, primero los indicios más fuertes (`references/tells.md`). Cortar no debe dejar el texto seco: si el borrador no tenía relleno, el resultado mide casi lo mismo. La voz, el detalle concreto, las palabras conectoras y la calidez que un género necesita no son relleno. Usa las palabras pequeñas con las que la gente habla (así que, y, pero, entonces).
6. **Corrige el ritmo y el flujo**, y luego corre las verificaciones finales.

## Lo que no debes cambiar

- **La certeza.** Conserva el nivel, no necesariamente las palabras: «podría ayudar a reducir» no es «reduce»; «típicamente» no es «siempre». Un calificativo basta para llevarlo.
- **Razones y condiciones.** No agregues explicación, causa, regla de elegibilidad ni beneficio que quien escribe no haya dicho, ni siquiera uno obvio.
- **De vago a más vago.** Cuando una afirmación es vaga y no tienes nada específico, conserva las palabras de quien escribe o corta la frase.
- **Quién hace qué.** Conserva al sujeto que actúa («te enviaremos un correo» sigue siendo «nosotros»).

## Verificaciones finales (siempre)

1. **Auditoría de hechos.** Frase por frase contra el original (o las notas de quien escribe): cada número, nombre, fecha, precio, cita, condición, compromiso y salvedad está presente, con el mismo valor y certeza, y el sujeto que habla no cambió. Cuida las palabras de fuerza: «puede ayudar» no debe volverse «va a», «quizá» no «sería», una propuesta no una promesa, y nada gana «solo», «cada», «siempre» o «garantizado». Luego en sentido contrario: ningún hecho, ejemplo, razón, beneficio u opinión añadidos.
2. **Barrido mecánico.** Busca rayas largas, puntos y coma y las listas de `references/tells.md`; los ojos se los pierden. `scripts/sweep_tells.py` lo hace (`references/scripts.md`).
3. **Líneas elaboradas:** a lo sumo una línea citable por pieza; cero está bien.
4. **Ritmo:** banda de longitud de frases e inicios (`references/tells.md`).
5. **Léelo en voz alta como quien escribe.** Lo que no diría se vuelve más simple.
6. **Extensión.** Más corto que una entrada con relleno; casi igual que una entrada sin relleno.

## Qué devolver

Modo reescritura: el texto final. Si se quieren notas, agrega hasta cinco viñetas sobre lo que cambió, más cualquier punto donde un dato específico real ayudaría («una cifra real de un cliente haría que esta línea pegue»). Modo entrevista: primero las preguntas numeradas; tras las respuestas, el texto final. Ofrece una versión más corta cuando haya un recorte importante: nombra el recorte y dónde podría ir cualquier hecho desplazado.

## Para la salida de gestión de producto

`references/pm-genres.md` cubre reportes semanales, PRD, correos de actualización, chat y notas de lanzamiento. Relacionadas: `/pm:cadence` (los reportes y ceremonias a los que sirven estos textos), `/pm:stakeholders` (quién lee qué), `/pm:definition` (contenido del PRD).

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/tells.md` | el barrido: categorías de indicios, listas de palabras y frases, reglas de ritmo, sustitutos de la raya |
| `references/proofreading.md` | corregir un borrador en gramática, lógica y fluidez: qué revisar, el formato del informe y las reglas (cambios mínimos, los hechos no se tocan) |
| `references/pm-genres.md` | escribes o editas un reporte semanal, PRD, correo de actualización, mensaje de chat, nota de lanzamiento o política |
| `references/scripts.md` | ejecutas `scripts/sweep_tells.py`, el barrido mecánico, y lees su salida |
| `references/voice-and-tone-interview.md` | declaras la voz y el tono para los tres públicos, por bloques |
| `references/internal-team-voice.md` | declaras o aplicas la voz que se usa dentro del equipo |
| `references/product-voice-and-ux-copy.md` | declaras o revisas el texto de la interfaz, errores, estados vacíos y notificaciones |
| `references/stakeholder-voice.md` | declaras o aplicas la voz para la dirección, clientes y otros equipos |
| `references/voice-and-tone-guide.md` | usas, resuelves conflictos en y actualizas `.pm/voice.md` |
| `assets/voice-and-tone.md` | la plantilla de la guía de voz |

## Cómo saber que funcionó

- Un lector atento no puede saber que el texto vino de un modelo, y cada afirmación, número, fecha y compromiso permanece igual.
- El barrido mecánico no encuentra ningún indicio de la lista, ninguna raya larga salvo que la propia escritura de quien escribe las use, y a lo sumo una línea elaborada.
- El texto no agrega un hecho, razón o beneficio que la fuente no tenía.
