# Adapters (optional)

This folder is optional documentation. The plugin works with plain Markdown files and none of this: every skill reads and writes files in your project. An adapter only shows how to perform the same generic operation in a tracker, documentation tool or identity system you already use.

Use it when: your team keeps work items, pages or accounts in a tool, and you want Claude to read from it or draft changes for it through that tool's own connector (an MCP server, if the tool provides one).

## The idea

1. The plugin speaks in generic operations: "create item", "move item", "query", "create page from template", "set permissions", "provision user".
2. A tool is a way to carry out an operation. A file is another way, and the default.
3. An adapter is a table from each generic operation to what you would call in a given tool, plus its limits.
4. The record system is named once in the project profile (`/pm:profile-setup`); nothing is kept in two places (`skills/work-system-setup/references/adapters.md`).

```
skill asks for: "move item PM-12 to In review"
  plain files   -> edit state in tracker/PM-12.md and the date
  your tool     -> call the tool's transition operation, after listing allowed transitions
```

## Files

| File | Holds |
|---|---|
| `adapters/generic-tracker.md` | The tracker operations the plugin assumes, how to back them with files, and what a connector must offer |
| `adapters/generic-docs.md` | The documentation operations the plugin assumes, with a file-based backing |
| `adapters/atlassian.md` | A worked mapping for one vendor's tracker and documentation products, with caveats |

Write your own adapter by copying `adapters/generic-tracker.md` and filling the right-hand column for your tool. Keep it short and record which operations are read only.

## Rules for every adapter

- Reads may run freely; every write to a shared tool needs your approval first. Drafts stay drafts.
- Look up a tool's real operation names from its own server listing at call time. Never guess a name; if an operation is missing, say so and give the manual path.
- Credentials never go into files or items; keep them in the connector's own settings or a secret manager.
- Keep ids stable. When an item moves from files to a tool, keep the file id as an external reference and write the cut-over date in the decision log (`/pm:records`).
- An adapter changes how an operation is performed, never what the skill decides.

## When not to use an adapter

Small teams, short projects and anything confidential do well with files only. Add a tool when manual updates become the bottleneck, then revisit.

## How you can tell it worked

- Every generic operation a skill uses has a documented way to run it, in files or in your tool.
- The profile names one record system, and a search finds no item maintained in two places.
- With the connector disabled, the plugin still works from files.
