# Resumir fuentes: resúmenes individuales, comparaciones y citas

Propósito: digerir papers, artículos y reportes que ya tienes en resúmenes breves y honestos, comparar varias fuentes y listar citas sin inventar detalles.
Úsalo cuando: debas leer más de lo que puedes citar, comparar fuentes en conflicto o armar una lista de referencias. Trabaja solo con documentos proporcionados; encontrar fuentes nuevas es otra tarea, y digerir lo que dijo la gente es `references/research-synthesis.md`.

## 1. Una sola fuente

**Elige la estructura según el tipo de fuente**

| Tipo | Estructura |
|---|---|
| Paper académico | Introducción, métodos, resultados, análisis, discusión |
| Artículo web | Afirmación, evidencia, implicación |
| Reporte técnico o de la industria | Resumen, alcance, datos clave, método, recomendaciones, relevancia para ti |
| Documentación | Resumen de referencia: propósito, objetos clave, restricciones, ejemplos |

**Formato del resumen:** título, autores, fecha, tipo de fuente; tesis clave (una o dos oraciones); hallazgos clave (cada uno con su evidencia y dónde está en la fuente: sección, página o cita); método (datos, muestra, enfoque); limitaciones; conclusiones accionables; citas notables con su ubicación.

**Nunca inventes.** Un autor, fecha o tamaño de muestra faltante se escribe como "no indicado". Cada hallazgo cita una ubicación. Las fuentes sin fecha pierden puntos de credibilidad y se marcan.

## 2. Califica la fuente

| Dimensión | Alta | Media | Baja |
|---|---|---|---|
| Credibilidad | Revisada por pares o autor reconocido | Medio de buena reputación, autor conocido | Autor desconocido, sin revisión |
| Evidencia | Muestra grande, método riguroso | Datos moderados, enfoque sólido | Anécdota, opinión |
| Vigencia | Dentro de 2 años | 2-5 años | Más de 5 años; puede estar obsoleta en un campo que cambia rápido |
| Objetividad | Sin conflictos, equilibrada | Afiliaciones menores declaradas | Financiada por una parte interesada, parcial |

Cuatro altas: cita con confianza. Dos o más medias: cita con salvedades. Dos o más bajas: verifica de forma independiente antes de citar.

**Señales de calidad por tipo.** Papers: una publicación revisada, método reproducible, tamaños del efecto e intervalos, limitaciones declaradas, conflictos declarados. Artículos: un autor con experiencia, fuentes verificables, varias perspectivas, una fecha clara. Reportes: un método de datos claro, muestra declarada, editor reconocido. **Señales de alerta:** sin sección de método; afirmaciones sin datos; financiamiento de alguien que gana con el resultado; un "reporte" que en realidad es publicidad de un producto; una sola muestra pequeña y no representativa; conclusiones que van mucho más allá de los datos; titular sensacionalista frente a un texto mesurado; patrocinio no declarado.

## 3. Compara de dos a cinco fuentes

Arma una sola tabla: tesis central, método, hallazgo clave, muestra o alcance, credibilidad, vigencia, una columna por fuente.

Luego sintetiza: dónde las fuentes **coinciden** (señal más fuerte), dónde **discrepan** (nombra la evidencia más fuerte de cada lado; investiga), qué **ninguna** aborda y el peso de la evidencia. Formato del resumen: hallazgos de consenso, puntos en disputa, brechas, recomendación. Una comparación necesita al menos dos fuentes; con una sola, pide otra.

Para cinco o más fuentes escribe una revisión temática: una sección por tema con las fuentes que lo abordan, en qué coinciden, dónde difieren y qué tan sólida es la evidencia; u organiza por periodo (para mostrar el cambio) o por método (para papers de método). Verifica que cada fuente haya caído en un tema, que las brechas y contradicciones sean visibles y que se resuma el estado del conocimiento con las siguientes preguntas.

## 4. Citas

Ejecuta `scripts/extract_citations.py` (`references/scripts.md`) sobre el texto para listar identificadores, direcciones web, menciones de autor-año y entradas numeradas. Luego:

1. Revisa la lista contra el documento y agrega lo que los patrones no detectaron.
2. Marca las entradas incompletas (falta el año, el autor o el título); nunca completes los vacíos de memoria.
3. Clasifica cada una como primaria (datos o investigación originales), secundaria (revisiones, análisis, comentarios) o terciaria (libros de texto, enciclopedias).
4. Da formato en el estilo que espera la audiencia.

| Contexto | Estilo |
|---|---|
| Negocios, ciencias sociales, reportes internos | Estilo autor-fecha (por defecto) |
| Ingeniería y computación | Estilo numerado |
| Humanidades | Notas y bibliografía o estilo autor-página |
| Académico general (Reino Unido) | Variante autor-fecha |

Patrón para autor-fecha: Autor, A., y Autor, B. (año). Título del artículo. Publicación periódica, volumen(número), páginas. En el texto: (Autor y Autor, año) o (Autor et al., año) para tres o más.

## 5. Revisa antes de entregar

1. Cada hallazgo cita una ubicación en la fuente.
2. El número de citas de tu lista es igual al total del extractor, o la diferencia está explicada.
3. Cada fuente tiene la calificación de cuatro dimensiones y las fuentes débiles están marcadas.
4. Una comparación tiene una fila por dimensión y una columna por fuente.
5. No se inventó nada; los metadatos faltantes dicen "no indicado".

## Cómo saber que funcionó

- Cada resumen cita en qué parte de la fuente se originó cada hallazgo, y dice "no indicado" donde faltan datos.
- Cada fuente lleva una calificación y las fuentes débiles se marcan, no se usan en silencio.
- Las comparaciones muestran por separado coincidencias, discrepancias y brechas.
