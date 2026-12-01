---
name: measure-operate
description: "Úsala al definir cómo un producto demostrará que es útil después del lanzamiento, o al planear el traspaso. Cubre los tipos de métrica (estrella del norte, adopción, calidad, resultado de negocio, entrega) con fuente, dueño, frecuencia y umbrales, el plan de adopción, la operación (propiedad, soporte, incidentes, datos, cambios, soporte posterior a la entrega), la lista de verificación de cierre o transferencia y las lecciones aprendidas."
---

# Medición y operación

Un producto no termina en el lanzamiento: ahí empieza a demostrar si funciona. Aquí es donde más a menudo faltan las definiciones.

## Métricas

| Tipo | Pregunta | Ejemplos |
|---|---|---|
| **Métrica estrella del norte** (la mejor señal de que el producto entrega valor) | ¿Qué número, si sube, muestra que los usuarios reciben el valor prometido? | Decisiones tomadas con el producto por semana; reportes que ya no se arman a mano |
| **Adopción** | ¿Quién lo usa y con qué frecuencia? | Usuarios activos por área; sesiones por usuario; áreas sin uso |
| **Calidad** | ¿Funciona cuando se necesita? | Disponibilidad; errores; tiempo de carga; frescura de los datos |
| **Resultado de negocio** | ¿Cambió algo que le importa a la organización? | Costo evitado; tiempo ahorrado; mejores decisiones |
| **Entrega** | ¿Estamos entregando al ritmo planeado? | Hitos a tiempo; dependencias a tiempo; riesgos que se materializaron sin registro previo |

Cada métrica lleva una fuente de datos, un dueño, una frecuencia de medición y umbrales para "bueno", "vigilar" y "malo". Una métrica sin umbral no es un criterio.

## Plan de adopción

Antes del lanzamiento: quiénes son los primeros usuarios, cómo se capacitan, qué los hace volver, cómo reportan problemas y qué señal indica que alguien dejó de usarlo. Después del lanzamiento: mide la adopción por área y habla con quienes no lo usan.

## Operación

| Tema | Qué se define |
|---|---|
| Propiedad | Quién es dueño del producto después de la entrega y quién lo opera |
| Soporte | Canal, horario, tiempo de respuesta y escalamiento |
| Incidentes | Cómo se detectan, quién decide, cómo se comunican, cómo aprende el equipo (revisión sin culpas) |
| Datos | Frescura esperada, qué pasa si una carga falla, quién avisa |
| Cambios | Cómo se solicita y se prioriza una mejora (`/pm:definition`) |
| Soporte posterior a la entrega | Qué incluye el periodo posterior a la entrega, hasta cuándo y qué se transfiere al cierre |

## Cierre o transferencia

Lista lo que se entrega: documentación vigente, accesos de administrador, registros (riesgos abiertos, decisiones, dependencias) y quién los recibe. Lo que no se transfiere se archiva con fecha.

## Lecciones aprendidas

Al cerrar un hito o el producto, haz una retrospectiva de lo que funcionó y lo que no. Las lecciones que aplican a otros productos pasan a las skills o al perfil en lugar de quedarse en minutas de reuniones.

## Fin de vida

Retirar un producto o una funcionalidad es su propio procedimiento: preparación, una secuencia de interesados, habilitación interna, el mensaje al cliente, manejo de datos y accesos y verificaciones de cierre. Un ejercicio de riesgos previo al lanzamiento está en `/pm:risks`.

## Referencias

| Archivo | Úsalo cuando |
|---|---|
| `references/adoption-and-launch-metrics.md` | Defines la estrella del norte, el embudo de adopción, las métricas de la ventana de lanzamiento y los barandales antes del lanzamiento |
| `references/post-launch-review.md` | Llega la fecha de revisión posterior al lanzamiento, cierra un hito o las lecciones deben volverse un cambio duradero |
| `references/end-of-life.md` | Se retira un producto, funcionalidad o integración, o cierra un proyecto y el producto deja de operarse |
| `references/uptime-monitoring.md` | Configuras monitoreo externo, health checks, heartbeats de tareas, rutas de alerta y reportes de estado honestos |
| `references/project-closure.md` | Cierras un proyecto: lista de verificación, resultado frente al plan, traspaso, archivo, lecciones aprendidas |
| `references/benefits-tracking.md` | Das seguimiento a las métricas de éxito a 30, 60 y 90 días del lanzamiento frente a las metas del acta constitutiva |

## Skills relacionadas

`/pm:quality-launch` para la compuerta de lanzamiento y las notas de versión, `/pm:records` para los registros que se entregan al cierre, `/pm:cadence` para la ceremonia de retrospectiva.

## Cómo saber que funcionó

- El producto tiene una métrica estrella del norte con umbral y dueño.
- Existe un plan de adopción antes del lanzamiento.
- Existe un dueño nombrado de la operación.
- Una definición escrita indica qué incluye el soporte posterior a la entrega y cuándo termina.
