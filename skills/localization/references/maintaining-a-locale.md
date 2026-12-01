# Maintaining a locale

Purpose: keeping a translation honest over time, since the English source keeps changing.
Use it when: the English files changed, `status` shows stale or missing files, or you are about to publish or hand over a locale.

## Routine

1. **Find the drift:** `python scripts/i18n.py status <code> -v` lists stale files (the English changed after the last `stamp`), missing files (new in English), and extra files (translation without a source).
2. **Plan only the delta:** `python scripts/i18n.py tasks <code>` batches just the missing and stale files. A stale `SKILL.md` is usually a changed References table: a small edit, not a full retranslation, when only rows were added.
3. **Translate and check:** apply `references/translation-rules.md`, then `python scripts/i18n.py check <code>`.
4. **Stamp** the files that now match the English: `python scripts/i18n.py stamp <code>`. Never stamp a file you did not review: the stamp is a claim that the translation is current.
5. **Remove extras:** a translation whose source is gone is deleted.

## Gating a release

| Gate | Command | Passes when |
|---|---|---|
| Structure | `i18n.py check <code>` | No problems |
| Freshness | `i18n.py status <code> --strict` | Exit code 0: nothing missing or stale |
| Runtime | `registry_list` on each translated register template | The example rows are read |

A locale can be published while incomplete: `install` falls back to English per file. Say the coverage in the locale's README and in `meta.json` (`status`).

## Who translates

People, or the `translator` agent briefed with one batch from `tasks`. Whoever translates, a second reader (person or assistant that did not translate) samples a batch per release against the English: meaning, links, headers, and tone against the voice guide.

## How you can tell it worked

- After a change in English, the delta is translated within the release, `status --strict` exits 0 and the stamp is updated.
- No translated file is stamped without having been checked.
- The locale's coverage and status are stated where users can see them.
