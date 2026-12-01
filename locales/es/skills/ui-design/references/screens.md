# Pantallas: qué pueden decir y cómo mirarlas

Dos cosas que ninguna aserción cubre: si las frases de una pantalla son verdaderas y si se ve bien en cada ancho, estado y rol.
Úsalo antes de cambiar lo que dice una pantalla y antes de la pasada visual de un lanzamiento.

## Qué puede afirmar una pantalla

- **Una etiqueta adivinada a partir de un indicio de sesión solo puede elegir entre dos nombres del mismo enlace.** Un encabezado público puede leer un indicio para decir «Iniciar sesión» o «Panel»; la suposición nunca es evidencia de una sesión, nunca muestra datos de miembros y nunca cambia el destino.
- **Un estado vacío que toma prestado uno poblado hereda sus afirmaciones.** Toma prestada la tipografía, nunca el rango, el conteo ni la insignia. Un cambio que vuelve honesta una superficie no está terminado hasta que toda superficie que diga lo mismo lo tenga: mira toda la galería, no solo el diff.
- **Una pantalla solo puede afirmar lo que su propio feed ve, y un imperativo es una afirmación.** Un feed público filtrado no distingue entre ninguna actividad y actividad que oculta. Promete primacía («sé el primero») solo donde el feed no está filtrado, y mantén cada afirmación en un solo objeto que todos los consumidores importen; dos copias se desvían.
- **Un alcance que la persona elige nunca oculta una alarma fuera de él.** Una vista acotada a una app, proyecto o equipo nombra el alcance en su encabezado; el estado global y cada conteo de «requiere atención» siguen contando todo; la pantalla acotada dice qué requiere atención fuera de su alcance, con una vía de regreso a todo.
- **Una frase sobre este espacio de trabajo, plan o recurso necesita algo contra qué verificarse.** Pregunta qué necesitaría el componente como entrada para saber que la frase es verdadera; si la respuesta es «nada, es una cadena», es una afirmación sobre el producto y pertenece donde es verdadera sin condiciones. Cuando un lanzamiento hace que un ajuste pase a ser del usuario, busca en el texto las frases que eran verdaderas solo porque no lo era.
- **Vende solo lo que corre.** Toda superficie que vende o promete usa una sola lista de lanzamiento probada, rotula lo no construido como «Próximamente» y lo mantiene no disponible. Aplica la verificación de lanzamiento de pago de `/pm:quality-launch` antes de habilitar la facturación o de promocionar.
- **Un formulario llena solo lo que la persona le dijo, o un valor por defecto declarado.** Todo lo demás comienza vacío, con un ejemplo como placeholder. Un valor adivinado que parece real es una afirmación sobre el sistema de la propia persona. Ningún ejemplo en una pantalla de primer uso nombra datos del propio autor; una dirección es un dominio de ejemplo reservado.
- **Un control que revisa un campo no ha revisado la fila en la que viaja.** Un lector no puede ver qué campos de una fila se juzgaron. Para cualquier superficie con moderación, clasificación o revisión, enumera cada campo que renderiza (incluidos nombres y etiquetas adjuntos), pregunta cuáles revisa algo y fija o corrige el resto. Ancla la corrección al campo, nunca a un modo del control.
- **Lo que una persona lee no es la cadena que leyó la prueba.** El CSS cambia el texto renderizado mediante transformaciones y saltos de línea. Verifica el texto renderizado y, mejor aún, la dirección que la pantalla realmente muestra.
- **Un invariante declarado sin prueba es un comentario; una prueba que fija una regla no ha fijado su sitio de uso; una prueba que fija una frase no ha fijado la afirmación.** Cuando cambia el contrato de un componente, enumerar a sus llamadores es el trabajo. Verifica la afirmación y fija el acuerdo cuando dos documentos lo llevan.
- **Un renombrado no hace fallar una ausencia; la vuelve vacía.** Tras cualquier renombrado de texto o control, busca el literal viejo en todas las pruebas y reapunta cada coincidencia a la constante donde ahora vive el texto. Antes de borrar una fijación que falla, lee qué sostiene.
- **Una corrección puede pasarse de largo.** Una afirmación peor que la verdad es otra afirmación falsa. Contrasta el reemplazo con el código con la misma sospecha que se le dio al original.

## Qué verificar visualmente

- **El mínimo en teléfono es 320px**, verificado por geometría, no por una imagen: a 320, 360 y 390 el ancho de scroll de la página es igual a su ancho de cliente, el orden apilado se mantiene, los conteos y los controles principales siguen visibles. Los objetivos son de al menos 44px, la acción principal está sobre el pliegue, la entrada permitida más larga se ajusta dentro de su columna (pon una entrada de 300 caracteres sin cortes en la superficie de texto más cargada) y el teclado real no tapa el control principal.
- **Cada estado del ciclo de vida y cada estado vacío**, en cada tema, como cada rol en una organización y como nadie; incluidas las superficies de terceros.
- **Encabezado y pie en cada tipo de página**, pues la revisión de ninguna pantalla es dueña de ellos.
- **Contraste medido, no a ojo.** Compón primero la transparencia sobre la superficie real, y nunca confíes en un número que pasa sin comprobar que la cosa sigue siendo visible.
- **Pantallas grandes:** toda superficie leída a distancia a 1920px y más; una página sin ancho máximo corre de borde a borde a 3840.
- **Listas con 0, 1 y 40 filas.** Luego una pasada exploratoria sin lista alguna.
- **El texto y las marcas de gráfica conservan el piso de margen interior de cada bloque** (el token de margen interior del kit); ningún texto se superpone con texto o marcas; ningún texto toca imágenes; la geometría y el ajuste de las imágenes preservan el contenido buscado sin recortes no deseados. Las verificaciones de geometría encuentran problemas que una mirada aprobada pasa por alto.
- **Las páginas personalizadas dentro de componentes de terceros** se miden contra las páginas integradas en cada ancho (véase `references/kit-method.md`).

## Cómo saber que funcionó

- Cada frase de una pantalla modificada se rastrea a datos que la pantalla recibe, y el mismo estado se lee igual en cada superficie que lo menciona.
- A 320, 360 y 390 px la página no tiene desbordamiento horizontal, con el control principal visible.
- Cada estado, tema y rol de la lista anterior tiene una pantalla capturada y revisada una vez.
