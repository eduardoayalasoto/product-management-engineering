# Revisar el aspecto de un producto construido

Cómo correr las revisiones visuales completas y la revisión del aspecto con el dueño para que el resultado sean decisiones, no opiniones.
Úsalo cuando el dueño juzga el aspecto («bien pero no impresionante», un producto que admira, una duda sobre bordes, botones o color), y antes de la pasada visual de un lanzamiento.

## Revisiones visuales completas de una fase

Corre el recorrido del recién llegado, la pasada de pantallas renderizadas (`references/screens.md`), la crítica de capturas y la auditoría con puntaje (`references/audit-and-hardening.md`). Critica a 1440, 768 y 390 px, tres rondas como máximo.

### El recorrido del recién llegado

Entrega a un revisor nuevo (una sesión nueva sin contexto, o una persona nueva en el dominio) solo las capturas en orden y el trabajo del usuario. Nunca le entregues el brief ni el código. Haz las mismas preguntas en cada pantalla: ¿para qué sirve?, ¿qué presionarías después?, ¿qué no queda claro? Corrige cualquier pantalla que no pueda explicar o paso siguiente que no encuentre. Captura cada ruta y diálogo a 1280 y 390 px; recorta en partes ordenadas, sin reducir, las páginas de más de unos 3,000 px de alto. Usa sesiones de prueba de desarrollo para el inicio de sesión.

## La revisión del aspecto con el dueño

- Toda afirmación se mide.
- Toda recomendación viene con un antes y un después construidos con los tokens reales del producto.
- Todo cambio se clasifica: **una corrección** (una inconsistencia o un incumplimiento del método o del kit; se construye) o **decisión del dueño** (gusto, o cambio a una regla escrita; espera). Esa separación permite que un dueño responda siete preguntas en un mensaje en lugar de una conversación por adjetivo.

## Primero: ¿cada constructor carga el método?

Verifica que cada agente o persona que construye pantallas trabaje con el método vigente, no con una copia pegada y vieja ni con un enlace que nadie abre. Un README de diseño que dice que el método «aplica sin cambios» y apunta a otro lado es la razón por la que una regla como «Cancelar es siempre la secundaria» sigue rota en cinco lugares. Clasifica lo que dice una copia vieja y el método no (lecciones del producto al README, preferencias del dueño a sus notas, lecciones generales a la guía compartida) y luego borra la copia.

## El procedimiento

1. **Responde primero las preguntas del dueño, en sus palabras.** Cita cada una. Da un veredicto de una frase, la evidencia y el cambio como ubicación, antes y después.
2. **Captura cada pantalla principal:** claro y oscuro, 1440 y 390 px, estado sano y un estado con problema, más acercamientos de los componentes en cuestión. Los estados que dependen de datos salen de los componentes reales en una ruta local temporal con datos falsos. Nunca escribas en cuentas de prueba compartidas ni en los espacios de trabajo del dueño para armar una captura.
3. **Mide, no describas.** Toma muestras de píxeles de las capturas de referencia del dueño; calcula tono, croma, luminosidad y contraste de cada color en cuestión; cuando el producto admirado es de código abierto, lee su tema y el código de sus componentes para obtener la receta exacta. La sesión que presenta la revisión recalcula por sí misma las cifras principales, sin importar quién escribió el reporte.
4. **Cuenta los colores de un día sano.** Enumera lo más saturado de la pantalla principal cuando nada falla y lo que dice cada cosa. Si lo más fuerte dice «presiona» y «cuidado», el producto no puede transmitir tranquilidad, por buenas que sean sus partes. Este solo conteo suele explicar «bien pero no impresionante».
5. **Corre cada regla** de `references/kit-method.md` y `references/controls-and-content.md` contra capturas y código, y cada verificación de `references/screens.md`. Lo que han detectado revisiones pasadas: tintes desviados del tono del acento; el acento en el elemento de navegación actual; íconos de alarma en cero; Cancelar sin borde; una barra izquierda dibujada como sombra interior; emoji de banderas; URL en monoespaciada; doce cajas en tres estilos; resúmenes de un mismo estado calculados en varios lugares.
6. **Construye una muestra para cada recomendación:** antes y después, lado a lado, con valores reales de tokens, cada una acotada (con su propio prefijo de clase y variables) para que un conjunto se arme en una sola página. Comparte esa página donde el dueño pueda abrirla en un teléfono. Las muestras deciden más rápido que la prosa.
7. **Separa las correcciones de las decisiones del dueño.** Prueba: ¿el cambio contradice algo escrito, o es gusto? En ambos casos es decisión del dueño. Da a cada una una recomendación (hazlo, pruébalo, no) y contra qué va; pide respuestas en un solo mensaje, por número.
8. **Construye las correcciones y respalda cada regla con una prueba** donde se pueda escribir una (un escaneo de código fuente, un par fijado en la prueba de tokens). Una regla de este producto va en su README; una general va a la guía compartida con su fecha.
9. **Revisa el cambio de forma independiente**, como cualquier código. Los cambios de presentación declaran mal el estado: una nueva marca verde junto a un titular de «todo en orden» apareció para un elemento aún sin revisar, y dos rondas más encontraron dos frases más que se contradecían. Cuando un cambio toca una frase sobre un estado, audita cada frase de esa pantalla sobre el mismo estado.
10. **Registra cada decisión del dueño, incluido un no, con su razón**, en el registro de decisiones y, para las preferencias, en el README o en las notas del dueño. Una recomendación rechazada sin su razón vuelve en la siguiente revisión.

## El reporte

1. La versión corta: el diagnóstico en un párrafo.
2. Las preguntas del dueño, cada una con veredicto, evidencia, cambio y muestra.
3. Una tabla comparativa: dónde la referencia lo hace mejor, dónde nosotros, qué no aplica.
4. Más recomendaciones, ordenadas por su impacto en lo que dijo el dueño, cada una con esfuerzo y riesgo para las reglas escritas.
5. Decisiones del dueño en una tabla: el cambio, con qué choca, la recomendación.
6. Lo que no se pudo verificar y por qué.
7. Fuentes, marcando cuáles se verificaron de primera mano.

Junta las muestras en una sola página renderizada y las capturas en una carpeta con nombre `<pantalla>-<light|dark>-<desktop|phone>`.

## Delegarla

Usa al mejor revisor disponible: es trabajo de criterio. Entrégale las capturas del dueño, el repositorio, el README de diseño, las preguntas en palabras del dueño, una instancia en ejecución de solo lectura y la regla de no escribir en datos compartidos. El coordinador verifica las cifras clave, construye la página para el dueño, delega las correcciones como una construcción aparte y corre la revisión independiente sobre ella.

## Cómo saber que funcionó

- Cada pregunta del dueño tiene un veredicto citado con evidencia y una muestra de antes y después.
- Cada cambio está etiquetado como corrección o decisión del dueño, y cada decisión del dueño tiene su razón registrada.
- Las cifras principales fueron recalculadas por la sesión que presenta, no copiadas del reporte.
