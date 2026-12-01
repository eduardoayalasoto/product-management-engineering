# Color, controles, texto y layout

Las reglas que toda pantalla cumple una vez que existe el kit: cómo el color transmite el estado, qué significa cada control, cómo se comporta el texto y cómo se sostienen los layouts en un teléfono.
Úsalo al construir cualquier pantalla, al escribir un brief para una o al revisar una captura.

## Color y estado

- **El estado es forma además de texto; el color nunca es el único portador.** Un estado es una palabra más una forma, un chip o un borde cambiado.
- **El acento actúa; los colores de estado informan; una pantalla sana lo dice con su propio color.** El acento marca lo que una persona puede presionar o ha elegido en el contenido; dónde está en la navegación se dibuja neutro. Un contador en cero no lleva color de alarma. Antes de dar un diseño por terminado, enumera lo más saturado de la pantalla principal cuando nada falla y lo que dice cada cosa: si dicen «presiona» y «cuidado», el producto no puede transmitir tranquilidad. Lo que no es ni acción ni estado no lleva ninguno de los dos: un aviso informativo es neutro, y el logotipo es el logotipo en todas partes, nunca en gris ni teñido para mostrar un estado.
- **Acción y estado nunca comparten color.** En un producto que informa salud, el verde responde la pregunta propia del producto: un botón verde dice «bien» donde significa «presiona». Elige el acento de un tono que ningún estado use.
- **Las tintas conservan su tono base, medido.** Calcula el tono de cada lavado, tinte y variante en modo oscuro del acento (espacio de color perceptual, ángulo de tono); uno que se desvíe más de unos 8 grados de su base se lee como otro color.
- **Antes de saturar un color de estado, mide qué conservan las personas con daltonismo.** Una gráfica que separa sano de advertencia solo por el tono pierde la diferencia en el daltonismo rojo-verde; la luminosidad la sostiene. Compara el contraste de luminosidad del par antes de volver una barra «más verde».
- **Todo resumen de un estado sale de una sola función.** El titular, el ícono, los conteos, la barra lateral y las insignias de fila reiteran el mismo estado; calculados por separado se contradicen en una misma pantalla. «Nunca revisado» y «revisado, sin veredicto aún» son palabras distintas. Un «todo en orden» es una afirmación sobre cada elemento: cada uno revisado y sano, y en pausa es en pausa, nunca contado como activo.

## Controles

- **Cada variante de botón significa una sola cosa y la conserva.** El README nombra las variantes; ordenan la importancia: la acción para la que existe un grupo (a lo sumo una por grupo), una acción secundaria que hace algo y una variante discreta limitada a una lista permitida. Cancelar es siempre la secundaria: un Cancelar discreto se lee como texto suelto junto a botones con caja. Una variante destructiva es la gemela de la secundaria en el color de peligro, y una confirmación destructiva nunca es la primaria. Toda variante habilitada responde al hover con un tinte de token.
- **Un botón nunca cambia de variante porque esté deshabilitado.** El estilo deshabilitado ya lo hace ver no disponible; cambiar a una variante más ligera hace que el control no disponible parezca más pulsable que el disponible. Las reglas de variante nunca se acotan a la raíz de la pantalla, porque una página personalizada dentro de un modal de un tercero se renderiza fuera de ella.
- **La variante discreta se cuela; mantenla en una lista permitida.** Botones solo de ícono con nombre accesible y alternadores en el encabezado propio de un panel. Una prueba escanea cada uso en el código fuente. La navegación en texto es un enlace con el estilo de enlace del kit o la variante primaria o secundaria.
- **Un control restringido por plan es algo que se presiona**, así que su marca lleva el acento, nunca un color de advertencia. Al presionarlo abre una sola oferta con los números propios del plan y una vía para continuar, que aterriza en una página que abre con el plan y su botón, no con el uso. Un límite que nada levanta es un control deshabilitado con la frase que dice por qué.
- **Una elección cuyas opciones necesitan explicación es una lista, no un segmento.** Un control segmentado sirve cuando los nombres de las opciones son toda la historia (Claro / Oscuro). En otro caso cada opción es una etiqueta con un radio nativo, un nombre y una frase, en un fieldset cuya leyenda nombra la elección; la frase se anuncia mediante la relación described-by, y lo más largo va en una divulgación nativa, nunca en un tooltip (no tiene equivalente táctil). La opción elegida muestra un borde completo y un radio o check relleno, nunca el relleno primario ni una barra izquierda: una barra izquierda significa «estás aquí» o «qué tan grave». Nunca dibujes una barra como sombra interior en una caja redondeada: se dobla en las esquinas y desaparece en modo de colores forzados; una barra de severidad es un pseudoelemento recortado.
- **Emula colores forzados** en cada estado seleccionado, actual y enfocado. Las sombras se descartan y los fondos vienen del sistema; los bordes, los contornos y los controles nativos sobreviven.
- **Un control solo de ícono contiene un ícono y nada más.** Un cuadrado fijo de 44px; una etiqueta visible puesta ahí se imprime encima de sus vecinos. Un control con etiqueta se ajusta a su palabra.
- **Los íconos dentro de un mismo menú o control segmentado son distintos.** Dos opciones con el mismo ícono se leen como una sola elección, y una revisión que juzga cada fila por separado las deja pasar. Una prueba falla cuando dos filas llevan el mismo marcado de ícono.
- **Un ajuste conserva su input nativo**, con estilo, con un área de toque de 44px.
- **Un secreto que no es contraseña no es un campo de contraseña.** El tipo password invita al navegador a generar una contraseña. Una clave de API va en un campo de texto simple con autocomplete y spellcheck desactivados, y una vez guardada el servidor la muestra enmascarada (últimos cuatro caracteres), nunca se vuelve a poner en el campo.
- **El anillo de foco se fija una vez en la raíz de la pantalla y nunca se quita.** El movimiento ambiental respeta la preferencia de movimiento reducido con una alternativa estática.

## Texto y contenido

- **Números y direcciones son tokens, nunca prosa:** sin salto de línea, sin transformación de texto heredada. Un estado vacío toma prestada la tipografía del poblado, nunca su rango, conteo ni insignia.
- **El texto que una persona escribió se ajusta por completo, incluida una palabra sin espacios.** La raíz de la pantalla fija overflow-wrap heredado fuera de cualquier media query; las pistas de texto de grid y flex pueden encogerse; ningún puntos suspensivos, line clamp ni cola oculta sustituye el texto. Solo se permite no-wrap en texto de máquina (etiquetas fijas de acción, conteos y fechas generados, los tokens de arriba), cada uno en un selector con nombre y su razón. Una prueba recorre cada declaración, exige la regla de la raíz y rechaza el truncamiento. La revisión en el navegador mide las líneas ajustadas de la entrada permitida más larga.
- **La monoespaciada es para código.** Una URL, un nombre de host o un correo en un input no es código. Reserva la mono para lo que una persona pegaría en una terminal o en una configuración.
- **La estructura codifica algo verdadero.** Numera una lista solo cuando es un ranking o una secuencia real.
- **Las banderas son imágenes, nunca emoji**, y marcan solo un lugar real.

## Layout y teléfono

- **Teléfono primero para todo lo público.** Objetivos de 44px, la acción principal sobre el pliegue, la entrada permitida más larga ajustándose dentro de su columna y un ancho máximo en cada pantalla para que nada corra de borde a borde en una pantalla ancha. Indica en el README el mínimo soportado (320px es el piso de reflujo de accesibilidad) y verifícalo; nunca ocultes el desbordamiento horizontal para pasar la verificación. Revisa el texto leído tal como se renderiza, no como fuente.
- **En un teléfono, la columna larga cede, nunca el estado.** Una palabra de estado nunca se parte entre líneas; la columna con una dirección escrita absorbe el apretón. Los conteos van en una sola franja, no en una cuadrícula de 2 x 2 de números grandes, y una página corta no estira el chrome fijo para llenar la pantalla.
- **Las filas «auto 1fr» de un shell dan la fila flexible a lo que venga segundo.** Una segunda barra toma esa fila y se estira; anida la barra dentro de la fila de contenido.
- **«¿Se ven claros los bordes?» suele tratar de profundidad y agrupación.** Mide la línea fina antes de oscurecerla. Cuenta los contenedores y los estilos de superficie: tiles, tarjetas y paneles mezclados se leen como desorden. Una franja de estadísticas supera a cinco tiles; un panel de filas supera a tres tarjetas; los ajustes se leen mejor como filas con etiqueta a la izquierda y control a la derecha.

## Cómo saber que funcionó

- Los colores más fuertes de una pantalla principal sana no dicen ni «presiona» ni «cuidado», y un conteo en cero no lleva color de alarma.
- Ningún control deshabilitado cambia de variante; ningún control de texto usa la variante discreta fuera de la lista permitida.
- Una entrada de 300 caracteres sin cortes en la superficie de texto más cargada se ajusta dentro de su columna en el mínimo de teléfono, sin scroll horizontal.
