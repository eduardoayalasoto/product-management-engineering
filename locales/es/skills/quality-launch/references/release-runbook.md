# Cualquier versión como un checklist con registro

Propósito: ejecutar una versión que es más que un solo deploy (un paquete, una extensión, instaladores, una ficha, un cliente y el back end con el que habla) como una lista ordenada con evidencia en cada paso. La promoción de un solo deploy en `references/release-readiness.md` es un caso de esta forma.

Úsalo cuando: publicas en cualquier canal de distribución, entregas un cliente junto con su back end, publicas más de un artefacto o escribes un script de operador. Los pasos del cliente y los posteriores a la publicación están en `references/release-channels.md`. Los documentos, el control de pendientes y la regla del back end primero están en `references/release-docs-and-backend.md`.

## Una lista, ejecutada con un registro

- **Una lista ordenada en un solo lugar.** Cada paso nombra su comando, qué cuenta como aprobado y la evidencia que deja (un id de versión, un código de salida, una ruta de reporte). Las razones viven en otro lado y se consultan cuando un paso te sorprende, no en lugar del paso. Un procedimiento repartido en varios archivos se ejecuta de memoria, y un archivo que deja de cargarse en silencio elimina un paso obligatorio sin que nadie lo note.
- **Ejecútala con un registro.** Copia los números de paso en una sección "Release run: <version>" del plan de versión (o del backlog cuando no hay plan) y marca cada uno con su evidencia. `scripts/release_log.py` crea la sección y la verifica (`references/scripts.md`).
- **Un paso omitido se escribe como omitido, con la razón.** Cierra el registro con las versiones, los ids de versión, las rutas de evidencia y cada omisión.
- **Cuando un paso resulta incorrecto o falta, corrige la lista en la misma pasada.**
- **Si existe un script para un paso, usa el script.** Un script codifica el procedimiento; un paso hecho a mano es sutilmente incorrecto (un paquete que no carga, una compilación de prueba apuntada a un back end de staging adjunta a una versión pública). Una protección que hace imposible compilar el artefacto equivocado es el respaldo, no la regla.
- **Un script que la versión invoca rechaza lo que no lee.** Cada comando acepta solo sus propias opciones y rechaza el resto antes de hacer nada. Una corrida en seco es un comando aparte, nunca una opción que un comando pueda ignorar. Una configuración que no nombra destino se rechaza, nunca se asume producción. Un rechazo nombra la opción sin su valor y nunca lo repite (una cadena de conexión pegada imprimiría su contraseña). Un comando de estado lee una respuesta de "no listo" en lugar de fallar con ella, porque cuando no está listo es cuando se necesita.
- **Quién decide.** El dueño decide que una versión sale, de forma explícita; una autorización se gasta con la versión que autoriza. El dueño también decide cualquier versión mayor que un parche. Todo lo demás en la lista es procedimiento y se ejecuta sin preguntar. Nunca deduzcas un "adelante" de un "ok", un pulgar arriba o el silencio; pregunta, incluso para "es solo el sitio web".
- **La versión es un parche salvo que el dueño diga otra cosa.** La prueba para una versión menor es si los usuarios ganan algo que antes no podían hacer, no qué tan grande parece el cambio. Gastar una menor en un refinamiento hace que la siguiente real diga menos.
- **Los scripts llegan en la segunda versión manual.** En la primera, registra comandos y evidencia en el documento de la versión; en la segunda, conviértelos en scripts y enruta el comando desde el archivo de entrada. Ejecuta el script solo tras un adelante claro para esa versión.

## A. El candidato está terminado

1. **Árboles limpios y con push, leídos y no supuestos.** Lee el estado y la lista de archivos sin seguimiento antes de preparar el commit; nunca prepares todo a ciegas. Todo lo específico de una máquina o local del asistente que no esté ignorado va al archivo de ignorados en el mismo cambio; en un repositorio público un archivo perdido se publica, no solo se registra. Compara una copia generada o de terceros con su fuente por hash, nunca a ojo.
2. **Verificaciones en vivo en la versión candidata**, contra el modelo real o la herramienta real que maneja el producto. Cuestan dinero, por eso quedan fuera de la compuerta (`references/test-harness.md`).
   - Nombra los modelos baratos desde el inicio: una protección de costo que rechaza un modelo sin nombre convierte cada capacidad en "no ejercida", que es la protección funcionando, no el producto fallando.
   - El aprobado es el código de salida más la lectura de una persona. Explica cada entrada no manejada y lee cada reporte de renderizado que escribe la verificación. "El modelo no hizo lo esperado" es una nueva corrida de ese escenario, nunca un aprobado.
   - Un hallazgo clasificado como preexistente se acepta dentro de la tabla propia de la verificación, marcado como brecha aceptada con su entrada del backlog, de modo que sigue visible y deja de fallar corridas. Acepta solo el límite propio del producto, y solo donde el escenario aún ejecute las aserciones posteriores. Todo lo no aceptado bloquea la versión, incluida una falla falsa conocida: una verificación que es ella misma incorrecta se corrige y se vuelve a ejecutar primero.
   - Cuando la versión de la herramienta que maneja el producto cambió desde la última versión, ejecuta la suite completa en vivo, no la parcial.
3. **La revisión independiente de rango completo**, en cada repositorio que la versión toca, con rangos calculados desde el historial de versiones a partir de la última versión (`references/independent-review.md`). Una ronda que se quedó sin turnos y no reportó nada es una ronda fallida, no una limpia; dale al revisor un tope que se ajuste al sujeto.
   - Antes de endurecer algo que una ronda llama frontera de seguridad, escribe una frase: si esto está mal, quién puede hacer qué y cuál es el daño. Cuando el actor es el propio usuario (su cuenta, dispositivo o datos) es una regla de alcance o de presentación, no una frontera: construye lo más barato que sea correcto en régimen estable.
   - Una regla que se aplica a medias por sí sola (un temporizador de inactividad, una heurística, una marca de tiempo derivada) no puede ser una frontera, porque el acceso cambia sin que nadie actúe.
   - Los hallazgos repetidos en un mismo mecanismo son evidencia sobre el requisito, no sobre el código. Compara dónde cae la complejidad contra lo que previene: la maquinaria en el camino que decide si la acción principal se ejecuta cuesta más de lo que vale un resultado cosmético.
4. **Pins, por tipo.** Un pin de versión que es solo un punto de comparación ("hay una actualización disponible") toma la versión contra la que corrieron las verificaciones en vivo. Un pin que selecciona lo que descarga un instalador es un cambio por sí mismo, con sus propias pruebas del instalador, nunca un ajuste del día de la versión. Registra ambos en el registro.

## Cómo saber que funcionó

- Existe un registro "Release run" con cada paso marcado con evidencia o marcado como omitido con razón, y `scripts/release_log.py check` termina con código 0.
- Ningún script se ejecutó sin el adelante explícito del dueño para esa versión, y ninguno aceptó una opción que no lee.
- El back end que sirve producción lleva cualquier comportamiento que el cliente necesita, demostrado antes de publicar el cliente.
- Cada entrada del backlog que la versión resolvió está tachada con su versión, y el disparador de ninguna entrada queda activo.
