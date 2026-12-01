# Gobernanza de plantillas

Modelo operativo para una biblioteca de plantillas: quién es responsable de qué, cómo se propone, cambia y retira una plantilla, qué umbrales de uso desencadenan una acción y el calendario de revisión.

Úsalo cuando: la biblioteca pasa de unas diez plantillas, las plantillas se alejan de la práctica real, o debes decidir si conservar, rehacer o retirar una. El diseño está en `references/template-design-patterns.md`.

## Roles

| Rol | Cantidad | Funciones |
|---|---|---|
| Responsable de la plantilla | Uno por plantilla | Revisa el uso cada trimestre; retira las plantillas con menos de 5 usos en 90 días; responde a solicitudes de cambio en un plazo de 14 días; cada trimestre abre tres páginas construidas con la plantilla y las compara con la práctica actual; escala al comité cuando un cambio afecta a más de 50 usuarios |
| Custodio de plantillas | Uno por equipo o dominio | Conteo de uso mensual; señala las plantillas en las que más del 30% de los usuarios elimina o edita mucho una sección; recopila y clasifica los comentarios, etiquetando las solicitudes como "template-change" y enlazando la plantilla |
| Comité de plantillas | De tres a cinco personas, cuando hay 20 o más plantillas | Se reúne cada trimestre (45 minutos); revisa propuestas, resuelve conflictos, señala duplicados; aprueba cuando la plantilla sirve a más de un equipo y se traslapa con una existente en no más del 60%; publica una página trimestral de salud |

Asignación: las plantillas de ingeniería al líder de ingeniería con un ingeniero sénior como custodio; las de producto al responsable de producto; las de reuniones al líder de operaciones; las de proyectos a la oficina de proyectos; las de personas al líder de personas; las de toda la empresa al líder de operaciones con el comité como custodio.

## Plantilla nueva

1. Solicitud: nombre, propósito, audiencia, por qué las existentes no bastan, borrador, responsable propuesto.
2. Revisión: ¿duplicada? ¿alcance adecuado? ¿se siguen los estándares de diseño? ¿la necesita más de un equipo?
3. Piloto con un grupo pequeño durante dos a cuatro semanas; itera.
4. Lanzamiento: publica, anuncia, agrega al índice, capacita si hace falta.
5. Monitorea la adopción en los primeros 30 días y ajusta.

## Cambio

1. Cualquiera lo solicita mediante un comentario, un elemento etiquetado o un mensaje al responsable.
2. El responsable evalúa el impacto en los documentos existentes, la alineación y el esfuerzo.
3. Redacta el cambio, revísalo con uno o dos usuarios frecuentes, sube la versión, escribe el registro de cambios.
4. Anuncia.

| Impacto | Ejemplos | Decide | Aviso |
|---|---|---|---|
| Bajo | Erratas, instrucciones más claras, sección opcional | Responsable | Registro de cambios el mismo día |
| Medio | Nueva sección obligatoria, variables renombradas, componentes cambiados | Responsable más un revisor | Canal del equipo, una semana |
| Alto | Eliminar secciones de plantillas muy usadas, fusionar o dividir, nuevos estándares | Comité | Mensaje, reunión y guía de migración, de dos a cuatro semanas |

## Obsolescencia

Declara obsoleta una plantilla cuando una mejor la reemplaza, el proceso se retira, no hubo uso en seis meses, o duplica a otra.

1. El responsable propone con un motivo.
2. Anuncia con 30 días de anticipación; márcala DEPRECATED arriba y apunta al reemplazo.
3. Transición de 30 días: sigue disponible, el trabajo nuevo usa el reemplazo.
4. Archivo: retírala de la lista activa, conserva para referencia.
5. 90 días después confirma que no hay uso; agrégala a la limpieza anual si de verdad no se usa.

## Umbrales de uso

| Métrica | Saludable | Señalada | Retirar |
|---|---|---|---|
| Páginas o elementos creados por mes | Más de 10 | 3 a 10 | Menos de 3 durante dos trimestres |
| Usuarios distintos por mes | Más de 5 | 2 a 5 | 0 o 1 durante 90 días |
| Tasa de eliminación de secciones | Menos de 10% | 10 a 30% | Más de 30% (la plantilla no encaja) |
| Días hasta el primer uso de una plantilla nueva | Menos de 7 | 7 a 30 | Más de 30 (relanzar o replantear) |

Cuenta el uso con una etiqueta como "template-<name>" en las páginas creadas: creadas en los últimos 30 días para el uso mensual; creadas hace 90 días pero ninguna desde entonces para las inactivas. Con archivos simples, cuenta los archivos que llevan el nombre de la plantilla en su encabezado.

## Estándares de calidad

Contenido, aprobado o reprobado:

- [ ] Cada sección tiene texto de marcador de posición que muestra el contenido esperado
- [ ] Ninguna sección se refiere a un proceso, herramienta o equipo que ya no existe
- [ ] Cada filtro incrustado devuelve resultados (prueba cada trimestre)
- [ ] Los enlaces funcionan
- [ ] Se muestra bien en la vista previa de escritorio y móvil

Fallas: dice «actualiza el tablero» cuando el equipo usa otra herramienta; tiene una sección de firma para un rol que no existe; un marcador de posición dice «agrega contenido aquí» sin ninguna guía.

Estructura:

- [ ] Encabezado: responsable, versión, estado (activa, obsoleta, borrador), fecha de última revisión
- [ ] Lista de contenido con cuatro o más secciones
- [ ] Historial de cambios al final
- [ ] Marcadores de posición visualmente distintos

Disparadores de mantenimiento: sin revisar en 90 días, el responsable recibe un elemento; tres comentarios sin resolver, escalar al comité; bloque roto detectado, se avisa al responsable el mismo día.

## Calendario de revisión

| Cadencia | Quién | Hace |
|---|---|---|
| Trimestral | Responsable | Métricas, comentarios, exactitud, enlaces, subir la versión |
| Semestral | Comité | Catálogo completo, vacíos, traslapes, cumplimiento de estándares, plan |
| Anual | Dirección, 60 minutos | Estadísticas del catálogo; las cinco más adoptadas; las cinco menos adoptadas (retirar, rehacer, recapacitar); vacíos solicitados; retrospectiva del propio marco. Resultado: una página de salud en una semana |

## Por dónde empezar

Comienza con cinco a diez plantillas esenciales (notas de reunión, registro de decisión, plan de proyecto, retrospectiva, reporte de estado), nombra responsables, define estándares básicos, revisa a los 90 días y formaliza la gobernanza cuando haya más de 20.

## Cómo saber que funcionó

- Cada plantilla tiene un responsable nombrado, una versión, un estado y una fecha de última revisión dentro de los últimos 90 días.
- Existen las cifras de uso más recientes y cada plantilla señalada o en el rango de retiro tiene una decisión.
- Una plantilla obsoleta muestra su aviso y su reemplazo.
