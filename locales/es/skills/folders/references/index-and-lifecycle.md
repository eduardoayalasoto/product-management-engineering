# Índice, inbox, archivo y auditoría

Cómo se mantiene cierta la estructura con el tiempo. Úsalo cuando: configuras `INDEX.md`, haces la limpieza semanal, cierras una iniciativa o auditas una carpeta.

## INDEX.md

Una tabla en la raíz del producto (`assets/index.md`) que lista cada categoría y cada carpeta con ID. Conserva los encabezados exactamente: `ID | Folder | Owner | Status | Last review`. Estados: `active`, `paused`, `closing`, `archived`. La auditoría lee la primera columna, así que un ID que falta en el índice es un error y un ID indexado sin carpeta es una advertencia.

Los responsables son roles o nombres que da el usuario; nunca inventes uno: escribe `[pending: assign]`.

## Cada semana

1. Vacía `00-inbox`: cada elemento recibe una carpeta con ID, o se lista para borrarlo.
2. Revisa las filas de `INDEX.md` cuya última revisión supere el ciclo de revisión (por defecto 90 días) y pide al responsable que confirme o archive.

## Archivar

Una iniciativa es candidata cuando su meta se cumplió o se canceló, o cuando lleva 90 días sin cambios (la auditoría la lista). Pasos:

1. Confirma el cierre con el responsable; guarda la evidencia de cierre (`/pm:records`).
2. Propón el movimiento `10-proyectos/1N-<nombre>` a `90-archivo/1N-<nombre>` y las filas del índice en `archived`.
3. Tras la aprobación, mueve. Los IDs no se reutilizan, así que las referencias antiguas siguen siendo válidas.
4. El contenido archivado es de solo lectura; para reabrir, crea una iniciativa nueva y enlaza la anterior.

## Auditoría

Córrela en cada hito y antes de un reporte: `python -I scripts/folder_standard.py audit <raiz>`.

- Errores: nombres fuera de la convención, IDs duplicados, profundidad mayor a cuatro, IDs ausentes del índice, falta de `INDEX.md`.
- Advertencias: archivos sueltos en la raíz, subcarpetas dentro de un ID, inbox antiguo, iniciativas inactivas.

Los hallazgos pasan a ser elementos de la cola cuando corre el orquestador (`/pm:orchestration`).

## Cómo saber que funcionó

- `audit` termina con 0 y cada advertencia tiene un responsable o una fecha para resolverse.
- Cada iniciativa archivada tiene su registro de cierre y las filas del índice en `archived`.
- El inbox no tiene ningún elemento de más de una semana.
