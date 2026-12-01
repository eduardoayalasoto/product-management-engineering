# Recorrido de un escenario: el lanzamiento de una funcionalidad en seis fases

Un mapa fase por fase de un lanzamiento de funcionalidad de 8 semanas (seis roles, traspasos entre ellos) sobre este plugin: comando, agente, herramientas MCP, registros, salida y compuerta. Úsalo cuando quieras ejecutar un proyecto completo de punta a punta, o ver qué verifica el plugin por sí mismo y qué depende de que el modelo siga las skills.

## El escenario en breve

Un lanzamiento de funcionalidad con presupuesto fijo, 8 semanas, sprints de 2 semanas, un equipo pequeño y un criterio de éxito (una tasa de adopción tres meses después del lanzamiento). Los roles se asignan a agentes: el PM sénior a `senior-pm`, el scrum master a `scrum-master`, el experto en el gestor a `tracker-admin`, el experto en documentación a `docs-curator`, el administrador de accesos a `access-admin`, el creador de plantillas a `template-librarian`. Cada transición usa un paquete de traspaso (`/pm:delegation`, la referencia del paquete de traspaso de `/pm:delegation` en esa skill). Todo funciona sobre archivos Markdown; las herramientas son adaptadores opcionales.

## Fase 1: inicio

| Elemento | Detalle |
|---|---|
| Comando | `/pm:profile-setup`, luego `/pm:start` |
| Agente | `senior-pm` |
| Skills | `/pm:definition`, `/pm:strategy`, `/pm:stakeholders`, `/pm:budget` |
| Herramientas MCP | `pm_diagnose`, `registry_add`, `log_append` |
| Registros | `budget` (total, cronograma), `risks`, `assumptions` |
| Salida | Acta de constitución, mapa de interesados, RACI, traspaso a `scrum-master` |
| Compuerta | El criterio de éxito tiene una medida y una fecha; el presupuesto tiene un total y un cronograma; el traspaso tiene los siete campos |

## Fase 2: configuración del sistema

| Elemento | Detalle |
|---|---|
| Comando | `/pm:work-system-setup`, `/pm:access-control` |
| Agentes | `access-admin`, luego `tracker-admin`, `docs-curator`, `template-librarian` |
| Herramientas MCP | `registry_list`, `registry_add` (solicitudes de credenciales como `dependencies`), `log_append` |
| Registros | `dependencies`, `changes` |
| Salida | Matriz de accesos y listas de verificación de onboarding; flujo de trabajo, campos, tablero, automatización, definiciones de métricas; índice de documentación; conjunto de plantillas |
| Compuerta | Cuatro traspasos de "listo" aceptados; cada uno cita lo que se abrió o se listó |

## Fase 3: sprint 1

| Elemento | Detalle |
|---|---|
| Comando | `/pm:cadence` (planning, luego daily) |
| Agente | `scrum-master`; `senior-pm` para escalamiento |
| Skills | `/pm:capacity-changes`, `/pm:dependencies`, `/pm:risks` |
| Herramientas MCP | `registry_add` y `registry_update` para `sprints` e `impediments`, `progress_read`, `log_append` |
| Registros | `sprints`, `impediments`, `dependencies` |
| Salida | Meta del sprint, historias con estimaciones, líneas del daily, traspaso de escalamiento y nota de resolución |

**Revisión de capacidad.** Las historias suman 21 puntos contra una capacidad de 20. El plan debe declarar el exceso, mostrar las opciones (mover una historia, recortar alcance, aceptar el riesgo) y registrar la elección del dueño. Nunca se recorta en silencio.

**Escalamiento de un bloqueo al día 3.** Un bloqueo (una credencial que el equipo no puede obtener) se registra como una fila de `impediments` con responsable y antigüedad el día 3, se entrega a `senior-pm` con la petición, la fecha límite y el plan alterno, y se cierra con una línea de resolución con fecha cuando se libera. La fila de `dependencies` de la credencial se cierra con él.

Compuerta: la fila del sprint tiene meta, puntos planeados, capacidad; cada bloqueo tiene responsable y antigüedad; todo escalamiento tiene una entrada de resolución.

## Fase 4: review y retrospectiva

| Elemento | Detalle |
|---|---|
| Comando | `/pm:cadence` (review, retro) |
| Agentes | `scrum-master`, `docs-curator`, `template-librarian` para la plantilla de retro |
| Herramientas MCP | `registry_update` (`sprints`: puntos completados), `progress_read`, `meetings_log`, `log_append` |
| Registros | `sprints`, `risks`, `changes` |
| Salida | Página de retroalimentación de la demo, velocidad (completado sobre planeado, por ejemplo 20 de 21), página de retro, acciones con responsable y fecha, paquetes para otros roles |
| Compuerta | La velocidad se calcula a partir de los puntos de sprints cerrados; cada acción tiene un responsable y una fecha |

## Fase 5: reporte de mitad de proyecto

| Elemento | Detalle |
|---|---|
| Comando | `/pm:stakeholders` (reporte), `/pm:analytics` |
| Agentes | `tracker-admin` (extracción), `senior-pm` (reporte) |
| Herramientas MCP | `weekly_data`, `progress_read`, `registry_list`, `matrix_read` |
| Registros | `budget`, `sprints`, `risks` |
| Salida | Borrador del reporte ejecutivo, nunca enviado |

**Revisión de presupuesto.** El reporte declara juntos lo gastado, el total y el tiempo transcurrido frente al cronograma (por ejemplo, la mitad gastada en la semana 4 de 8). Lo gastado sin el total o sin el tiempo transcurrido está incompleto. Un ritmo de gasto por delante del cronograma se marca con su causa primero.

Compuerta: cada cifra cita una fila del registro o un archivo; el estatus coincide con la evidencia.

## Fase 6: cierre y beneficios

| Elemento | Detalle |
|---|---|
| Comando | `/pm:measure-operate`, `/pm:records` |
| Agentes | `senior-pm`, luego `docs-curator`, `template-librarian`, `access-admin` |
| Herramientas MCP | `registry_update` (cerrar filas), `log_append`, `weekly_data` |
| Registros | todos, cerrados o trasladados con responsable |
| Salida | Resultado frente al plan, lecciones aprendidas, lista de archivo, cambios de plantillas, lista de revocación de accesos, configuración del seguimiento de beneficios |

**Revisión de beneficios a 3 meses.** El criterio de éxito del acta de constitución se vuelve a medir tres meses después del lanzamiento con la misma medida, fuente y umbral. El resultado se registra como cumplido, no cumplido o `[pending: measurement]`, y se compara con el acta de constitución, no con una meta nueva.

Compuerta: ninguna fila de registro queda sin responsable y plan; la revisión de beneficios tiene fecha, medida y fuente.

## Qué se verifica automáticamente

La prueba automatizada `tests/test_scenario.py` verifica solo lo que el código puede comprobar:

- Los agentes existen con el frontmatter requerido y dentro de los límites de tamaño.
- Los registros nombrados aquí (`budget`, `sprints`, `impediments`, `risks`, `dependencies`, `assumptions`, `changes`) pueden listarse y ampliarse mediante las herramientas del registro.
- La aritmética de capacidad (21 contra 20) y la velocidad a partir de los puntos de sprints cerrados, donde la prueba los implementa.
- Los archivos de referencia existen, llevan las secciones requeridas y están enlazados desde su skill.

Todo lo demás depende de que el modelo siga las skills: declarar con claridad el exceso de capacidad, escalar al día 3 con petición y fecha límite, mostrar juntos lo gastado, el total y el cronograma, negarse a enviar, previsualizar antes de escribir y proponer la revisión a 3 meses. Revisa esto leyendo la salida contra las compuertas de arriba.

## Cómo saber que funcionó

- Cada una de las seis fases terminó con un traspaso aceptado o una compuerta registrada, no con un "listo" verbal.
- El exceso de capacidad, el escalamiento del día 3, el trío del presupuesto y la revisión a 3 meses aparecen cada uno en un archivo o en una fila de registro.
- Cada afirmación del reporte ejecutivo cita una fuente, y no se envió nada.
- Puedes nombrar qué verificaciones pasaron en `tests/test_scenario.py` y cuáles revisaste a mano.
