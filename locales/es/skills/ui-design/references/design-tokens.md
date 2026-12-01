# Tokens de diseño: escalas, matemática de accesibilidad y valores responsivos

Propósito: derivar un conjunto inicial coherente de tokens (rampas de color, tipografía, espaciado, radio, sombra, movimiento, breakpoints) y revisar su contraste, para que las pantallas tomen sus valores de una sola fuente.
Úsalo cuando: arrancas un kit a partir de un color de marca, extiendes una rampa o defines tipografía y espaciado fluidos. Cómo se estructura, se tematiza y se encadena en cascada un kit está en `references/kit-method.md`; los nombres de componentes y la entrega están en `references/component-handoff.md`.

## 1. Rampas de color

Construye diez pasos por tono: 50, 100, 200, 300, 400, **500 (el color de marca)**, 600, 700, 800, 900. Los pasos más claros mezclan la base hacia el blanco, los más oscuros hacia el negro (aproximadamente 92 %, 82 %, 64 %, 46 %, 24 % de blanco para 50-400; aproximadamente 14 %, 30 %, 46 %, 62 % de negro para 600-900), y después ajusta a ojo: una rampa mecánica es un borrador.

| Rango de pasos | Uso típico |
|---|---|
| 50-100 | Fondos sutiles y claros |
| 200 | Hover sobre superficies claras |
| 300 | Bordes |
| 400 | Deshabilitado |
| 500 | Base |
| 600-700 | Hover y presionado sobre la base |
| 800-900 | Texto y encabezados |

Define también: una rampa neutral teñida con el tono de la marca (poca saturación) para texto, bordes y superficies; cuatro tonos de estado (éxito, advertencia, peligro, información), cada uno con un color de texto que pase sobre él; y un conjunto de superficies (página, tarjeta, elevada, superposición). Nunca codifiques el significado solo con el tono.

**Regla de contraste.** Razón de contraste = (L1 + 0.05) / (L2 + 0.05), donde L es la luminancia relativa del color más claro (L1) y del más oscuro (L2); luminancia = 0.2126 R + 0.7152 G + 0.0722 B después de convertir cada canal sRGB a luz lineal. Mínimos: texto normal 4.5:1; texto grande 3:1 (24 px, o 18.66 px en negrita); gráficos con significado y bordes de controles 3:1; el nivel mejorado, más estricto, es 7:1 y 4.5:1. Para cada paso registra el mejor entre texto blanco o casi negro y su razón; un paso donde ninguno llega a 4.5:1 no puede llevar texto. Emparejamiento aproximado: pasos de texto 700 y más oscuros sobre fondos 50-100, 800 o más oscuro sobre 200, blanco o el paso más claro sobre 500 y más oscuros (verifica, porque un color de marca claro falla con texto blanco).

## 2. Tipografía, espaciado, forma, profundidad, movimiento

- **Escala tipográfica:** base de 16 px con una razón entre 1.125 y 1.333 (1.25 es una elección común): xs alrededor de 10, sm 13, base 16, lg 20, xl 25, 2xl 31, 3xl 39, 4xl 49, 5xl 61. Define pesos (400, 500, 700) e interlineados (tight 1.2 para encabezados, normal 1.5 para el cuerpo, relaxed 1.7). Usa estilos de texto con nombre, no tamaños crudos. El texto debe seguir funcionando cuando las personas lo amplían a varias veces la base.
- **Espaciado:** medio paso de 4 px sobre una cuadrícula de 8 px (4, 8, 12, 16, 24, 32, 48, 64...); nombra pasos semánticos (xs a 3xl) encima. Una cuadrícula fija mantiene el ritmo y acelera la revisión.
- **Radio:** una escala corta (none, small, medium, large, full) que coincida con el carácter: más cerrada para productos formales, más redondeada para los amigables.
- **Sombra:** tres niveles (small, medium, large) con un negro suave de baja opacidad; mantente dentro de una sola dirección de luz.
- **Movimiento:** duraciones de alrededor de 120, 200 y 320 ms y una sola curva de aceleración; respeta la configuración de movimiento reducido de la persona usuaria.
- **Capas:** base, sticky, overlay, modal, toast con números fijos para que nada necesite valores de apilamiento arbitrarios.

## 3. Nombres y formato

Nombra los tokens por category-property-variant-state (`color-brand-500`, `color-brand-500-hover`, `space-4`, `radius-md`). Exporta la misma fuente como JSON (herramientas), propiedades personalizadas de CSS (cualquier proyecto) y variables SCSS (proyectos con preprocesador). `scripts/design_tokens.py` imprime un conjunto inicial en las cuatro formas (`references/qa-token-scripts.md`).

## 4. Valores responsivos

**Breakpoints (mobile first):** alrededor de 480, 768, 1024, 1280 px, con el estilo base diseñado para el teléfono más angosto. Revisa 320, alrededor de 375 y 414, 768, 1024, 1280 y un ancho de escritorio grande, y teléfono y tableta en ambas orientaciones.

**Tipografía fluida:** `font-size: clamp(min, preferred, max)` donde preferred = base + factor de escala x ancho del viewport, y factor de escala = (max - min) / (viewport máximo - viewport mínimo) x 100. Ejemplo resuelto: 16 px en un viewport de 320 px a 24 px en 1200 px da aproximadamente `clamp(1rem, 0.5rem + 2vw, 1.5rem)`. Encabezados típicos: h1 de 32 a 64 px, h2 de 28 a 48, h3 de 24 a 36, h4 de 20 a 28, cuerpo de 16 a 18, small fijo en 14.

**Espaciado fluido:** la misma idea de clamp; por ejemplo, una separación de tarjetas de 12 px en teléfonos, 16 en tabletas y 16 en escritorio, y una separación de secciones de 48, 80 y 120 px.

**Layout:** una cuadrícula de 12 columnas con separaciones de 16 a 32 px; cuadrículas auto-fit con un ancho mínimo de tarjeta para listas de elementos similares; consultas de contenedor cuando el layout de un componente depende de su contenedor y no de la pantalla. Las unidades de viewport dinámicas consideran las barras del navegador del teléfono.

## 5. Verificaciones

- Cada paso de color con texto encima tiene su razón de contraste registrada.
- Sin valores crudos en los componentes; todo viene de los tokens.
- El tema oscuro (si existe) tiene sus propias verificaciones de rampa; no lo inviertas de forma mecánica.

## Cómo saber que funcionó

- Cada token tiene un nombre, un valor y, en los colores, un contraste registrado contra el texto que se coloca encima.
- La tipografía y el espaciado fluidos muestran su mínimo, máximo y rango de viewport, y se vieron en los anchos más angosto y más amplio.
- Los componentes no contienen valores crudos de color, tamaño ni tiempo.
