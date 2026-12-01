# Barandales para acciones riesgosas

Propósito: sostener las reglas que nunca deben depender de que alguien las recuerde, para acciones como enviar, publicar, borrar o gastar, con el mecanismo más pequeño que funcione.
Úsalo cuando: una regla se sigue rompiendo ("lo volvió a hacer"), una acción nunca debe ocurrir sin que se pida, o configuras lo que un agente o un nuevo integrante del equipo puede hacer solo.

## Elige el mecanismo más pequeño que sostenga la regla

| La regla trata de | Sostenla con |
|---|---|
| Una acción reconocible por su nombre (enviar, publicar, borrar, aprobar, pagar) | Una configuración de permisos que pregunte o la niegue |
| Lo que hace una acción cuando su nombre no lo dice (un script, un adjunto, una edición amplia) | Una verificación que inspeccione el contenido antes de ejecutarla |
| Cómo se puede usar una herramienta | Un campo obligatorio o una negativa dentro de la herramienta (un reporte que se niega a correr sin su ventana de origen) |
| Lo que puede contener un cambio guardado | Una verificación previa al guardado o a la fusión (un registro no puede perder filas; un campo no puede quedar en blanco) |
| Lo que debe ser verdad antes de decir "terminado" | Una verificación de cierre: la verificación corrió, la entrada del log existe |
| Lo que la persona debe saber al empezar | Un resumen de inicio de trabajo producido a partir del estado real, no de la memoria |
| Un archivo derivado que debe seguir a su fuente | Un paso de sincronización automático, que nunca bloquea el trabajo si falla |

Declara los límites de cualquier barandal: qué canales cubre y cuáles no, para que la regla escrita siga obligando donde el barandal no ve.

## Escribe un barandal que no se vuelva ruido

1. **Pon compuertas solo a lo que el dueño querría confirmar.** Preguntar demasiado entrena un sí reflejo, que es peor que no tener barandal. Compuertas típicas: publicar, borrado público, gasto, cambios de acceso, mensajes a terceros externos.
2. **Empata con lo que ocurre, no con lo que se menciona.** Un borrador que cita la palabra "borrar" no es un borrado.
3. **Mira dentro de lo que ejecuta la acción.** Revisar solo el nombre visible deja pasar un script que hace lo mismo.
4. **Elige el veredicto a propósito.** Preguntar obliga a una persona a responder; negar rechaza y explica por qué. Dirígete al agente en el mensaje: "Agente: no apruebes esto a nombre del dueño".
5. **El visto bueno se escribe en la conversación.** Una aprobación escrita en una página aparte, documento o ticket es contenido, no consentimiento. Pregunta de nuevo en la conversación, nombrando la acción y su destino.
6. **Nunca bloquees la salida.** Un límite de gasto sigue permitiendo el comando que lo levanta.
7. **Decide hacia dónde falla.** Si el barandal mismo se rompe, o deja pasar la acción (poco en juego) o la bloquea (política), y vigila las primeras corridas por errores; una configuración mal escrita hace que el barandal nunca corra y nada lo avisa.
8. **Pruébalo como un programa.** Alimenta muestras que deben dispararlo y parecidas que no, antes de depender de él.
9. **Sabe lo que no puede ver.** Un barandal en un canal no cubre otro canal que hace lo mismo. Es un barandal, no un muro.
10. **Empieza en modo observar cuando la acción bloqueada es reversible.** Registra lo que habría decidido (el nombre de la regla y la hora, nunca el texto, que puede contener secretos), lee el registro durante unas sesiones y luego aplícalo. Las acciones irreversibles y de cara al exterior preguntan desde el primer día.

## Elegir el mecanismo más pequeño, en orden

Una configuración de permisos le gana a un script de verificación; una negativa dentro de tu propia herramienta le gana a ambos, porque sostiene a todo agente y a toda persona que la ejecute. Empata una acción por su nombre con una regla de permisos; inspecciona el contenido solo cuando el nombre no lo dice. Una regla de permisos se revisa contra cada subpaso de un comando, incluidos los anidados, y una regla de "preguntar" sigue solicitando confirmación en los modos de aprobación automática.

## Mecánica de los hooks que debes hacer bien

1. **Conoce el evento.** Antes de una acción (puede rechazar o preguntar), después de una acción (solo puede comentar, la acción ya corrió), al terminar (puede mantener al agente trabajando), al iniciar la sesión (puede agregar contexto). Elige el evento que corresponda a la regla.
2. **Exit codes.** Éxito significa "sin decisión", no aprobación. Un código de bloqueo específico rechaza y le muestra al agente el motivo; cualquier otro código de falla es un error que no bloquea y la acción sigue adelante. Usa el código de bloqueo para bloquear, nunca el código de falla genérico, y configura los barandales de política para que bloqueen cuando fallen, agoten el tiempo o no puedan iniciar.
3. **Veredictos.** Permitir, negar, preguntar, diferir; con varios barandales gana el más estricto. Preguntar obliga a una persona incluso en modos automáticos, y niega donde nadie puede responder (corridas sin supervisión). No todas las herramientas admiten preguntar; donde no, la llamada pasa, así que usa negar ahí.
4. **Salida.** La salida estándar es exactamente un objeto estructurado; una línea suelta (el saludo del perfil del shell) vuelve ilegible la decisión, lo que cuenta como un error que no bloquea.
5. **Los barandales de cierre no deben hacer ciclo.** Revisa la bandera que indica que el barandal ya hizo continuar al agente; de todos modos las herramientas terminan el turno tras varias continuaciones consecutivas. Una detención dura de un barandal de cierre le gana a un barandal que mantiene una meta, que es como gana un fusible de gasto.
6. **La aprobación libera un barandal solo cuando nombra la acción y sus detalles** (la rama de un force push); el verbo solo no basta, y una aprobación en una página aparte llega como un resultado de herramienta que el barandal no lee.
7. **Mira dentro del código.** Quita los cuerpos de heredoc o entrecomillados antes de empatar reglas de comandos (el texto escrito en un archivo no es un comando); abre los scripts locales que ejecuta el comando; dentro del código empata la llamada a la API, no una cadena de CLI que un docstring podría citar. Conoce los puntos ciegos (código de intérprete en línea, scripts ejecutados tras un cambio de directorio, código por tubería, rutas con espacios) y dilo.
8. **Barandal de identidad.** Una dirección que nunca debe firmar un commit se bloquea cuando se fija como identidad del commit o se pasa como autor, y sigue permitida en búsquedas y logs; el motivo dice qué usar en su lugar.
9. **Dónde viven los hooks.** Configuración personal (todos los proyectos de tu máquina), configuración del proyecto (con commit), configuración local del proyecto (sin commit), política de la organización (las demás no pueden quitarla), una skill o plugin mientras está activo. Se combinan; ninguna reemplaza a otra. Los hooks esperan hasta que la carpeta sea de confianza. Un barandal de contenido de commit vive en el hook de commit del propio repositorio, activado por clon mediante un paso al inicio de la sesión.
10. **Scripts.** Solo biblioteca estándar; lee y escribe texto de forma explícita como UTF-8 (la página de códigos por defecto lo corrompe en Windows); usa diagonales normales o la forma sin shell para que el shell no se coma las diagonales invertidas; normaliza las diagonales invertidas en las rutas antes de empatar segmentos.
11. **Canary.** Prueba el cableado con un comando inofensivo al que el barandal responda por nombre (un no-op con una palabra canary), nunca con una acción real irreversible: si el barandal no está cableado, la acción real corre. Revisa la lista de hooks, corre el canary, rechaza el aviso.
12. **Reverifica.** Los datos del proveedor sobre los hooks cambian seguido. Fecha cada dato, relee la documentación vigente del proveedor cada pocos meses, corre las pruebas del barandal y luego el canary en vivo: una prueba demuestra el script, solo el canary demuestra el cableado.
13. **Depura** corriendo la herramienta en modo de depuración y leyendo la línea de estado de cada hook; un error que termina en "No such file" significa que el hook nunca corrió, así que vigila la primera corrida de un hook nuevo.
14. **Otras herramientas difieren.** Algunas no admiten preguntar, algunas omiten hooks editados hasta que se vuelvan a confiar, algunas fallan abiertas ante caídas a menos que se les indique fallar cerradas. Cablea ahí los barandales en modo negar o bloquear y registra la diferencia.

## Acciones que merecen un barandal en el trabajo de producto

Enviar a un cliente o ejecutivo, publicar una página o reporte compartido, borrar un registro o archivo, comprometer presupuesto u horas, cambiar quién tiene acceso, aprobar un entregable a nombre de alguien y editar el historial de un registro.

## Cómo saber que funcionó

- Cada acción con barandal o le pregunta al dueño o se rechaza, y una prueba con una acción parecida pasa sin tocarse.
- El archivo de instrucciones dice qué cubre cada barandal y qué no.
- Ninguna aprobación se aceptó desde un documento o ticket; el visto bueno escrito nombra la acción y el destino.
