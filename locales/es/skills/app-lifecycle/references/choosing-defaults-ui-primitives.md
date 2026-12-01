# Elegir valores por defecto: diálogos, popovers y tema

Propósito: Dos decisiones por defecto sobre la superficie del navegador: una primitiva nativa de capa superior (top layer) para diálogos y popovers, y un tema leído desde una cookie propia en el servidor.

Úsalo cuando construyas un diálogo, un popover o un selector de tema, o cuando quieras desviarte de esos valores por defecto. La primera mitad de los valores por defecto y las reglas para reabrir están en `references/choosing-defaults.md`.

## Una primitiva nativa de capa superior para diálogos y popovers

Usa el diálogo de la plataforma abierto de forma modal, y el popover automático de la plataforma. Las acciones destructivas piden confirmación primero, y un diálogo cuya server action está en curso rechaza cualquier cierre.

- Nombra el rechazo por lo que hace (no se puede cerrar), no por una sola razón: un secreto que el servidor muestra una sola vez rechaza el cierre accidental (Escape, el fondo y el manejador de teclas de un proveedor), y cada sitio de llamada da su propia razón en un comentario.
- Todo diálogo tiene un botón de cerrar en su encabezado, deshabilitado mientras una server action está en curso. Para un secreto que se muestra una sola vez y aún no se ha copiado, la primera pulsación muestra un aviso en línea de que cerrar lo pierde; una segunda pulsación lo descarta y cierra. Prueba esos caminos además de los cierres accidentales.
- Los atributos de «cierre impedido» solo detienen tu propio diálogo mientras nada más posea una capa por encima de él. Abrirlo de forma modal mueve el diálogo a la capa superior, no en el árbol del DOM, así que un diálogo renderizado dentro de la superposición de un proveedor sigue enviando cada tecla que burbujea por los manejadores del proveedor antes de que corra tu manejador de cancelación. Un diálogo modal abierto toma por eso Escape en la ventana en la fase de captura, antes de cualquier listener del proveedor en el documento, y lo detiene allí (propagación inmediata); solo uno que no se puede cerrar impide además la acción por defecto, de modo que una confirmación simple sí se cierra mientras que el proveedor detrás no.
- Prueba un rechazo desde el lugar más profundo donde el componente realmente se renderiza, no de forma aislada. La mecánica del kit (foco inicial, márgenes y estilos de texto que un reset elimina) corresponde a `/pm:ui-design`.

Razón: el foco, Escape y la inertidad pertenecen al navegador; una escritura que no se puede retirar no debe parecer cancelada. Constancia: un solo Escape en un diálogo que contenía un token de API mostrado una sola vez, dentro del modal de organización del proveedor, cerró el modal y destruyó el secreto. Reabrir: nunca.

## El tema es una cookie propia leída en el servidor

Dos conjuntos de tokens bajo un atributo de tema en el elemento raíz; color-scheme y theme color renderizados en lugar de corregidos después del primer render; el arnés de navegador fija un esquema de color y dice por qué. Una prueba unitaria analiza el archivo de tokens para hacer cumplir los pisos de contraste en ambos conjuntos (y, cuando una cookie ausente sigue al dispositivo, afirma que el bloque duplicado de media query es igual a su gemelo explícito); una segunda prueba rechaza cualquier literal de color en la hoja de estilos del kit.

Razón: sin script en línea, sin desajuste de hidratación, sin superficie de consentimiento. Reabrir: un producto con una sola paleta omite el segundo conjunto, no las pruebas.

## Cómo saber que funcionó

- Un diálogo con una acción en curso rechaza cada cierre y un secreto que se muestra una sola vez avisa antes de cerrar, probado desde el lugar más profundo donde se renderiza el componente.
- No existe ningún literal de color en la hoja de estilos del kit, y los pisos de contraste se prueban para cada conjunto de tokens.
- El tema se renderiza en el servidor sin script en línea y sin desajuste de hidratación.
