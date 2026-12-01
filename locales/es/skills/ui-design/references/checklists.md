# Listas de verificación de diseño que funcionan sin herramientas externas

Listas destiladas para dirección, pantallas de trabajo, formularios y navegación, gráficas, auditoría, endurecimiento y pulido. Las guías de estilo y los generadores externos son asesores opcionales; donde uno contradice el método, gana el método, y una sugerencia entra a un producto solo como token o primitiva en el kit.
Úsalo al elegir un aspecto, al diseñar pantallas donde la gente trabaja o al correr la auditoría antes de un lanzamiento.

## Dirección (aún no hay aspecto, o el aspecto es el problema)

- Nombra el tema, la audiencia y el único trabajo del diseño. Las elecciones distintivas salen del mundo propio del tema: sus materiales, su vocabulario y sus unidades reales.
- Planea, revisa el plan y luego construye: una paleta de 4 a 6 valores con nombre, tipografías y sus roles, un concepto de layout (wireframes para comparar), principios. Revisa cualquier parte que parezca el valor por defecto de cualquier página similar, y di qué cambió.
- Los valores por defecto del diseño generado no son elecciones: crema cálido con serif de título y terracota; casi negro con un solo acento ácido; líneas finas con radio cero; tarjetas redondeadas idénticas con una sola sombra suave y lavados de degradado; adornos de plantilla (eyebrows en mayúsculas espaciadas sobre los encabezados, cadenas de metadatos unidas con puntos medios, una flecha en cada enlace).
- Una o dos familias tipográficas claramente distintas, una escala fija, líneas de menos de 80 caracteres, ninguna palabra con acento suelta en un titular.
- El movimiento es escaso: un momento orquestado, más el movimiento que responde a una acción; respeta el movimiento reducido. Gasta la audacia en un solo lugar y quita un accesorio antes de darlo por terminado.
- Palabras: los términos de la persona, voz activa, un botón dice qué pasa, una acción conserva su nombre a lo largo del flujo («Publicar» y luego «Publicado»), un error dice qué pasó y cómo arreglarlo y nunca se disculpa, mayúscula solo inicial.
- Elegir entre opciones (paleta, par de tipografías, tipo de gráfica) es válido desde un catálogo; mide cada candidata y lleva la elegida al kit a mano. No importes un segundo sistema de diseño.

## Pantallas donde la gente trabaja (tableros, administración, tablas, ajustes)

- Lo sobrio es el punto de partida, no la meta: muestra a las personas, los objetos y los números del producto y lo único que sigue por hacer. Dale identidad: marca y nombre en el shell, un elemento que solo tenga este producto, su tono de gráfica en los datos principales, palabras del oficio en lugar de «Elementos» o «Registros».
- Escribe en una línea la única pregunta de la pantalla. El bloque más grande la responde; la cifra más grande responde el título; el único hallazgo va bajo el título; el trabajo más frecuente está a un clic. A 1440 x 900 cada bloque muestra su encabezado y sus primeras filas; limita las listas a 4-6 filas con «Ver todo».
- Los datos dicen la verdad: totales calculados a partir de las filas; un cambio es la diferencia de los dos valores mostrados; toda cifra relativa nombra su base; un hecho mostrado dos veces es una sola variable; muestra la evidencia junto a la respuesta; sin texto de relleno ni totales de vanidad.
- Shell: marca del producto y selector de espacio de trabajo arriba; barra lateral de unos 230 px; el elemento actual como píldora neutra; etiquetas de grupo con mayúscula solo inicial; contadores solo en colas que requieren acción; nunca una barra lateral oscura o saturada en una pantalla clara.
- Lienzo: un margen, un borde izquierdo; las tarjetas de una fila comparten el borde inferior; el número de columnas sigue el número de elementos; tablas angostas (cinco columnas o menos) de unos 760 px de ancho; un h1, un sustantivo, no un saludo; elige una banda de densidad y mueve juntos la altura de fila, el relleno y el tamaño de letra.
- KPI: un contenedor dividido por separadores supera a tarjetas sueltas; la cifra de respuesta al menos 1.3 veces sus vecinas; un delta nombra su ventana; el color significa bueno o malo, no sube o baja; el cambio cero es gris; un cambio desde cero se lee «+4 (nuevo)».
- Gráficas (primero la forma, el color al final): a veces la respuesta es una cifra. Una serie por gráfica, tres como máximo; líneas de cuadrícula tenues; marcas redondas con el tope por encima del máximo; etiquetas sin rotar; sin suavizado; anota los picos; pronósticos punteados; un sujeto conserva un tono; los colores de estado se reservan para el estado; leyenda para dos o más series; una alternativa en tabla; sin pastel de más de cinco categorías; marcas 3:1, etiquetas 4.5:1.
- Tablas: filas de 36 a 53 px; encabezados grises con mayúscula solo inicial; sin cebra; números alineados a la derecha en cifras tabulares; un signo en cada cambio; un valor faltante es un guion gris y un cero real se imprime; una lista completa indica su total; las píldoras de estado nunca se parten.
- Formularios y ajustes: etiqueta sobre el campo, nunca flotante; una altura de control por contexto; un control deshabilitado sigue legible y dice por qué; las acciones destructivas al final, en su propia sección, nombrando el objeto; un solo modelo de guardado por vista; muestra junto a un ajuste lo que produce.
- Formularios (comportamiento): una etiqueta visible (un placeholder no lo es); errores debajo del campo, vinculados a él; tras un envío fallido, el foco va a un resumen de errores; valida al salir del campo (blur); los formularios de varios pasos muestran progreso y conservan lo capturado; autoguarda los formularios largos; solo lectura difiere de deshabilitado; los borrados masivos se pueden deshacer; cerrar con cambios sin guardar pregunta antes; los toasts son amables y nunca toman el foco.
- Navegación: el elemento actual marcado de forma neutra; migas de pan desde tres niveles de profundidad; regresar restaura el scroll, los filtros y lo capturado; el foco pasa al contenido principal tras un cambio de ruta; un destino no disponible dice por qué en lugar de desaparecer; la introducción se puede omitir.
- Estados: cargando es el layout final con marcadores planos de tamaño real y sin saltos de layout; un error se queda dentro del bloque que falló, dice cuándo estuvieron bien los datos por última vez y ofrece Reintentar; un bloque vacío conserva marco y encabezado; la primera vez pone la primera acción donde irán los datos; los estados vacíos distinguen primer uso, sin resultados, filtrado, sin permiso y falla.
- Teléfono: una barra lateral de más del 30 % del teléfono falla; pliega la navegación en una barra superior con una hoja o en una barra inferior de 4-5 elementos; por debajo de unos 640 px una tabla se vuelve filas de dos líneas (los campos se mueven, nunca se eliminan) o se desplaza en su propio marco con la primera columna fija.

## Siguiente

Las listas de crítica de capturas, auditoría con puntaje, endurecimiento y pulido están en `references/audit-and-hardening.md`.

## Cómo saber que funcionó

- Cada pantalla tiene escrita su única pregunta y definidos sus estados vacío, de carga y de error.
- Las gráficas nombran primero su forma y usan colores de estado solo para estado.
- La dirección se contrastó con los valores por defecto del diseño generado antes de construir.
