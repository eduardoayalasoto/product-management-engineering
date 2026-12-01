# Scripts de cadence

Propósito: describir los scripts auxiliares incluidos con `/pm:cadence`. Son Python 3.9+ con la biblioteca estándar, no hacen llamadas de red y nunca escriben archivos.

Úsalo cuando: quieras conteos de una transcripción antes de escribir el análisis de `references/meeting-analysis.md`.

## transcript_stats.py

Calcula estadísticas por hablante a partir de una o más transcripciones.

```
python -I skills/cadence/scripts/transcript_stats.py notes.txt --me Speaker1
python -I skills/cadence/scripts/transcript_stats.py a.vtt b.json --json
python -I skills/cadence/scripts/transcript_stats.py --help
```

| Entrada | Notas |
|---|---|
| Texto plano o Markdown | `Nombre: texto`, `Nombre: 00:01:02 texto`, o una línea de encabezado `Nombre 00:01:02` seguida de texto |
| Archivos de subtítulos | Marcas de tiempo de cada fragmento y etiquetas de voz `<v Nombre>` |
| JSON | Arreglo (o `segments`) de objetos con `speaker`, `text` y `start` opcional |

Salida por hablante: palabras, proporción del total, turnos, turno promedio y más largo, interrupciones (solo con marcas de tiempo), tasa de muletillas por cada 100 palabras, conteo de atenuaciones, tipos de pregunta (abierta, cerrada, dirigida, aclaratoria, constructiva). Aparecen alertas por etiquetas de hablante faltantes, menos de 500 palabras, turnos de más de 200 palabras, tasa de muletillas por encima de 3 por cada 100 y proporción dominante cuando se da `--me`.

Límites: las listas de palabras están en inglés; la tipificación de preguntas y la detección de interrupciones son heurísticas. Lee siempre el contexto citado antes de reportar una alerta.

## Cómo saber que funcionó

- Ejecutar el script con `--help` imprime el uso y termina con código 0.
- En una muestra etiquetada, las proporciones suman cerca de 100 %.
- Cada alerta que reportes en el análisis se contrastó con el texto de la transcripción.
