# Translation rules

Purpose: the rules a translator follows so a localized skill behaves exactly like the English one, and so software can still parse what it must.
Use it when: translating files, briefing a person or an agent, or reviewing a translation.

## Rules

1. **Translate meaning, not words.** Natural, professional prose in the target language; address the reader the way the profile's voice guide says (for example informal "you" in Spanish). Keep structure, tables, lists, formulas, numbers and examples. Do not summarize, drop or add content.
2. **Frontmatter.** Keep `---`, `name:`, `description:`, `---`. Translate only the description: at most 1024 characters, double quotes, no unescaped inner double quotes (use typographic quotes inside).
3. **Closing section.** Every `SKILL.md` and every reference ends with the locale's closing heading from `meta.json`, followed by its checkable bullets. Software reads those bullets as the skill's closing criteria.
4. **Links stay.** `/pm:` commands, `references/<file>.md`, `assets/<file>.md` and `scripts/<file>` keep their exact spelling: file names are never translated.
5. **Placeholders stay.** `{{PROJECT_NAME}}`, `{{DATE}}` and any other `{{...}}` are copied exactly.
6. **Register tables are parsed.** For risk, dependency, assumption, change, budget, sprint, impediment and queue registers, the header row must use the names listed in the locale's `runtime.json` aliases. Translate status values consistently with `runtime.json` (closed statuses and yes words are read from it). Cell letters of a RACI matrix (R, A, C, I) stay.
7. **Templates that software reads stay literal.** Field labels of report templates inside code blocks may be translated only if no script matches them; when in doubt, keep them and say so in the batch report.
8. **Terms.** Use `glossary.json`. A term that stays in English is added to the glossary as such, once, so every file agrees. First use of an English acronym that has a local expansion gets the expansion in parentheses.
9. **Examples.** Translate examples and keep them generic: no real companies, people or products, no URLs.
10. **Never translate** what the localization skill lists under "Never translate".

## Typical mistakes

| Mistake | Effect | Fix |
|---|---|---|
| A translated register header that is not in the aliases | The server reads zero rows from that register | Use the alias exactly, or add the new name to `runtime.json` |
| A translated `name:` value | The skill no longer loads under its folder name | Restore it |
| A missing closing section | The skill has no closing criteria for the orchestrator | Add the translated heading and bullets |
| A translated command (a skill name translated after `pm:`) | The link points to nothing | Keep `/pm:risks` |
| A changed placeholder | Scaffolding leaves raw text in new projects | Copy it back |

## How you can tell it worked

- `python scripts/i18n.py check <code>` lists no problem for the translated files.
- A reader of the translation could follow every procedure without opening the English file.
- The translated register templates are read by `registry_list` with all their example rows.
