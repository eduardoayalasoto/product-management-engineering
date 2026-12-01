# Reglas de prueba aprendidas de defectos: navegadores, diseño y verificaciones de mismo origen

Propósito: las reglas que impiden que una suite de navegador pase contra un diseño que no puede ver o contra un conjunto de encabezados que ningún navegador real envía.

Úsalo cuando: afirmas el diseño, mides un viewport, esperas un formulario o una lista, o pruebas una verificación de mismo origen. Las reglas de servidor, entorno y archivos generados están en `references/test-rules-environment.md`.

## Navegadores y diseño

- **Una aserción de DOM no puede ver un diseño.** Una regla responsiva muerta deja "visible" en verde, un DOM simulado no tiene motor de diseño (sus rectángulos son cero), así que las afirmaciones sobre diseño necesitan geometría (mismo borde izquierdo, orden apilado, ancho de scroll igual al ancho del cliente) y una persona mirando.
- **Un diálogo modal se centra solo por el margen automático del navegador, que una hoja de estilos de reinicio pone en cero, y hereda estilos de texto de donde está su botón.** La primitiva de diálogo del kit restaura ambos y una prueba unitaria fija las declaraciones. Un elemento solo para lectores de pantalla se posiciona de forma absoluta y escapa de la caja de scroll de una tabla a menos que la caja esté posicionada. Verifica un diálogo o tabla nuevos con ancho de teléfono midiendo el ancho de scroll de la página y la caja del diálogo, no a ojo.
- **Lee la geometría en un solo diseño:** reúne cada rectángulo en una sola evaluación, reintenta toda la lectura con sondeo y ordena por posición en lugar de asumir que el orden del documento es el orden visual.
- **Una captura con tamaño de teléfono no es un viewport con tamaño de teléfono.** Un navegador de escritorio rechaza ventanas de menos de unos 548 px: una opción de tamaño de ventana renderiza más ancho y recorta. Fija el viewport (opción del ejecutor, override de protocolo o un iframe de ancho exacto) y afirma el ancho de scroll contra él.
- **Una prueba que recarga sobre un estado optimista cancela la escritura que pretendía verificar.** Espera la respuesta del servidor, no los píxeles. Un campo de formulario puede existir antes de que ocurra lo que está detrás (un cuadro de código de verificación se muestra mientras el código aún se envía): espera la llamada. Después de cada navegación en la suite autenticada espera el script de cliente del proveedor de identidad antes de la primera acción.
- **Encuentra un contenedor que puede contener a los de su tipo por estructura, no por descendencia.** Anida una segunda instancia (un desplegable dentro de un desplegable) y todo helper que encontraba la primera por descendencia ahora coincide con dos elementos; el modo estricto entonces falla recorridos ajenos al cambio. Escribe la ruta completa. Una revisión de lectura no puede ver esto.
- **Cuando un cambio altera lo que muestra una lista sondeada, busca las esperas, no los actores:** toda prueba con un tiempo de espera largo sobre las filas de esa lista, incluidas las pruebas que la siembran directamente.

## Verificaciones de mismo origen

Una verificación de mismo origen debe sobrevivir a los encabezados que envía un navegador real. Una página con política de no-referrer, o un frame en sandbox, envía con un origen opaco incluso desde un formulario del mismo origen, así que una verificación de origen igual a host rechaza a todo usuario real mientras una prueba unitaria con un origen ordenado sigue en verde. Lee primero el encabezado de sitio de los metadatos de fetch (se fija sea cual sea la política de referrer; cross-site para un formulario que envía otro sitio) y recurre al encabezado de origen solo cuando no se envían metadatos de fetch. Prueba con el conjunto de encabezados capturado de la app desplegada: origen opaco con same-origin pasa, origen opaco con cross-site se rechaza, el origen decide por sí solo únicamente cuando el encabezado de metadatos está ausente.

## Cómo saber que funcionó

- Las afirmaciones de diseño tienen una aserción de geometría y una imagen capturada que una persona abrió.
- La geometría se leyó en un solo diseño y se fijó el viewport, no el tamaño de la ventana.
- La verificación de mismo origen pasa con el conjunto de encabezados capturado de la app desplegada.
