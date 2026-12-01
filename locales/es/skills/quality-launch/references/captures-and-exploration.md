# Capturas y la pasada exploratoria

Propósito: mantener valiosos el arnés visual y la persona que lo mira. Una captura es una imagen que una especificación tomó de una pantalla; la pasada exploratoria es una persona que abre el producto en ejecución y sale a buscar. Una versión necesita ambas, porque cada una es ciega a lo que ve la otra.

Úsalo cuando: preparas o cambias capturas, lees una galería, planeas la revisión previa al lanzamiento o retiras una suite. Qué buscar (anchos, estados, temas, roles, el piso de 320 px, qué puede afirmar una pantalla) está en `/pm:ui-design`.

## Por qué ambas

- **Una pasada de capturas encuentra lo que ninguna aserción puede ver, incluido un estado que nadie estilizó.** Cuando una captura encuentra un defecto, verifica si una prueba está de acuerdo con él (una prueba fijó el relleno primario en el control deshabilitado cuyo estilo ausente expuso la captura).
- **Una pasada de capturas es una lista de verificación; una versión también necesita una exploratoria.** Una lista fija no puede alcanzar lo que nunca nombra, y una captura no es un juicio. Antes de la versión, explora las pantallas modificadas y las superficies compartidas afectadas, incluidos los renders de terceros. Barre todo el producto al salir en vivo o tras cambios amplios de interfaz. Usa una cuenta por cada rol afectado en una organización (en la forma individual, una cuenta por usuario de prueba); un barrido de administrador nunca ve las pantallas del segundo rol. Cubre los estados del ciclo de vida, temas y anchos que apliquen, la superficie sin sesión donde corresponda, y devuelve los hallazgos a las capturas.

## El conjunto de la versión es un presupuesto, no una matriz

- **Pantallas x anchos x temas x estados x roles se multiplican hasta que nadie puede leer la galería, y una galería que nadie lee no es evidencia.** Mantén el conjunto de la versión en un número fijo de filas, cada una con un ancho y un tema, sin cruzarse con nada, dividido en filas permanentes y rotativas. **Protege el conteo en la especificación** para que una fila nueva deba nombrar la fila que desplaza. El barrido completo es una corrida de instrumento bajo petición, no un paso de la versión.
- **Una fila se gana su lugar con píxeles nuevos, no con una aserción nueva.** Una página que renderiza muchos estados a la vez necesita una fila; encuentra duplicados calculando hash de las imágenes, no leyendo nombres de escenarios.
- **Di qué celda no estás comprando.** Escribe la celda sin cubrir y por qué fue la más barata de dejar en las brechas del mapa de cobertura, como primera candidata para la siguiente rotación.
- **Una corrida de capturas en verde demuestra que terminó, no que cubrió.** Lee los nombres de las filas contra lo que cambió la versión antes de dar la pasada por hecha (tres filas rotativas ancladas en distintas tarjetas de una página eran la misma imagen mientras todo un editor no tenía fila).

## Leer una captura

- **Una captura demuestra que se vio una pantalla, no que coincide con el sistema.** Un cuadro no puede decir cuál debía ser su espaciado, así que un defecto idéntico en cada versión se lee como el estilo de esa pantalla. Míralo junto a sus hermanos (los otros formularios, listas, diálogos del producto): la comparación es el instrumento. Corrige un desajuste con la primitiva del kit que es dueña del patrón, nunca con un número inventado para la pantalla.
- **Un hallazgo de diseño o rendimiento es una hipótesis hasta medirlo en la compilación en ejecución, y la medición lo resuelve en cualquier sentido.** La aritmética de hojas de estilo puede ser correcta con una conclusión falsa (el mínimo automático de un elemento flex es su contenido, así que las celdas anchas pueden encogerse en lugar de desbordarse). Mide la copia, no el contenedor, y compárala con lo que está al lado, ya que los bordes de caja coincidentes pueden ser producidos por el propio defecto. Para el rendimiento, mide ambas compilaciones: la línea base de la versión anterior en su propio worktree con su propia instalación, un script contra ambas, números escritos antes y después. La medición puede retirar la corrección que propusiste.

## Dónde viven las capturas

- **Los artefactos que una persona debe mirar nunca viven dentro del directorio de salida de un ejecutor.** El ejecutor lo vacía al inicio de cada corrida, incluso una corrida de una sola prueba. Pon las capturas junto a él: los traces son espacio de trabajo desechable, las imágenes son evidencia.
- **Un shell que queda dentro de ese directorio impide que el ejecutor lo limpie** (Windows se niega a eliminar el directorio de trabajo de un proceso), y una limpieza parcial puede mezclar dos compilaciones en una galería. Accede por ruta en lugar de cambiarte a él.
- **Lee la galería que generó la corrida, no la carpeta.** Un directorio que acumula conserva una imagen más vieja bajo el nombre de una fila actual; lista por hora (más recientes que el inicio de la corrida) y, cuando la galería es el entregable, vuelve a ejecutar toda la suite, nunca con un filtro.

## Barridos y la suite fuera de la compuerta

- **Un barrido fotografía solo los estados que su script puede alcanzar,** y el orden de sus acciones puede dejar uno fuera de alcance. Cuando un cambio agrega un estado, verifica que el barrido aún pueda estar en él.
- **Una suite fuera de la compuerta se pudre en silencio, y "no toques las pruebas" es como rompes la cámara.** Las capturas de una pantalla son parte de su superficie: actualiza las especificaciones visuales en la misma etapa, y ejecuta la suite visual al final de cada fase que cambie una pantalla.
- **Retirar una suite deja huérfana la cobertura que vivía solo en ella.** Antes de que una suite deje de ejecutarse, lista las funciones cuya única prueba en alguna capa estaba en ella; mueve a la compuerta lo que importa y escribe el resto en las brechas.
- **Lee el resultado de la corrida visual desde su registro:** haz que el ejecutor imprima su código de salida como última línea (por ejemplo `VISUAL_EXIT=<code>`) con el conteo de imágenes, y registra ambos en el mapa de cobertura debajo de las corridas de la compuerta.

## Cómo saber que funcionó

- La especificación de capturas protege su conteo de filas, y una verificación por hash no muestra dos filas con los mismos píxeles.
- Una persona abrió cada imagen del conjunto de la versión y existe una fila de una pantalla modificada.
- El mapa de cobertura lista las celdas de captura no compradas, y la línea de salida visual con el conteo de imágenes.
- Ninguna captura está dentro de una carpeta de salida de un ejecutor.
