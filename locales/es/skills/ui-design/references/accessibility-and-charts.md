# Pasada rápida de accesibilidad, higiene de frameworks, cambio de tema y gráficas

Propósito: las verificaciones concretas que corre un revisor sobre contraste, toque, formularios, layout y navegación, el procedimiento de gráficas y sus reglas de accesibilidad, la higiene de clases de frameworks y los cuatro pasos para cambiar el tema de un producto existente.

Úsalo cuando: revisas rápido una pantalla construida antes de la auditoría con puntaje, dibujas una gráfica o una fila de KPI, o llevas un producto con colores fijos en el código a tokens. Los colores y estados están en `references/controls-and-content.md`; la auditoría está en `references/audit-and-hardening.md`.

## Contraste y toque

- Texto 4.5:1, texto grande 3:1; íconos con significado y bordes de controles 3:1; anillos de foco de 2 a 4 px a 3:1 contra su entorno. Mide con `scripts/color.py` (`references/scripts.md`).
- Las barras fijas y las superposiciones nunca ocultan el control enfocado.
- Objetivos: los 44 px del método (el piso de WCAG 2.2 es 24 por 24) con 8 px entre objetivos táctiles.
- Todo arrastre tiene una alternativa de un solo puntero y una de teclado.
- El inicio de sesión permite administradores de contraseñas y pegar.
- Un conteo que cambia se anuncia como una frase completa en una región en vivo cortés («3 artículos en el carrito»), nunca como un número suelto.

## Formularios y retroalimentación

- Todo campo tiene una etiqueta visible; un placeholder no lo es.
- Un error va debajo de su campo, vinculado a él para la tecnología de asistencia; tras un envío fallido, el foco va a un resumen de errores vinculado mientras los errores en línea permanecen.
- Valida al salir del campo, no en cada pulsación; el texto de ayuda explica un campo antes de que se cometa un error; un error nombra la causa y la solución.
- Los formularios de varios pasos muestran el progreso y una forma de volver o salir, y conservan lo capturado para que nadie lo escriba dos veces.
- Autoguarda los formularios largos y restaura los borradores tras una interrupción; el solo lectura se ve distinto del deshabilitado; los borrados masivos se pueden deshacer; cerrar una hoja con cambios sin guardar pregunta primero.
- Los avisos emergentes (toasts) son regiones en vivo corteses y nunca toman el foco.

## Layout y navegación

- Nunca deshabilites el zoom; usa unidades de viewport dinámicas, no 100vh; una sola escala de z-index, nunca un valor enorme arbitrario; texto de cuerpo de 16 px o más en teléfonos; cifras tabulares para datos, precios y temporizadores.
- El elemento de navegación actual está marcado de forma visible (neutral); migas de pan desde tres niveles de profundidad; volver restaura el desplazamiento, los filtros y lo capturado; tras un cambio de ruta, el foco pasa al contenido principal; los elementos destructivos van aparte; un destino no disponible dice por qué en lugar de desaparecer; el onboarding se puede omitir.

## Higiene de frameworks (stacks de clases utilitarias)

- Escribe nombres de clase completos, nunca interpolados (una clase armada a partir de una variable nunca se genera).
- Declara los colores en el tema y úsalos por rol (primary, surface, border), no por valor arbitrario.
- Equilibra los encabezados con la propiedad text-wrap, nunca con un salto de línea puesto a mano.

## Cambiar el tema de un producto existente

1. Audita los valores fijos en el código.
2. Asigna cada uno a un rol semántico: background, surface, foreground, primary, border, ring.
3. Migra en lotes pequeños.
4. Tras cada lote, revisa contraste, estados y ambos temas.

Agrega los tokens que falten en lugar de crear un sistema de temas paralelo.

## Gráficas: el procedimiento

En orden:

1. **Elige primero la forma:** a veces la respuesta es una cifra, no una gráfica.
2. **Asigna el color según su función:** categórico, secuencial, divergente o de estado.
3. **Corre un validador de paleta, nunca lo juzgues a ojo** (separación de luminosidad para personas daltónicas, contraste contra el fondo, desviación de tono de los tintes).
4. **Aplica las especificaciones de marcas:** una serie por gráfica, tres como máximo; líneas de cuadrícula tenues, sin línea del eje y; marcas redondas con la marca superior por encima del máximo; etiquetas del eje x sin rotar; sin suavizado; anota un pico de unas tres veces el cambio habitual; pronósticos con línea discontinua.
5. **Agrega hover por defecto.**
6. **Haz la pasada de accesibilidad:** una alternativa en tabla; sin gráficas de pastel con más de cinco categorías; marcas a 3:1 contra el fondo y etiquetas a 4.5:1; estados vacío, de carga y de error; números según la configuración regional y la granularidad de tiempo rotulada; las tablas ordenables exponen su estado de orden.
7. **Mira el resultado renderizado,** en anchos de teléfono y de escritorio y en cada tema.

Innegociables: tonos categóricos en un orden fijo, nunca en ciclo; un solo eje, nunca dos; el color sigue a la entidad, no a su posición; los colores de estado se reservan para el estado; texto en tokens de texto, nunca en el color de la serie; leyenda para dos o más series; un mismo tema conserva un mismo tono.

## Piso de oficio

- Ilustración real o ninguna; texto de cuerpo y de placeholder a 4.5:1; sobre una superficie de color, tiñe el texto secundario con el tono de la superficie, nunca con gris simple.
- Más espacio encima de un encabezado que debajo.
- Aplica el tema a las superficies propias del navegador: selección de texto, cursor, barras de desplazamiento, anillo de foco, desplazamiento del subrayado.
- Rechaza tarjetas anidadas, etiquetas sobre el título (eyebrow), texto con degradado, un borde lateral de color de más de 1 px en una tarjeta, vidrio decorativo, sparklines que sustituyen contenido, emoji o glifos como íconos, un modal para una tarea que no necesita interrupción ni foco protegido.
- Palabras: un error dice qué falló, por qué cuando se sabe y cómo recuperarse, sin códigos internos como mensaje; una confirmación nombra su acción, nunca Sí, OK o Enviar, y prefiere deshacer donde la recuperación es segura; los estados vacíos distinguen primer uso, sin resultados, filtrado, sin permiso y fallo.
- El onboarding enseña en el punto de uso, deja omitir a quien ya sabe y hace que los estados vacíos enseñen la primera acción; usa una frase en línea en lugar de un tooltip.
- Pantallas de la app: una escala tipográfica fija en lugar de una fluida; transiciones de 150 a 250 ms y sin coreografía al cargar la página; placeholders a tamaño real, no spinners en medio del contenido; superposiciones que escapan del recorte; «si el botón de guardar se ve distinto en dos lugares, uno está mal».

## Cómo saber que funcionó

- Las cifras de contraste de texto, íconos y anillos de foco se midieron, no se juzgaron a ojo.
- Cada gráfica tiene una decisión de forma por escrito, una paleta validada, una alternativa en tabla y un estado de hover.
- Un lote de cambio de tema terminó con una revisión de contraste y estados en cada tema.
