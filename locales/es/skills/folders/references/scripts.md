# Script: folder_standard.py

Solo biblioteca estándar, sin red. Se corre como `python -I skills/folders/scripts/folder_standard.py <comando> --help`.

| Comando | Hace | ¿Escribe? |
|---|---|---|
| `plan --product NAME [--initiative NAME ...] [--lang en o es]` | Imprime el árbol | No |
| `plan ... --dest DIR --apply --confirm` | Crea las carpetas y `INDEX.md`; se niega si el destino no está vacío | Sí, solo con ambas banderas |
| `audit ROOT [--stale-days 90] [--inbox-days 7] [--json]` | Revisa nombres, profundidad, IDs duplicados, cobertura del índice, antigüedad del inbox e iniciativas inactivas | No |
| `next-id ROOT --parent 11` | Siguiente ID libre en la categoría 11 (`11.09`) | No |
| `next-id ROOT --area 10` | Siguiente categoría libre en el área 10 (`12`) | No |

El código de salida 1 de `audit` significa que hay errores. El script nunca mueve, renombra ni borra nada.

## Cómo saber que funcionó

- `plan` sin `--apply` imprime un árbol y no crea nada.
- `audit` sobre una carpeta creada con `plan --apply` reporta 0 errores.
- `next-id` devuelve un ID que ninguna carpeta usa.
