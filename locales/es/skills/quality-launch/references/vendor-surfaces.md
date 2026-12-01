# Superficies de terceros, contratos de API y vistas previas de enlaces

Propósito: probar lo que el producto no renderiza por completo por sí mismo tal como lo ve el mundo exterior, nunca como lo describe el código fuente. Tres tipos: los componentes y respuestas de un tercero dentro del producto, un contrato que define otro servicio, y lo que un rastreador o un desplegador de enlaces hace con una página sin ejecutarla.

Úsalo cuando: pruebas componentes de inicio de sesión o facturación que no son tuyos, simulas una respuesta de un tercero, analizas un contrato o publicas páginas que aparecen en vistas previas de enlaces, resultados de búsqueda o pestañas.

## Los elementos de un tercero

- **Mide las llaves de elementos, las clases de estado y las superficies pintadas de un tercero desde la página renderizada,** nunca las infieras de tipos, documentación o nombres. Los localizadores deben tener en cuenta conteos en vivo, pestañas reales y condiciones de disponibilidad. Compón la transparencia antes de comparar colores; resuelve el color a través del navegador; sondea más allá de las transiciones. Limita los pisos de contraste a lo que tú fijaste, no al texto atenuado propio del tercero. "Certificado e invisible" no es una corrección: asegúrate de que la función activa sobreviva a un repintado.
- **La forma de la respuesta de un tercero es lo que realmente envía,** capturada de una llamada real, nunca la forma que sugieren sus tipos o documentación. Un simulacro en desarrollo con el flujo de pruebas real del tercero (un pago con tarjeta de prueba, un webhook real) encuentra lo que un simulado no puede, y el simulado se reconstruye entonces con lo que vio el simulacro. (Un pago de prueba mostró el plan de pago en facturación mientras el espacio de trabajo recibía los límites del plan gratuito, porque la lectura de suscripción del tercero llevaba solo las funciones visibles públicamente; todas las pruebas habían simulado una respuesta más completa.)
- **La redacción visible de un tercero no está en tu árbol, así que no es parte del contrato.** Localiza sus controles por su clase de llave de elemento, nunca por sus palabras.
- **Una medición equivocada alcanza a más de un archivo, y la copia fuera de la compuerta es la que se entrega.** Cuando un hecho resulta equivocado, busca en el árbol lo que autorizó. Reorientar una aserción puede repetir el error: verifica si el color llega al texto o al relleno y si el emparejamiento ya está certificado.
- **Una ausencia es afirmable solo cuando la superficie se demuestra presente de forma independiente** (raíz cargada, tarjetas, precios); de lo contrario es vacua. Lo mismo aplica a toda aserción de "no se encontró nada", como la suite del catálogo cuya primera aserción es que existen las tablas del producto.

## Contratos de API

- **Analiza las respuestas usando exactamente los límites, formatos e invariantes que declara el contrato.** Descarta los campos desconocidos, mantén estrictas las solicitudes salientes y rechaza en la revisión reglas adicionales del parser, especialmente cuando un solo elemento inválido hace que toda una lista quede no disponible.
- **Escribe una prueba que recorra el archivo del contrato:** da a cada campo sus valores límite, cada valor de enumeración y cada formato permitido; usa un emoji en la longitud máxima de cadena donde el contrato lo permita; agrega un campo extra en cada nivel de objeto; decide cómo se manejan los valores de enumeración desconocidos (rechazar, mostrar una etiqueta genérica, ocultar el elemento). Varias rondas de revisión, cada una encontrando una regla más estricta que el contrato, terminaron cuando existió una prueba así, y una enumeración ampliada habría dejado en blanco toda una lista.
- **Un mock y un servicio desarrollado en conjunto ejecutan la misma suite de contrato:** construye el mock según el contrato y ejecuta esa suite contra el mock y contra el deploy de desarrollo en vivo, con fixtures que cada uno pueda restablecer. Actualiza el mock en el mismo cambio que una nueva regla del servicio o registra la divergencia.

## Vistas previas de enlaces

- **El artefacto que nadie del equipo mira es el que un desconocido ve primero.** Los rastreadores usan la primera respuesta del servidor sin scripts: afirma el cuerpo crudo de la respuesta, nunca el árbol renderizado, que no puede distinguir lo servido de lo hidratado. El contenido de muestra pertenece solo a páginas claramente sobre el producto; la vista previa de un recurso no debe ofrecer el identificador de otro recurso.
- **La fusión de metadatos puede descartar la imagen de un segmento.** En frameworks que fusionan los metadatos de la página de forma superficial sobre un objeto resuelto, una página que declara sus propios campos de vista previa puede perder la imagen basada en archivo. Declara título y descripción por página, imágenes de vista previa por segmento y campos globales en la raíz, y agrega una protección de código fuente que falle ante una página que declare las llaves de vista previa. Las direcciones canónicas van en cada página indexada, nunca en el layout raíz.
- **En una versión que tocó metadatos,** lee el campo de imagen de vista previa de la respuesta cruda de producción de cada página pública.

## Íconos

- **Un estado de éxito con el tipo de contenido correcto no es prueba de que el artefacto se renderiza.** Una imagen vectorial independiente se analiza como XML estricto: un doble guion dentro de un comentario hace que todo navegador la rechace mientras el servidor responde éxito. Analiza lo que sirves tal como lo hará el cliente: obtén el ícono al que enlaza la página y ejecuta un parser sobre el cuerpo, sin permitir ningún error de análisis.
- **Exige también la dirección convencional del ícono raíz** (estado de éxito, un tipo de contenido de ícono), porque los motores de búsqueda, las herramientas de marcadores y los desplegadores de enlaces lo piden por convención. Si el framework lo sirve solo como archivo estático, mantén un binario confirmado renderizado desde la imagen fuente con un script pequeño y regenera ambos cada vez que cambie la marca.

## Imágenes generadas

Una imagen generada toma su tipografía del disco, nunca de la red. Los generadores de imágenes a menudo no pueden usar la tubería de fuentes del framework ni decodificar fuentes web comprimidas. Lee los archivos de fuentes estáticos del producto desde un paquete instalado y fijado mediante rutas explícitas para que la compilación rastree exactamente esos archivos, guarda en caché la promesa una vez por proceso y pasa las fuentes a cada generador. Una fuente obtenida mientras se sirve una vista previa es una dependencia de red en la solicitud que hace un rastreador. Una prueba unitaria hace que la llamada de red se rechace y afirma que nunca se invoca; una prueba de código fuente verifica que cada ruta de imagen pasa las fuentes.

## Cómo saber que funcionó

- Los simulados de respuestas de terceros se rastrean hasta una respuesta real capturada, y los localizadores usan llaves de elementos, no redacción.
- Existe una prueba que recorre el contrato y el mock pasa la misma suite de contrato que el deploy en vivo.
- Se leyeron las respuestas crudas de producción para los campos de vista previa y el ícono se analiza sin error.
