# Inventory: what the product collects, stores and sends

The inventory every legal page is drafted from. The pages are only as true as this list.
Use it when drafting the first pages, when a change adds a provider, tag, table or job, and when auditing existing pages. This is a drafting aid, not legal advice.

## Sources to read

| Source | What it tells you |
|---|---|
| Configuration schema and secrets list | Every external provider the product is wired to |
| Server's outbound calls | Providers actually reached, including model providers and email or payment services |
| The page security policy's allowed origins | Every third party a browser page may reach |
| Tables holding personal data | What is stored, per column, and what each column is for |
| Browser storage after each public page | Cookies, local storage, session storage and indexed storage left by a visit, read by a browser test |
| Scheduled jobs | What is deleted or expired, when, and by what rule |
| Embedded assistants | What people type reaches the model provider under its own retention terms |
| Analytics and error-tracking setup | Tags, identifiers, retention and sharing settings |
| Logs and backups | Personal data held outside the main tables and how long |

## Inventory table (one row per item)

| Field | Content |
|---|---|
| Data item | e.g. email address, payment reference, free text, device identifier |
| Whose | Visitor, account holder, customer's end user |
| Why | The purpose, in one plain sentence |
| Where stored | Table, provider and region |
| Who receives it | Each provider, and whether it acts for us or for itself |
| How long | The period, and the job that enforces it (or "none yet: page promises nothing") |
| How deleted | Account deletion path, job, or manual request route |
| Evidence | The file, table or test that proves the row |

## Rules for the inventory

- **Include what a visit stores in the browser**, not only what the server saves.
- **Third parties count when the browser reaches them**, even if the server never does.
- **Free text typed to an assistant is personal data in motion.** Name the provider and its retention terms.
- **A provider that acts for itself** (its own controller for the data) is named as such; how the product's own role is described is for counsel.
- **Unbuilt means absent.** Do not list a tag, job or feature that does not run. The row is added in the change that adds the thing.
- **Pin the provider list in code** beside the pages, and make the test compare it with what the product reaches.

## Drafting from the inventory

1. Start from the company's existing boilerplate if there is one; rewrite every processing statement from the table above.
2. One sentence per row, in plain words: what, why, where, who, how long.
3. Mark each retention statement with its enforcing job; remove any statement without one.
4. Date the page and record the inventory version used.

## How you can tell it worked

- Every sentence on the pages about collection, storage, sharing or retention maps to a row with evidence.
- Adding a provider to the configuration without updating the pinned list fails a test.
- No retention period appears on a page without a job that enforces it.
