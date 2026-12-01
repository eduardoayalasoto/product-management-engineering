# Componentes de documentación reutilizables

Una guía rápida y neutral de los bloques de construcción que necesita una página de documentación: navegación, avisos destacados, secciones plegables, etiquetas de estado, consultas dinámicas incrustadas, reutilización de contenido, código, anclas y listas de actividad. Cada uno se presenta con su propósito, una alternativa en Markdown simple y la función de la herramienta que debes buscar.

Úsalo cuando: diseñas una plantilla de página, la página de inicio de un espacio o una página central (hub), o debes decidir qué bloque encaja con una necesidad. Las estructuras de página están en `references/templates-library.md`.

## Navegación y estructura

| Componente | Propósito | Alternativa en Markdown | Consejos |
|---|---|---|---|
| Tabla de contenido | Esquema con enlaces a partir de los encabezados | Una lista «Contenido» con anclas | Limítala a tres niveles de encabezado; agrégala cuando la página tenga cuatro o más secciones |
| Lista de páginas hijas | Lista las páginas que cuelgan de esta | Una tabla índice con enlace y responsable | Un nivel para páginas centrales limpias; ordena por título o fecha de modificación |
| Incrustar una página | Muestra otra página dentro de esta | Enlace, con un resumen de una línea | Las ediciones en el origen se ven en todos lados; úsalo para encabezados, pies de página y avisos legales |
| Bloque de metadatos de página | Datos clave-valor (responsable, estado, versión, fecha) | Front matter o una tabla de dos columnas | Usa claves idénticas en todas las páginas de un tipo |
| Reporte de metadatos | Una tabla reunida a partir de los bloques de metadatos de las páginas hijas | Una tabla índice generada | Convierte páginas comunes en dashboards |

## Avisos y diseño

| Componente | Significado | Alternativa |
|---|---|---|
| Panel de información | Contexto útil | `> **Nota:**` |
| Panel de advertencia | Salvedad, obsolescencia, cambio que rompe compatibilidad | `> **Advertencia:**` |
| Panel de recordatorio | Acción o cosa que vigilar | `> **Recordatorio:**` |
| Panel de consejo | Enfoque recomendado | `> **Consejo:**` |
| Sección plegable | Detalle largo u opcional | `<details>` o un apéndice «Detalles» |
| Etiqueta de estado | Una palabra de estado con color | `**Estado: En revisión**` |
| Dos columnas / tarjetas | Contenido principal más datos laterales; tarjetas de resumen | Una tabla de dos columnas |
| Lista de tareas | Acciones con responsables | `- [ ] acción, responsable, fecha límite` |
| Fecha y mención | Una fecha real y una persona real | Fecha ISO y nombre de un rol |

Usa cada aviso para un solo significado en todas las páginas. Estandariza las palabras de estado (por ejemplo por hacer, en curso, terminado; o borrador, en revisión, aprobado, obsoleto) y los colores (verde terminado, amarillo en curso, rojo bloqueado).

## Contenido dinámico

| Componente | Propósito | Alternativa |
|---|---|---|
| Consulta de elementos | Muestra los elementos que coinciden con un filtro (`references/filter-examples.md`) con las columnas elegidas | Una tabla generada en la página, con el filtro escrito debajo |
| Gráfica de elementos | Circular, de barras o de tendencia a partir de un filtro | Una tabla pequeña de conteos |
| Vista de roadmap | Línea de tiempo de épicas | Una lista con fechas (`/pm:strategy`) |
| Gráfica desde una tabla | Circular, de barras, de líneas, de áreas, de dispersión, series de tiempo | Solo la tabla |
| Actualizado recientemente | Últimos cambios en el espacio | Columna «Última revisión» en el índice |
| Contenido por etiqueta | Lista las páginas con una etiqueta | Una tabla índice que mantiene el responsable de la página |

Elige las columnas con intención: clave, título, estado y responsable suelen bastar.

## Reutilización

| Componente | Propósito | Regla |
|---|---|---|
| Extracto marcado | Define un bloque canónico (descripción, datos del equipo, definiciones) | Una página de origen por bloque |
| Inclusión de extracto | Muestra ese bloque en otro lugar | Enlaza de vuelta al origen |
| Variables | Marcadores de posición en una plantilla (nombre del proyecto, autor, fecha, estado, versión, responsable, revisores) | Nombres descriptivos, valores por defecto con sentido, agrupadas |

## Código y anclas

| Componente | Propósito | Consejos |
|---|---|---|
| Bloque de código | Código resaltado, comandos, configuración | Indica el lenguaje; nunca pongas secretos en él |
| Ancla | Punto de salto con nombre dentro de una página larga | Combínala con la lista de contenido |

## Guía de selección

| Necesidad | Usa |
|---|---|
| Navegación de la página | Tabla de contenido |
| Listar páginas hijas | Lista de páginas hijas |
| Reutilizar contenido | Incrustar una página o un extracto |
| Seguir el estado | Etiqueta de estado más bloque de metadatos |
| Dashboard de proyecto | Reporte de metadatos |
| Ocultar detalle opcional | Sección plegable |
| Mostrar datos del tracker | Consulta de elementos |
| Visualizar datos | Gráfica |
| Documentar código | Bloque de código |
| Avisos importantes | Información, advertencia, recordatorio, consejo |

## Precaución sobre el formato

Las herramientas difieren en el formato de cuerpo que aceptan cuando una página se crea mediante programación; algunas rechazan el marcado informal y exigen su propio formato estructurado. Revisa el formato que acepta la herramienta de destino antes de generar los cuerpos (`adapters/generic-docs.md`). El Markdown simple con las alternativas anteriores siempre es válido en una configuración basada en archivos.

## Cómo saber que funcionó

- Una página construida solo con componentes de este archivo se muestra en Markdown simple sin perder nada salvo las actualizaciones dinámicas.
- Todas las plantillas usan el mismo vocabulario de avisos y de estados.
- Cualquier consulta incrustada indica su filtro junto al resultado, para que un lector pueda volver a ejecutarla.
