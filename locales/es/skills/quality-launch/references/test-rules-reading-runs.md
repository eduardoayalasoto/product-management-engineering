# Reglas de prueba aprendidas de defectos: leer corridas, aserciones, fixtures, datos

Propósito: cada regla aquí existe porque una corrida en verde mintió alguna vez. Este archivo agrupa las que encuentras al leer una corrida en rojo o inestable, escribir aserciones, construir fixtures y probar la capa de datos. Las reglas de entorno, servidor y navegador están en `references/test-rules-environment.md`.

Úsalo cuando: una corrida está en rojo, inestable o sospechosamente verde, escribes una aserción o un fixture, o pruebas la denegación en la capa de datos.

## Leer una corrida en rojo

- **La compuerta es el código de salida, nunca los conteos impresos.** Una corrida puede imprimir solo verde y aun así estar en rojo; un reporte que cita conteos sin el código de salida no ha establecido nada. Un rechazo no manejado dentro de una llamada que se lanza y se olvida escapa en todas partes excepto en la suite, así que el catch de una llamada nueva de ese tipo no es ruido defensivo.
- **Una corrida en verde que es inestable no es un aprobado.** Juzga una suite por una serie. Una suite que nunca está verde no reporta nada y oculta el siguiente rojo real. Registra una inestabilidad en el backlog la primera vez, nombrando el paso; la segunda vez toca su corrección. La carga del trabajo en paralelo expone una condición de carrera de temporización, así que una inestabilidad solo bajo carga sigue siendo una condición de carrera.
- **Una verificación que nadie ejecuta se pudre, y una verificación dejada en rojo enseña a todos a dejar de leer.** Cuando una verificación es obsoleta, bórrala en su propio cambio con la razón.
- **Una falla falsa conocida se corrige en la siguiente versión;** una entrada del backlog por sí sola deja la compuerta en rojo en cada versión.
- **Una falla cuya duración es igual a su presupuesto es un bloqueo mientras no se demuestre otra cosa.** Lee el trace, la red y el cuerpo completo del registro antes de la lista de fallas: la página de error de un tercero llega al código bajo prueba como datos, así que la línea de resumen nunca la nombra. Registra una causa solo cuando un mecanismo explique tanto los aciertos como las fallas; una correlación no es un comprobante.
- **Cuando muchas especificaciones no relacionadas fallan juntas, lee una falla completa antes que las demás.** El conteo dice cuántos recorridos comparten un helper, no cuánto está roto.
- **Un cambio que repinta deliberadamente es dueño de toda aserción que nombraba la pintura anterior.** Actualiza cada una a propósito; cuando un control lleva el color de su superficie, fija lo que aún lo separa (el contraste de su borde).
- **Una falla idéntica byte a byte después de una corrección suele significar una segunda copia de lo que corregiste.** Busca primero las palabras de la aserción y el valor corregido.

## Escribir aserciones

- **Una alternativa dentro de una prueba es un error disfrazado.** "Prueba la forma nueva, si no la vieja" pasa exactamente cuando lo que se prueba está ausente. Afirma el único camino verdadero.
- **No afirmes un control que existe solo en algunos estados.** Mueve la cobertura a un arnés que tenga el estado; un condicional reintroduce la alternativa.
- **Una suite que se omite debe omitirse de forma ruidosa:** imprime por qué, termina con código 0 en local; donde se fije un indicador de obligatoriedad, la omisión se convierte en falla.
- **Un pin no debe pasar contra una rama muerta.** Una verificación de subcadena la satisface código que nunca puede ejecutarse. Afirma la condición completa, luego aplica la mutación de rama muerta y observa cómo falla el pin.
- **Cuando un producto implementa la misma superficie dos veces a propósito, mantén una tabla de las implementaciones** y amplíala, en lugar de una aserción por host.
- **Maneja el control que una persona ve, y espera la navegación antes de inspeccionar adónde llega.** Un input nativo oculto detrás de un control con estilo, o un selector que aún coincide con la página que abandonas, agota el tiempo de espera y luego culpa al localizador.
- **Encuentra elementos por identidad estable, nunca por un atributo de presentación:** un atributo de datos o el rol y el nombre visible, no el texto de un tooltip que un cambio de UX puede quitar. Cuando un cambio altera atributos de presentación, busca en los drivers esos atributos en el mismo cambio.
- **Una prueba que renderiza un sustituto de un componente no puede ver el contenedor en el que se asienta el real.** Cuando la afirmación es sobre diseño o anidamiento, renderiza el real.

## Fixtures

- **Graba una respuesta de un tercero desde la instancia de desarrollo del tercero;** nunca la escribas a mano con la forma que el código espera. Un fixture hecho a mano concuerda por construcción.
- **Un conteo fijado a lo que un fixture casualmente produce prueba el fixture, no la pantalla.** Afirma las filas que creó la prueba, por nombre.
- **Un fixture es un conjunto de selecciones de rama, no una etiqueta.** Afinar uno para que una aserción distinga error de corrección también mueve toda otra llamada de la prueba a la rama que el nuevo valor selecciona; relee cada llamada o fallará antes por un rechazo ajeno a la aserción.
- **Una prueba no debe necesitar que dos relojes coincidan.** Una ventana calculada en la máquina y verificada contra marcas de tiempo que escribió el almacén de datos pasa o falla según su desfase. Toma ambos extremos de un solo reloj.
- **Un fixture regenerado no regenera los hechos derivados de las columnas que deja intactas.** Lista las columnas que un restablecimiento no escribe, pregunta en cuáles hace aritmética una pantalla (tiempo transcurrido, antigüedad, "desde") y vuelve a marcar esas en el mismo restablecimiento; toda aserción pasa con esto, solo la pantalla en ejecución lo muestra.

## Identificadores irreversibles

Toma un identificador irreversible solo después de que cada paso falible haya pasado una vez con la misma entrada. Cuando el identificador no se puede devolver, haz una verificación previa con un marcador de posición y cambia solo el identificador para la corrida final; una falla durante esa corrida igual gasta uno.

## La capa de datos

- **Un rechazo del gateway no es prueba de denegación del almacén de datos.** Una llave pública ausente se omite de forma ruidosa; una llave configurada rechazada en el gateway falla. Admite la llave antes de afirmar el código de permiso denegado, y ejecuta de forma independiente las aserciones de catálogo con la llave privilegiada.
- **Un rechazo a través de una llamada de función remota se afirma por estado, código de error y mensaje a la vez.** Una llamada que no coincide con ninguna firma de función se responde antes de verificar privilegio alguno, así que una prueba que espera solo "no encontrado" pasa contra un esquema sin la función, y un sondeo de denegación enviado con nombres de argumentos equivocados no demuestra nada sobre los permisos. Llama con los nombres de argumentos reales y afirma los tres.
- **Declara el destino; nunca lo heredes.** El destino de la suite del catálogo viene de la conexión que usa la app. Un par de opciones "link" y "target" no es un destino declarado cuando la ayuda de la herramienta no dice cuál gana; conéctate con datos de conexión explícitos y nunca vincules la herramienta.
- **En Windows, pasa a una herramienta de línea de comandos el SQL de varias líneas mediante un archivo temporal,** no como argumento; el shell lo destroza.

## Cómo saber que funcionó

- Toda corrida reportada cita un código de salida leído del registro, y toda corrida en rojo está junto a su nueva corrida en verde.
- Ninguna aserción contiene un intento con alternativa ni un condicional sobre un control que depende del estado.
- Los fixtures se grabaron de la fuente real y las aserciones nombran las filas que creó la prueba.
- Una prueba de rechazo afirma estado, código y mensaje, y la primera aserción de la suite del catálogo demuestra que existen las tablas del producto.
