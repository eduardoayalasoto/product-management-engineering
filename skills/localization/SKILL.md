---
name: localization
description: "Use when the skills, templates or messages must exist in another language or locale: adding a language, checking a translation, finding what became stale after the English changed, installing a localized skills folder, or declaring which language each audience uses. It covers the locale folder layout, the glossary, the batch workflow with the i18n script (init, status, tasks, check, stamp, install), what must never be translated, and how the MCP server picks messages and register headers per language."
---

# Localization: skills in any language

English under `skills/` is the source. A language is a folder `locales/<code>/` (for example `es`, `pt-BR`), and adding one needs no code change. This skill is the method; `scripts/i18n.py` does the mechanical work (standard library, no network).

## What a locale contains

| File | Holds |
|---|---|
| `skills/` | The translated files, at the same relative paths as `skills/` |
| `runtime.json` | What the MCP server and scripts show or parse: message texts, register header names per field, level names, closed statuses, yes and done words |
| `glossary.json` | Term to translation, handed to every translator so terms stay consistent |
| `meta.json` | Locale code, display name, the closing heading text, status |
| `manifest.json` | The hash of each English source file at the moment it was translated, which is how stale files are detected |

## The workflow

1. **Create the skeleton:** `python scripts/i18n.py init <code> --name "<name>" --closing "<closing heading>"`. It writes `runtime.json` filled with English values to translate.
2. **Declare the glossary** (`glossary.json`) with the terms that must be uniform: risk, dependency, stakeholder, sprint, backlog, milestone, definition of done. Decide with the user which English terms stay (for example `backlog`).
3. **Translate `runtime.json`** first: messages, header names for each register field (keep the English names and add yours), level names, status words. These strings are parsed, so headers must match exactly what the translated templates use.
4. **Plan the batches:** `python scripts/i18n.py tasks <code> --batch-kb 60` prints work packages as JSON (missing and stale files, with rules and glossary). Hand each batch to a translator or to the `translator` agent. Batches are independent.
5. **Translate** following `references/translation-rules.md`.
6. **Check:** `python scripts/i18n.py check <code>` verifies every translated file against its source: closing heading, frontmatter name, command and path sets, placeholders, JSON validity, and that register headers still parse. Fix every problem it lists.
7. **Stamp:** `python scripts/i18n.py stamp <code>` records that the translation matches today's English. When the English changes later, `status` shows those files as stale.
8. **Use it:** `python scripts/i18n.py install <code> --dest <skills folder>` builds a localized skills folder: English with the translated files laid over it, so a missing translation falls back to English instead of disappearing. Set `language` in the profile to the code so the MCP server answers in that language.

## Which language for which audience

The profile can declare a locale per audience (`languages.internal`, `languages.product`, `languages.stakeholders`). The voice and tone interview (`/pm:writing`) records them in `.pm/voice.md`. The skills' own language and the audiences' languages are independent: a Spanish-speaking team can run English skills and still write its reports in Spanish.

## Never translate

Skill names and `/pm:` commands, file names and paths, JSON keys and profile keys, MCP tool names, script names and command lines, frontmatter keys, the `name:` value, identifiers such as `R-001` or `Q-001`, evidence levels E0 to E3, and `{{placeholders}}`.

## References

| File | Use it when |
|---|---|
| `references/translation-rules.md` | Translating files or briefing a translator: rules, register headers, examples, typical mistakes |
| `references/maintaining-a-locale.md` | The English changed, a locale looks stale, or you want to publish a locale |

## How you can tell it worked

- `i18n.py check <code>` reports no problems and `status <code>` shows no missing or stale files after `stamp`.
- A profile with `language` set to the new code produces diagnoses and register parsing in that language, with English fallback for any untranslated message.
- `install` produces a skills folder where every skill loads, translated where available and English elsewhere.
