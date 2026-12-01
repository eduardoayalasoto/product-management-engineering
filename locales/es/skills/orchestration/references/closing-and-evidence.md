# Cierre y evidencia

Cómo se cierra un elemento contra los criterios propios de la skill y qué cuenta como prueba. Úsalo cuando el resultado de una skill esté listo y debas decidir: cerrado, parcialmente cerrado o todavía en ejecución.

## La regla

Cada skill termina con `## Cómo saber que funcionó`. Esos puntos son sus criterios de cierre. Léelos (`skill_criteria` los devuelve; si no, abre el SKILL.md). El elemento se cierra solo cuando se cumple cada punto y cada uno tiene evidencia.

## Niveles de evidencia

Desde `/pm:records`:

| Nivel | Significado | ¿Permite cerrar? |
|---|---|---|
| E0 | De memoria o heredado de otro informe | No |
| E1 | En un documento del proyecto, sin corroborar | Sí para un entregable en borrador, si el punto solo dice «existe y está completo» |
| E2 | Una segunda fuente o la nota de la reunión coincide | Sí |
| E3 | Verificado directamente: archivo abierto, filas listadas, verificación ejecutada | Sí; es el preferido |

Las compuertas (calidad, lanzamiento) y todo lo que se informe fuera del equipo necesitan E2 o mejor.

## Qué cuenta como evidencia según el tipo de skill

| Tipo | Ejemplos | Evidencia típica |
|---|---|---|
| Skills de documento (`/pm:definition`, `/pm:strategy`, `/pm:project-management`) | Acta de constitución, plan, brief | Ruta del archivo releída; cada sección requerida presente |
| Skills de registro (`/pm:risks`, `/pm:dependencies`, `/pm:records`) | Filas | Salida de `registry_list`; ninguna fila sin dueño, fecha ni plan |
| Skills de ceremonia (`/pm:cadence`, `/pm:scrum`) | Planeación, revisión | El archivo de la ceremonia y las filas de registro actualizadas que nombra |
| Skills de configuración (`/pm:work-system-setup`, `/pm:access-control`) | Tablero, matriz | Lo que se abrió o se listó; solicitudes abiertas como dependencias |
| Skills de verificación (`/pm:quality-launch`) | Lista de verificación, preparación | Cada punto verificado con su fuente; fallas listadas |
| Skills de informes (`/pm:stakeholders`, `/pm:writing`) | Borrador de informe | El archivo del borrador; cifras rastreadas a sus fuentes; no enviado |

## Pasos para cerrar

1. Enumera los puntos de la skill en la nota del elemento.
2. Para cada uno, escribe qué lo prueba (ruta, fila, verificación) y su nivel.
3. Si todos se cumplen: llena Evidencia de cierre y Cerrado el, pasa el estado a Cerrado (primero la vista previa).
4. Ejecuta la entrada de auditoría de ese elemento (`references/compliance-audit.md`).

## Cierre parcial

Si algunos puntos no se cumplen: mantén el elemento En ejecución, escribe los puntos pendientes y lo que se necesita. Si la parte faltante puede esperar, cierra el elemento y pon en cola un elemento de seguimiento para el resto, con `Depende de` definido cuando el orden importe. Si todos los puntos pendientes necesitan a alguien más, cierra el elemento con los criterios que sí se cumplen y abre UN elemento de seguimiento por skill que agrupe todos los criterios pendientes (no uno por criterio), Bloqueado con el bloqueador nombrado. Nunca cierres diciendo «casi terminado».

Si un elemento anterior está Bloqueado, un elemento que depende de él puede reapuntarse a los elementos que realmente lo condicionan; registra el cambio en las Entradas del elemento dependiente.

## Reabrir

Reabre cuando evidencia posterior contradiga el cierre, una decisión cambie el resultado o la auditoría no encuentre evidencia. Pasa el estado a En ejecución, conserva la evidencia anterior con su fecha y registra el motivo.

## Registrar el cierre

En la fila de la cola: Evidencia de cierre como `<ruta o fila> | E<nivel> | <qué se verificó>`, Cerrado el, Dueño. Si el cierre cambia un plan, un hito o un registro, propágalo (`/pm:records`) y regístralo (`log_append`) después de la aprobación.

## Cómo saber que funcionó

- Cada fila Cerrada nombra una ruta o fila y un nivel de evidencia E1 o superior, E2 o superior para las compuertas.
- Cada uno de los puntos de cierre de la skill está contabilizado en la nota de la fila.
- Ningún elemento se cerró solo con una afirmación.
- Las filas reabiertas mantienen visible su evidencia anterior.
