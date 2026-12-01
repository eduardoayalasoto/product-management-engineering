# Analizar reuniones: de transcripciones a retroalimentación respaldada con evidencia

Propósito: convertir una o muchas transcripciones de reuniones en retroalimentación medida y citada sobre cómo se conducen las reuniones y cómo se comunica una persona en ellas, para poder cambiar hábitos.

Úsalo cuando: alguien pregunte "¿cómo me ven en las reuniones?", revises la efectividad de las reuniones en un periodo, o un facilitador quiera retroalimentación. Para minutas, decisiones y acciones de una sola reunión usa `references/summarize-meeting.md`; este archivo trata de patrones, no de resultados.

## Paso 1: Inventario y confirmación del alcance

Reúne todas las transcripciones (texto plano, notas, archivos de subtítulos, JSON exportado, exportaciones de documentos). Para cada una registra: archivo, fecha (del nombre o del contenido), duración (de las marcas de tiempo), número de participantes, número de palabras. Imprime el inventario como tabla y deja que el usuario confirme el alcance antes de un análisis pesado.

Identifica a la persona analizada. Si no está claro, pregunta; no adivines. Usa roles en la salida salvo que el usuario necesite nombres.

## Paso 2: Normaliza

Convierte cada formato a una sola estructura: `speaker`, `timestamp (seconds or empty)`, `text`.

| Formato | Tratamiento |
|---|---|
| Archivos de subtítulos | Tiempos de cada fragmento más texto; el hablante puede ir en línea o como prefijo |
| Texto plano o Markdown | Quita el formato; lee los prefijos `Nombre:` o `[Nombre]` |
| Exportaciones de documentos | Extrae el texto y luego trátalo como texto plano |
| JSON | Arreglo de objetos con campos de hablante y texto |

Sin marcas de tiempo: omite las métricas de tiempo (ritmo, pausas, interrupciones) y conserva las métricas de texto. Sin etiquetas de hablante: dilo desde el principio, ejecuta solo métricas de texto de toda la transcripción y sugiere volver a exportar con identificación de hablantes. `scripts/transcript_stats.py` hace el análisis sintáctico y los conteos (ver `references/scripts.md`).

## Paso 3: Ejecuta los módulos que apliquen

Los módulos son independientes. Omite aquellos que los datos no puedan sustentar. Las señales, umbrales y referencias de cada módulo están en `references/meeting-quality-signals.md`.

1. **Dinámica de participación:** proporción de palabras, turnos, duración de los turnos, monólogo más largo, interrupciones.
2. **Franqueza y conflicto:** atenuaciones, patrones de evasión, con severidad y una reescritura más directa.
3. **Hábitos verbales:** muletillas por cada 100 palabras, con picos según la situación.
4. **Preguntas y escucha:** mezcla de tipos de pregunta e indicadores de escucha.
5. **Facilitación y decisiones:** solo cuando la persona organizó la reunión.
6. **Energía y sentimiento:** el arco del lenguaje de la persona a lo largo de la reunión.
7. **Efectividad de la reunión:** propósito declarado, decisiones explícitas, responsables y fechas asignados, tiempo dentro del tema.

## Paso 4: Pondera según el contexto antes de juzgar

- El rol importa. Un facilitador debería hablar menos que quien presenta. El mismo tiempo de habla no es la meta.
- El tipo de reunión importa. Las atenuaciones son débiles en reuniones de decisión y están bien en una lluvia de ideas.
- La duración importa. Omite el análisis de muletillas y de conflicto en reuniones de menos de unos 20 minutos; pon salvedades a todo lo de menos de 5 minutos o 500 palabras.
- El idioma importa. Las listas de palabras son específicas de cada idioma; para otro idioma apóyate en métricas estructurales (proporciones, turnos, conteo de preguntas) y dilo.
- Una reunión es una instantánea. Exige tres o más reuniones antes de dar coaching sobre tendencias; con una sola, reporta los hallazgos solo de esa reunión.

## Paso 5: Escribe el reporte

Omite cualquier sección sin datos suficientes.

```
# Reporte de conclusiones de reuniones
Periodo · reuniones analizadas · total de palabras · proporción promedio de habla de la persona

## Los 3 hallazgos principales
Ordenados por impacto: 2-3 oraciones cada uno más una cita con su marca de tiempo.

## Análisis detallado
Dinámica de participación · Franqueza y conflicto · Hábitos verbales (solo si superan
el umbral) · Preguntas y escucha · Facilitación (si aplica) · Energía

## Fortalezas
Tres cosas específicas bien hechas, cada una con evidencia.

## Oportunidades de crecimiento
Tres, ordenadas: qué cambiar, por qué importa, una acción de "prueba esto la próxima vez".

## Comparación con el periodo anterior
Solo si existe un análisis previo: cambio en cada métrica clave.
```

Reglas: cada afirmación lleva una cita o un número; los conteos en bruto siempre vienen con una referencia ("47 muletillas" solo desmoraliza y no significa nada); las fortalezas van antes que las áreas de crecimiento.

## Paso 6: Ofrece seguimientos, no los hagas sin que te lo pidan

- Análisis a fondo de una reunión o de un patrón.
- Una hoja de referencia de una página con los tres hábitos por cambiar.
- Guardar las métricas actuales como línea base para el siguiente periodo.
- Exportar como Markdown o JSON para una conversación de revisión.

La retroalimentación sobre personas es delicada: compártela solo con la persona a quien concierne, salvo que ella diga otra cosa.

## Antipatrones

| Antipatrón | Por qué falla | En su lugar |
|---|---|---|
| Analizar sin etiquetas de hablante | Las métricas por persona son imposibles | Pide volver a exportar |
| Todos los módulos en un stand-up de cinco minutos | Excesivo, ruidoso | Omite módulos automáticamente según la duración |
| Conteos sin contexto | Desmoralizan, no son accionables | Referencia y trayectoria |
| Una reunión como veredicto | Instantánea, no patrón | Tres o más reuniones |
| Marcar cada atenuación | "Creo que" está bien en la ideación | Separa por tipo de reunión |

## Cómo saber que funcionó

- Cada hallazgo tiene una cita o un número, con marca de tiempo cuando está disponible.
- Ninguna métrica aparece sin su referencia o su salvedad.
- Las afirmaciones de tendencia se apoyan en tres o más reuniones.
- El reporte nombra el rol y el tipo de reunión antes de juzgar la proporción de habla o las atenuaciones.
