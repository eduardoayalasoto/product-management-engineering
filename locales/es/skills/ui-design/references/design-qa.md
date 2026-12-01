# QA de diseño: la compuerta de terminado de una pantalla construida

Propósito: revisar el resultado construido y renderizado antes de dar una pantalla por terminada: controles que no hacen nada, textos de relleno, anillos de foco eliminados, estados faltantes, contraste bajo, objetivos pequeños y reflujo roto.
Úsalo cuando: una pantalla, página o componente está por entregarse o lanzarse, o las pantallas generadas se ven a medio terminar. Juzga la construcción, no el gusto: los defectos objetivos bloquean; los hábitos de plantilla solo advierten. La dirección, el kit y la revisión visual se quedan en las otras referencias de `/pm:ui-design`.

## 1. Tres pasadas

| Pasada | Pregunta | Herramienta |
|---|---|---|
| Fuente | ¿Hay algo sin terminar en el código? | `scripts/finish_lint.py` |
| Estados | ¿Cada superficie tiene los estados que su tipo le debe al usuario? | `scripts/state_matrix_check.py` |
| Render | ¿Qué mostró realmente la pantalla, medido? | `scripts/rendered_audit.py` sobre una captura, más `scripts/contrast_targets.py` para verificaciones individuales |

Uso y códigos de salida: `references/qa-token-scripts.md`. Captura una instantánea por cada estado clave (con datos, vacío, error, contenido largo) a 320 px y a un ancho de escritorio, no solo el camino feliz.

## 2. Reglas duras

1. Un estado que no está en la lista es un estado faltante.
2. Mide el render, no la hoja de estilos: el contraste sobre el fondo compuesto real vale más que un par de colores declarado.
3. Nunca bloquees por gusto; registra en la aprobación si el brief pide ese aspecto.
4. Una dispensa nombra la excepción en que se apoya o un ticket; sin razón, no hay dispensa.
5. Sin verificar no es aprobado: el texto sobre imágenes y el foco visto solo mediante foco por script se revisan a mano con un teclado real.
6. Esto no es una declaración de conformidad. Cubre lo que se puede medir; una pasada con lector de pantalla y una revisión del significado cubren el resto.

## 3. Pasada 1: trabajo sin terminar y hábitos de plantilla

**Bloquean:** un manejador de eventos que no hace nada, solo registra en el log o lanza una alerta, o contiene un pendiente; un enlace a «#», una dirección vacía o una dirección de script en línea (si ejecuta una acción debe ser un botón); texto de relleno (lorem ipsum, TODO, TBD, «[insertar ...]», «$XX», «próximamente»); un contorno eliminado sin un estilo de foco que lo reemplace. Un botón sin manejador, tipo ni formulario que lo contenga es un elemento de revisión de alta prioridad (puede estar conectado en otro lugar).

**Solo advierten:** hábitos hacia los que tiende el diseño generado o apresurado: lavados de degradado morado; contenido dividido en tarjetas redondeadas idénticas con un solo radio y la misma sombra suave; una etiqueta en mayúsculas espaciadas sobre cada encabezado; desvanecimiento y deslizamiento en cada sección; elevación al pasar el cursor en cada tarjeta; marcadores numerados 01/02/03 donde no hay una secuencia real; frases hechas como «desbloquea el poder», «sin fricciones», «todo en uno». Califica el riesgo genérico como bajo (0-1 hábitos), medio (2-3) o alto (4 o más); los umbrales son una convención. En medio o alto, compara con el brief: si pide ese aspecto, regístralo; si no, sustituye un hábito por una elección tomada de los datos, el vocabulario o las imágenes propias del producto. Demasiados valores de color crudos distintos fuera de los archivos de tokens (una docena es más o menos una rampa neutral más marca y estados) significa desviación del sistema.

Silencia una línea con un comentario: `design-qa: allow CODE (reason a reviewer can check)`.

## 4. Pasada 2: estados requeridos por tipo

| Tipo | Estados (los bloqueantes en negritas) |
|---|---|
| Vista de datos | **cargando**, **vacío**, **error**, con datos, contenido largo |
| Formulario | por defecto, **foco visible**, **error de validación**, **enviando**, éxito, **error del servidor** |
| Acción | por defecto, hover, **foco visible**, deshabilitada, **ocupada**, **fallo** |
| Control | por defecto, hover, **foco visible**, activo, deshabilitado |
| Medios | cargando, **error**, con contenido |
| Página | **estrecha (320 px)**, ancha, contenido largo |

Un estado está terminado cuando está diseñado, construido y con evidencia (captura, historia, prueba o instantánea). Agrega estados propios del producto (sin conexión, tema oscuro) como estados requeridos adicionales.

**Cómo se ve lo bueno.** Cargando: el layout final con placeholders del tamaño del contenido una vez que la espera pasa de aproximadamente un segundo; nada por debajo de alrededor de una décima de segundo; progreso y algo más que hacer pasados unos diez. Vacío: di por qué y da la siguiente acción, y distingue primer uso, sin resultados para este filtro y vaciado por el usuario. Error: di qué pasó y qué hacer, conserva lo que la persona escribió, pon los errores de campo junto al campo y agrega un resumen en formularios largos. Deshabilitado: una razón visible cerca, o no lo deshabilites. Ocupado: deshabilita el disparador y muestra el progreso en su lugar con un ancho estable. Contenido largo: prueba con el valor real más largo; ajusta el texto por defecto, trunca solo con puntos suspensivos y una forma de leerlo completo. Hover, foco y presionado no deben depender uno del otro.

## 5. Pasada 3: verificaciones del render

| Verificación | Regla | Umbral |
|---|---|---|
| Contraste del texto | Contraste mínimo | 4.5:1, o 3:1 para texto de 24 px o de 18.66 px en negrita |
| Foco visible | Un cambio visible al enfocar | Cualquier cambio visible (un anillo tenue pasa el script pero puede fallar la revisión) |
| Foco no oculto | El control enfocado no queda oculto por completo por encabezados fijos, banners o lanzadores de chat | No totalmente oculto |
| Reflujo | Sin desplazamiento en dos direcciones a 320 px | Las tablas de datos, mapas y diagramas pueden desplazarse en su propio contenedor; dispensa con una razón |
| Nombre | Todo control tiene un nombre accesible | No vacío |
| Tamaño del objetivo | Al menos 24 x 24 px | Excepciones: espaciado (un círculo de 24 px alrededor de su centro no toca ningún otro objetivo), un control equivalente en otra parte de la página, en línea dentro de texto, control por defecto del navegador, esencial |

Los 44 px que se citan a menudo son un tamaño táctil cómodo, no el mínimo; elígelo de forma deliberada para pantallas táctiles primero. El texto sobre degradados o fotos no tiene un solo fondo: revisa a mano el punto más claro bajo el texto.

## 6. Aprobación (pega líneas de veredicto, no resúmenes)

Pantalla y versión; viewports capturados; el brief; una persona que revisa. Luego: veredicto del lint, bloqueantes corregidos, supresiones con razones, hábitos y riesgo (y si el brief pide ese aspecto); cobertura de estados y cada NA con su razón; una tabla de instantáneas (viewport, estado, veredicto, bloqueantes, dispensas) y si los datos de foco vinieron de una pasada con teclado real; elementos revisados a mano. Lo que los scripts no cubren: una pasada con lector de pantalla del flujo principal; el texto leído en voz alta (cada botón dice qué ocurre, cada error dice qué hacer); datos reales (el nombre más largo, la lista más grande, la conexión más lenta); un escaneo de accesibilidad a nivel de código fuente (descripciones de imágenes, etiquetas, encabezados). Decisión: lanzar, lanzar con pendientes (ids de tickets) o no terminada.

## Cómo saber que funcionó

- No queda ningún hallazgo bloqueante, y cada dispensa o supresión nombra una excepción de regla o un ticket.
- Cada superficie tiene todos los estados requeridos con evidencia, o un NA con una razón.
- Las verificaciones del render corrieron a 320 px y a ancho de escritorio en cada estado clave, y una persona firmó la decisión.
