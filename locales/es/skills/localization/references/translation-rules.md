# Reglas de traducción

Propósito: las reglas que sigue un traductor para que una skill localizada se comporte exactamente como la inglesa, y para que el software aún pueda interpretar lo que debe.
Úsalo cuando: traduzcas archivos, des instrucciones a una persona o a un agente, o revises una traducción.

## Reglas

1. **Traduce el significado, no las palabras.** Prosa natural y profesional en el idioma de destino; dirígete al lector como indique la guía de voz del perfil (por ejemplo el «tú» informal en español). Conserva la estructura, las tablas, las listas, las fórmulas, los números y los ejemplos. No resumas, omitas ni agregues contenido.
2. **Frontmatter.** Conserva `---`, `name:`, `description:`, `---`. Traduce solo la descripción: máximo 1024 caracteres, comillas dobles, sin comillas dobles internas sin escapar (usa comillas tipográficas dentro).
3. **Sección de cierre.** Cada `SKILL.md` y cada referencia termina con el encabezado de cierre de la configuración regional de `meta.json`, seguido de sus puntos verificables. El software lee esos puntos como los criterios de cierre de la skill.
4. **Los enlaces se quedan.** Los comandos `/pm:`, `references/<file>.md`, `assets/<file>.md` y `scripts/<file>` conservan su ortografía exacta: los nombres de archivo nunca se traducen.
5. **Los marcadores de posición se quedan.** `{{PROJECT_NAME}}`, `{{DATE}}` y cualquier otro `{{...}}` se copian exactamente.
6. **Las tablas de registro se interpretan.** Para los registros de riesgos, dependencias, supuestos, cambios, presupuesto, sprint, impedimentos y cola, la fila de encabezado debe usar los nombres listados en los alias de `runtime.json` de la configuración regional. Traduce los valores de estado de forma consistente con `runtime.json` (los estados de cierre y las palabras de sí se leen de ahí). Las letras de las celdas de una matriz RACI (R, A, C, I) se quedan.
7. **Las plantillas que el software lee se quedan literales.** Las etiquetas de campo de las plantillas de informe dentro de bloques de código pueden traducirse solo si ningún script las busca; ante la duda, consérvalas e indícalo en el informe del lote.
8. **Términos.** Usa `glossary.json`. Un término que se queda en inglés se agrega al glosario como tal, una sola vez, para que todos los archivos coincidan. El primer uso de una sigla en inglés que tiene una expansión local lleva la expansión entre paréntesis.
9. **Ejemplos.** Traduce los ejemplos y mantenlos genéricos: sin empresas, personas ni productos reales, sin URL.
10. **Nunca traduzcas** lo que la skill de localización enumera en «Nunca se traduce».

## Errores típicos

| Error | Efecto | Solución |
|---|---|---|
| Un encabezado de registro traducido que no está en los alias | El servidor lee cero filas de ese registro | Usa el alias exacto, o agrega el nombre nuevo a `runtime.json` |
| Un valor de `name:` traducido | La skill deja de cargar con el nombre de su carpeta | Restáuralo |
| Falta la sección de cierre | La skill no tiene criterios de cierre para el orquestador | Agrega el encabezado traducido y los puntos |
| Un comando traducido (un nombre de skill traducido tras `pm:`) | El enlace no apunta a nada | Conserva `/pm:risks` |
| Un marcador de posición modificado | El andamiaje deja texto crudo en los proyectos nuevos | Cópialo de vuelta |

## Cómo saber que funcionó

- `python scripts/i18n.py check <code>` no enumera ningún problema para los archivos traducidos.
- Un lector de la traducción podría seguir cada procedimiento sin abrir el archivo en inglés.
- Las plantillas de registro traducidas se leen con `registry_list` con todas sus filas de ejemplo.
