# Script: folder_standard.py

Standard library only, no network. Run it as `python -I skills/folders/scripts/folder_standard.py <command> --help`.

| Command | Does | Writes? |
|---|---|---|
| `plan --product NAME [--initiative NAME ...] [--lang en or es]` | Prints the tree | No |
| `plan ... --dest DIR --apply --confirm` | Creates the folders and `INDEX.md`; refuses a non-empty target | Yes, only with both flags |
| `audit ROOT [--stale-days 90] [--inbox-days 7] [--json]` | Checks names, depth, duplicate IDs, index coverage, inbox age, stale initiatives | No |
| `next-id ROOT --parent 11` | Next free ID in category 11 (`11.09`) | No |
| `next-id ROOT --area 10` | Next free category in area 10 (`12`) | No |

Exit code 1 from `audit` means there are errors. The script never moves, renames or deletes anything.

## How you can tell it worked

- `plan` without `--apply` prints a tree and creates nothing.
- `audit` on a folder created by `plan --apply` reports 0 errors.
- `next-id` returns an ID no folder uses.
