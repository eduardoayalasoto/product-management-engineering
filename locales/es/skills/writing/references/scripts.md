# Scripts

Propósito: documentar el barrido mecánico de la verificación final. Es Python 3.9+ con biblioteca estándar, no usa red, nunca reescribe el texto y se ejecuta con `python -I scripts/sweep_tells.py --help`. Adaptado de un proyecto con licencia MIT; consulta NOTICE.md.

Úsalo cuando: llegas al paso 2 de las verificaciones finales de `/pm:writing`, el barrido mecánico, con cualquier borrador que vino de un modelo o pasó por uno, o cuando un revisor dice que un texto «suena escrito por una máquina».

## sweep_tells.py

```
python -I scripts/sweep_tells.py FILE
python -I scripts/sweep_tells.py - < draft.txt
python -I scripts/sweep_tells.py FILE --json
```

Cuenta lo que los ojos se pierden:

- rayas largas y puntos y coma;
- vocabulario y frases de repertorio (las listas de `references/tells.md`), el registro de marketing, transiciones de relleno al inicio de una frase;
- líneas de pausa y señalamiento, cierres que repiten o buscan interacción, el contraste «no solo X sino Y»;
- atenuadores de relleno, verbos de atribución de columna de opinión, residuos de chat («excelente pregunta», «espero que esto te ayude»);
- inicios con etiqueta en negritas y signos de exclamación;
- la banda de longitud de frases (la proporción de frases a menos de cinco palabras de la mediana, con el consejo de unir las cortas o variar la longitud cuando es del 70 por ciento o más) y la proporción de frases que abren con un artículo o pronombre demostrativo («El», «Esto», «Eso», «Es», «Tú») (se marca al 40 por ciento).

## Cómo leerlo

- **Marca; nunca reescribe.** Un acierto es una invitación a mirar, no un veredicto. Un solo acierto es evidencia débil; varios en un mismo pasaje son el indicio.
- **Deja una palabra en paz** dentro de una cita, un nombre de producto o un pasaje que discute la palabra.
- **Corrige primero los indicios más fuertes** (`references/tells.md`) y vuelve a ejecutarlo; los conteos que siguen altos tras una reescritura significan que la estructura sigue siendo la del borrador, así que escribe de nuevo desde la lista de hechos en lugar de parchar frases.
- **Ejecútalo después de la auditoría de hechos, no en lugar de ella.** El barrido no ve un número cambiado, una certeza más fuerte ni un sujeto intercambiado.
- También sirve para revisar texto que no escribiste: nunca afirma nada sobre la autoría, y ningún barrido hace que un texto sea indetectable para un detector.

## Cómo saber que funcionó

- `python -I scripts/sweep_tells.py --help` imprime el uso y termina con código 0.
- En un párrafo que contiene «Furthermore», un punto y coma y «delve», la salida lista cada uno bajo su etiqueta; en prosa limpia imprime solo el conteo de palabras y las estadísticas de frases.
- Tras una reescritura, los conteos marcados de rayas, palabras de repertorio y transiciones de relleno son cero o cada acierto es una cita deliberada.
