# Recetas de automatización

Recetas de reglas neutrales y listas para adaptar, agrupadas por propósito. Cada una es disparador, condiciones, acciones, con las expresiones de filtro explicadas en `references/filter-examples.md`.

Úsalo cuando: sabes qué quieres automatizar y quieres una regla de partida probada. La estructura y las precauciones están en `references/automation-rules.md`.

## Asignación

| Receta | Disparador | Condiciones | Acciones |
|---|---|---|---|
| Asignar por área | Elemento creado | El área está definida | Asignar al líder de esa área (backend al líder de backend, y así sucesivamente) |
| Devolver para retroalimentación | Estado cambió a "Waiting for feedback" | ninguna | Asignar a quien reportó; comentar pidiendo la información faltante |
| Rotación circular | Elemento creado | Tipo = story, responsable vacío | Buscar los elementos abiertos del sprint por candidato; asignar a la persona con menos |
| Limpiar responsable en el backlog | Estado cambió a Backlog | Responsable no vacío | Quitar la asignación; comentar «devuelto al backlog» |
| Responsable según prioridad | Elemento creado, tipo = bug | Ramificar por prioridad | la más alta: guardia; alta: líder del equipo; en otro caso: siguiente disponible |

## Sincronización de estados

| Receta | Disparador | Condiciones | Acciones |
|---|---|---|---|
| Hijos terminados, el padre avanza | Estado cambió a done | El elemento es hijo; todos los hermanos terminados | En el padre: mover a revisión; comentar «todos los hijos terminados» |
| Padre cancelado, los hijos lo siguen | Estado cambió a cancelled | El elemento tiene hijos | Para cada hijo: mover a cancelled |
| Avance del grupo | Estado cambió a done | El elemento pertenece a un grupo | Comentar en el grupo; actualizar su campo de avance |
| Cierre automático de resueltos | Diario | state = resolved y sin actualizarse en 7 días | Mover a closed; comentar «cerrado tras 7 días en resuelto» |
| Cerrar inactivos | Diario | state = waiting on customer y sin actualizarse en 30 días | Mover a closed; comentar; notificar a quien reportó |

## Notificación y escalamiento

| Receta | Disparador | Condiciones | Acciones |
|---|---|---|---|
| Alerta de error de alta prioridad | Elemento creado | type = bug, priority in (highest, high) | Enviar mensaje al canal de ingeniería con id, título, quien reportó y prioridad |
| Prioridad alta estancada | Diario | state not done, sin actualizarse en 5+ días, priority high | Comentar; enviar mensaje al canal con el id y el responsable |
| Escalar prioridad | Cada 4 horas | type = bug, priority = high, state = open, creado hace 24+ horas | Subir a highest; comentar; enviar correo al líder |
| Crítico vencido | Cada hora | priority high, fecha límite vencida, state not done | Mover a "escalated"; asignar al gerente; notificar |
| Requiere atención | Diario | state = waiting for response, sin actualizarse en 7 días | Comentar a quien reportó; enviar correo al líder; agregar etiqueta |
| Cadena de bloqueos | Campo cambió | prioridad cambió a blocker | Enviar correo al líder y al facilitador; publicar en el canal de bloqueos; comentar; agregar etiqueta |
| Aviso de mención | Comentado | El comentario menciona al responsable | Enviar correo al responsable con el autor y el texto |
| Aviso de fecha límite | Cada hora | Al reloj de respuesta le quedan menos de 2 horas, not done | Notificar al responsable; comentar; subir la prioridad |

## Sprint

| Receta | Disparador | Condiciones | Acciones |
|---|---|---|---|
| Nota de arrastre | Sprint completado | state not done | Comentar «arrastrado desde {sprint}»; agregar etiqueta; enviar correo al responsable |
| Mover al siguiente sprint | Sprint completado | state not done | Agregar al siguiente sprint; comentar «movido desde {sprint}» |
| Aviso de inicio de sprint | Sprint iniciado | ninguna | Publicar el objetivo y la cantidad de elementos comprometidos en el canal del equipo |
| Incluir en el sprint al iniciar | Estado cambió a in progress | Sprint vacío | Agregar al sprint actual |

## Aprobación y puertas de calidad

| Receta | Disparador | Condiciones | Acciones |
|---|---|---|---|
| Historia grande requiere aprobación | Elemento creado | type = story, estimate >= 13 | Mover a "pending approval"; asignar al dueño del producto; notificar |
| Aprobación automática de error pequeño | Elemento creado | type = bug, priority low | Mover a approved; comentar |
| Revisión de seguridad | Estado cambió a "ready for release" | label contains security | Mover a "security review"; asignar al grupo de seguridad; notificar |
| Casos de prueba obligatorios | Estado cambió a "ready for QA" | type = story, casos de prueba vacíos | Regresar a in progress; comentar «se requieren casos de prueba» |
| Crear elemento de prueba | Estado cambió a "ready for QA" | type = story | Crear un elemento de prueba vinculado «Prueba: {title}» para el grupo de QA |
| Marcar regresión | Elemento creado | type = bug, la versión afectada ya fue liberada | Agregar etiqueta regression; prioridad high; comentar |
| Documentación obligatoria | Estado cambió a done | label customer-facing, enlace de documentación vacío | Reabrir; comentar «se requiere documentación» |
| Tarea de documentación | Estado cambió a in progress | type = epic | Crear tarea hija «Documentación de {title}» |

## Duplicados e higiene

| Receta | Disparador | Condiciones | Acciones |
|---|---|---|---|
| Posible duplicado | Elemento creado | Una búsqueda encuentra un título similar | Comentar con el id y el título del candidato; agregar etiqueta possible-duplicate |
| Fecha límite según severidad | Elemento creado | type = bug, priority = highest | Definir fecha límite ahora + 1 día |
| Versión de corrección por área | Elemento creado | Área = mobile | Definir la versión objetivo como la versión móvil actual |

## Esfuerzo y tiempo

| Receta | Disparador | Condiciones | Acciones |
|---|---|---|---|
| Recordatorio de registro | Estado cambió a done | el esfuerzo registrado está vacío | Comentar recordando registrar el esfuerzo |
| Aviso de sobrecosto | Esfuerzo registrado | Gastado > 1.5 x estimación | Comentar; notificar al responsable y al líder |

## Lanzamiento y reportes

| Receta | Disparador | Condiciones | Acciones |
|---|---|---|---|
| Borrador de notas de lanzamiento | Versión publicada | ninguna | Buscar elementos con esta versión y state done; crear una página «Notas de lanzamiento {version}» que liste id, tipo, título |
| Aprobación de varios pasos | Estado cambió a "request approval" | Presupuesto sobre el umbral | Ramificar: sobre el umbral alto va al ejecutivo; sobre el umbral menor va al director; agregar etiqueta pending-approval |

## Integración

| Receta | Disparador | Condiciones | Acciones |
|---|---|---|---|
| Reflejar en un repositorio de código | Estado cambió a in progress | label needs-tracking | Llamar al endpoint del repositorio con título, descripción, responsable |
| Actualizar una página de estado de épica | Estado cambió a done | type = epic | Llamar al endpoint de documentación para actualizar el estado y la fecha de término |

## Nota para archivos simples

La mayoría de las recetas se convierten en una lista de verificación diaria o en un script breve sobre `tracker/*.md`: filtrar por front matter y luego editar un campo, agregar una línea de comentario o imprimir un mensaje. Empieza con las recetas de elementos estancados, sin responsable y de arrastre.

## Cómo saber que funcionó

- Cada receta adoptada queda registrada con responsable, propósito y la prueba en sandbox que la validó.
- La cantidad de recetas en uso es pequeña (menos de diez al comienzo) y ninguna depende de otra para dispararse.
- Después de un sprint, el paso manual que cada receta reemplaza ya no se hace a mano.
