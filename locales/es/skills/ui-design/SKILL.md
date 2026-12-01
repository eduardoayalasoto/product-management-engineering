---
name: ui-design
description: "Úsala cuando se definen, construyen o evalúan las pantallas, maquetas, prototipos o especificaciones de interfaz de un producto: mapear los trabajos del usuario a pantallas, fijar un sistema de diseño (tokens, primitivas), especificar estados y textos, revisar una interfaz construida junto con su dueño, o correr revisiones visuales antes de un lanzamiento. Da al PM las reglas que debe seguir quien construye, lo que una pantalla puede afirmar y un procedimiento de revisión que convierte el gusto en decisiones con evidencia."
---

# Diseño de interfaz

Un PM no dibuja la interfaz, pero decide para qué sirve cada pantalla, qué puede decir y si el resultado es suficientemente bueno para salir. Esta skill reúne las reglas que sigue quien construye pantallas (persona o agente de IA), cómo especificar una pantalla y cómo juzgar el resultado. Leer solo una parte del método deja abiertos errores ya conocidos que se pueden repetir.

## Qué manda, en orden

1. **Las reglas escritas viven con el dueño.** Registra las decisiones de gusto y su precedencia en las notas de diseño del producto. Presenta cada duda visual al dueño como muestras construidas con los tokens reales del producto, una junto a otra, nunca descritas con palabras. `references/review.md` distingue una corrección de una decisión del dueño.
2. **Aplica el método a cada kit y pantalla.** Lee `references/kit-method.md` y `references/controls-and-content.md`. Una maqueta o un prototipo también es de alta fidelidad: compón el kit del producto en lugar de imitarlo, y contrasta una captura de pantalla con el método antes de que el dueño la vea. Un producto se aparta de una regla solo por decisión del dueño, registrada con su razón.
3. **Mantén el kit en tres artefactos y compón cada pantalla a partir de él.** Tokens (todo valor crudo: color, tipografía, espaciado, radio, duración), primitivas construidas solo con tokens, y un README del kit: el documento de diseño propio del producto con su dirección, paleta, tipografía, layout y roles de botón, cada uno con su razón, y cada desvío del método. Si no hay un sistema de diseño dado, inicia el kit en la etapa de diseño, antes de la primera pantalla de la app. Las pantallas componen el kit; una pantalla nunca inventa un estilo.
4. **Acepta sugerencias externas solo a través del kit.** Las guías de estilo, los catálogos y los generadores aconsejan; una sugerencia llega a una pantalla solo como token o primitiva, registrada en el README. Donde una guía externa contradice el método, gana el método. `references/checklists.md` reúne las listas de verificación que funcionan sin instalar nada.

## Antes de cualquier pantalla: el mapa de trabajos

Mapea los trabajos del usuario antes de dibujar una pantalla. Una fila por trabajo: **el trabajo en palabras del usuario → su pantalla → la única pregunta de la pantalla → su acción principal.** Incluye el mapa en la propuesta y en cada brief que agregue pantallas. Una pantalla sin trabajo se elimina; un trabajo sin pantalla es un hueco.

- **Las reglas de datos se quedan fuera del texto.** El brief las enumera (cómo se dividen, muestrean, versionan o bloquean los registros); una pantalla muestra cada una solo como resultado en palabras llanas («12 elementos esperan tu revisión»), nunca la tabla ni el vocabulario propio del método.
- **Al reemplazar una herramienta que el dueño conoce, parte de su estructura.** Generalízala y justifica cada desvío en el README del kit.
- **Datos de ejemplo llenan cada pantalla y cada pestaña.** Muestra los estados vacíos a propósito junto a ellos, de modo que un recorrido por clics nunca encuentre una pantalla vacía.

## Especificar una pantalla (lo que escribe el PM)

| Campo | Contenido |
|---|---|
| Trabajo y una pregunta | Tomados del mapa de trabajos; el bloque más grande responde la pregunta |
| Acción principal | A lo sumo una por grupo de acciones |
| Estados | Cargando, vacío (primer uso, sin resultados, filtrado, sin permiso), error, parcial, éxito, para cada bloque |
| Roles | Qué ve cada rol, incluido nadie con sesión iniciada |
| Texto | Palabras llanas del oficio; cada frase rastreable a datos que la pantalla recibe |
| Anchos y temas | Mínimo en teléfono, escritorio y cada tema que exista |
| Accesibilidad | Orden del teclado, foco, pisos de contraste, cambios anunciados |

## Revisiones por etapa

- **Al final de cada etapa**, mira las pantallas en funcionamiento en anchos de teléfono y de escritorio, y en ambos temas cuando existan dos. Quien construye nunca sustituye esta mirada exploratoria.
- **En ediciones de rutina**, revisa las pantallas renderizadas, los roles y estados afectados, la accesibilidad y cualquier afirmación sobre datos o pagos contra `references/screens.md`.
- **En recorridos nuevos o con cambios importantes y en cambios al kit**, corre el recorrido del recién llegado, la crítica de capturas y la auditoría con puntaje (`references/review.md`, `references/audit-and-hardening.md`). Corrige los hallazgos P0 y P1 antes de la revisión de la etapa y de la vista previa con el dueño. El dueño juzga el aspecto en la vista previa.

## Las preferencias del dueño se escriben, no se suponen

Registra tus propias preferencias permanentes en el README del kit o en tus instrucciones de trabajo, con tus palabras y la fecha. Mientras no lo hagas, una preferencia que menciona un ejemplo es el gusto de una persona, no una regla. Entradas típicas: si el peso (negrita) puede repetir una señal que el color ya da; el radio de esquina de botones frente a etiquetas; la sensación buscada en productos de estado (tranquila y que dé confianza: una pantalla sana lo dice con su propio color y nada dice «presiona» o «cuidado» más fuerte).

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/kit-method.md` | escribes o cambias un kit; temas, la cascada, primitivas, superficies de terceros |
| `references/controls-and-content.md` | color y estado, botones y formularios, texto, layout y teléfono |
| `references/screens.md` | cambias lo que dice una pantalla; antes de un lanzamiento |
| `references/review.md` | el dueño juzga el aspecto; la pasada visual de un lanzamiento |
| `references/checklists.md` | eliges dirección y diseñas pantallas de trabajo, formularios, navegación, gráficas y estados sin herramientas externas |
| `references/audit-and-hardening.md` | la crítica de capturas, la auditoría con puntaje, el endurecimiento y el pulido antes de un lanzamiento |
| `references/design-qa.md` | pasar por la compuerta una pantalla construida antes de darla por terminada: trabajo sin terminar, estados requeridos, verificaciones de accesibilidad medidas y la aprobación |
| `references/design-tokens.md` | derivar rampas de color, tipografía, espaciado y tokens de movimiento a partir de un color de marca, la matemática del contraste y valores responsivos fluidos |
| `references/component-handoff.md` | niveles, nombres, documentación y verificaciones de lanzamiento de componentes; entregar tokens a quienes construyen; versionar cambios |
| `references/usability-and-accessibility-practice.md` | práctica de accesibilidad y ergonomía neutral respecto al dispositivo, y una tarjeta de puntaje de auditoría de 100 puntos |
| `references/qa-token-scripts.md` | correr el lint de terminado, la revisión de la matriz de estados, la auditoría del render, la revisión de contraste o el generador de tokens |
| `references/guidance-sources.md` | guías de estilo, catálogos o herramientas de auditoría externos proponen algo, las fuentes se contradicen, o decides si instalar herramientas de diseño |
| `references/accessibility-and-charts.md` | la pasada rápida de accesibilidad, dibujar una gráfica o una fila de KPI, higiene de clases utilitarias, cambiar el tema de un producto con colores fijos en el código |
| `references/scripts.md` | medir el contraste y la desviación de tono con `scripts/color.py` |

Relacionadas: `/pm:quality-launch` (compuerta de lanzamiento), `/pm:definition` (requisitos que responde una pantalla), `/pm:analytics` (gráficas y métricas que se muestran en pantallas), `/pm:legal-privacy` (qué puede prometer una pantalla sobre los datos).

## Cuando se aprende algo

Registra las lecciones válidas para cualquier producto en la guía compartida del equipo, con fecha y qué pasó, nombradas por tipo de producto. Guarda en el README del kit las lecciones válidas solo para un producto. Respalda una regla con una prueba donde se pueda escribir una: una regla que vive solo en un reporte se pierde antes del siguiente producto.

## Cómo saber que funcionó

- Cada pantalla responde a un trabajo mapeado, y cada valor de estilo crudo proviene de los tokens.
- Las pantallas modificadas pasaron la revisión renderizada en ancho de teléfono y de escritorio; los recorridos nuevos pasaron el recorrido y la crítica sin P0 ni P1 abiertos.
- El dueño aprobó el aspecto a partir de muestras, y cada decisión (incluido un no) tiene su razón registrada.
