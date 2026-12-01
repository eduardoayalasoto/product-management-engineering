# Paquete de traspaso entre roles

El contenido fijo de lo que un rol le pasa al siguiente, con ejemplos a lo largo de la cadena de un proyecto y las reglas para aceptar uno. Úsalo cuando un rol termina una etapa y otro empieza, o cuando llega un traspaso y debes decidir si lo recibes.

## Qué debe contener un paquete

| Campo | Contenido |
|---|---|
| De / A | Nombres de roles, nunca de personas; la fecha |
| Contexto | Objetivo del proyecto y la decisión que esta etapa alimenta, en pocas líneas |
| Entregables | Cada uno con su ubicación (ruta de archivo o fila del registro) y su estatus |
| Decisiones tomadas | Qué se decidió, por quién (rol), dónde está registrado |
| Preguntas abiertas | Cada una con responsable y fecha, o `[pending: confirm with <role>]` |
| Siguiente acción | Un paso concreto para quien recibe, con fecha de vencimiento |
| Evidencia | Qué prueba que los entregables existen y funcionan: archivo revisado, conteo de filas del registro, una prueba o verificación que se ejecutó; lo que no se verificó, dicho con claridad |

Un paquete sin evidencia es una afirmación, no un traspaso.

## Ejemplos a lo largo de la cadena

**Acta de constitución, de `senior-pm` a `scrum-master`**
- Contexto: lanzamiento de una funcionalidad, 8 semanas, presupuesto fijo, sprints de 2 semanas.
- Entregables: archivo del acta; mapa de interesados; RACI; fila de `budget` con total y cronograma; primeras filas en `risks` y `assumptions`.
- Decisiones: criterio de éxito con medida y fecha (por ejemplo, una tasa de adopción tres meses después del lanzamiento); equipo y cadencia.
- Abierto: capacidad por persona para el sprint 1.
- Siguiente acción: planear el sprint 1 cuando la configuración esté lista.
- Evidencia: acta releída; `registry_list` muestra las filas.

**Acta de constitución, de `senior-pm` a `access-admin`**
- Entregables: lista del equipo y de interesados con roles. Siguiente acción: matriz de accesos y listas de verificación de onboarding. Evidencia: ruta del archivo RACI.

**Configuración del sistema, de `access-admin`, `tracker-admin`, `docs-curator`, `template-librarian` en adelante**
- `access-admin`: ubicación de la matriz, grupos, método de inicio de sesión, solicitudes de credenciales abiertas (con filas de dependencia).
- `tracker-admin`: flujo de trabajo, campos, tablero, definiciones de métricas, ubicación del seguimiento en archivos planos o la especificación para el dueño de la herramienta.
- `docs-curator`: índice del espacio de documentación, dónde van las notas de reuniones y las páginas de sprint.
- `template-librarian`: lista de plantillas con versiones y ubicaciones.
- Evidencia de cada uno: qué se abrió o se listó. Siguiente acción para todos: avisar a `scrum-master` "listo".

**Planeación del sprint, de `scrum-master` a `senior-pm` y `tracker-admin`**
- Entregables: fila del sprint en `sprints`, página de planeación, historias con estimaciones.
- Decisiones: total frente a la capacidad (por ejemplo, 21 frente a 20) y la elección que hizo el dueño.
- Siguiente acción para `tracker-admin`: cargar el sprint en el gestor. Evidencia: totales recalculados a partir de la lista de historias.

**Stand-ups, de `scrum-master` a `senior-pm` (escalamiento)**
- Contexto: un bloqueo abierto más allá de la antigüedad acordada, fuera del alcance del equipo (por ejemplo, una credencial que el equipo no puede obtener).
- Entregables: fila de `impediments` con responsable y antigüedad, la petición, la fecha límite, el plan alterno.
- Siguiente acción: contactar al interesado que puede liberarlo. Paquete de retorno: nota de resolución y fecha, para poder cerrar la fila.

**Review y retro, de `scrum-master` a `senior-pm`, `docs-curator`, `tracker-admin`**
- Entregables: velocidad (puntos completados de los sprints cerrados), página de retroalimentación, página de retro, acciones cada una con responsable y fecha.
- Las acciones para otros roles van como paquetes separados, uno por receptor.

**Reporte ejecutivo, de `tracker-admin` y `scrum-master` a `senior-pm`**
- Entregables: métricas extraídas con fuente y fecha; tendencia de velocidad; `budget` gastado frente al total; tiempo transcurrido frente al cronograma; riesgos abiertos.
- Evidencia: cada cifra cita una fila del registro o un archivo.

**Cierre, de `senior-pm` a `docs-curator`, `template-librarian`, `access-admin`**
- Entregables: resultado frente al plan, lecciones aprendidas, configuración del seguimiento de beneficios.
- Siguientes acciones: archivar e indexar (documentación), cambios de plantillas a partir de las lecciones (bibliotecario), revocar accesos y transferir la propiedad (accesos).

## Reglas de aceptación

1. Abre los entregables en las ubicaciones indicadas antes de aceptar; uno faltante rechaza el paquete.
2. Vuelve a ejecutar o recalcula tú mismo una verificación clave (un total, un conteo de filas, un enlace).
3. Separa las correcciones que puedes hacer de las decisiones que solo el dueño puede tomar; envía estas últimas como decisiones.
4. Responde dentro de la cadencia: aceptar, aceptar con cambios o rechazar con la razón.
5. Un paquete rechazado regresa al remitente con los elementos faltantes listados, no se corrige en silencio.

## Cómo registrarlo

Agrega una entrada por traspaso con `log_append` (o al archivo de bitácora del proyecto): fecha, de, a, entregables, estatus (`accepted`, `accepted with changes`, `rejected`), evidencia revisada por quien recibe. Pon arriba del archivo del paquete una línea de estatus con fecha cuando lo recibas. No edites el texto del remitente; agrega una sección.

## Cómo saber que funcionó

- Cada paquete de la bitácora tiene los siete campos llenos o marcados como pendientes con un rol.
- Cada paquete aceptado cita evidencia que inspeccionó quien recibe, no el reporte del remitente.
- Ningún entregable listado en un paquete falta en su ubicación.
- Las acciones para otros roles salieron de la retro como paquetes separados con responsable y fecha.
