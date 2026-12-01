# Template design patterns

Patterns for building templates that people fill in correctly: placeholders, conditional sections, shared blocks, layout, consistency, versioning and cataloging.

Use it when: you create or revise a template, or a retro shows pages and items arriving incomplete. The list of templates is in `references/templates-library.md`; lifecycle and ownership in `references/template-governance.md`.

## Creation process

1. Discover: interview the people who will use it.
2. Analyze existing documents for the repeating pattern.
3. Design structure and placeholders.
4. Build it with the components in `references/doc-components.md`.
5. Test with sample data and check it in preview.
6. Write short usage instructions.
7. Publish to the right space or folder.
8. Verify the deployed copy; roll back to the previous version on errors.
9. Train users, watch adoption, iterate.

## Placeholders and variables

| Variable | Purpose | Default |
|---|---|---|
| project name | Identifier | "Project name" |
| author | Writer | role name |
| date | Creation or target date | YYYY-MM-DD |
| status | Document state | Draft |
| version | Template or document version | 1.0 |
| owner | Responsible role | role name |
| reviewers | Review participants | role names |

Rules: descriptive camelCase or double-brace names; always a meaningful default; group related variables; write instruction text the user must replace; make placeholders visually distinct from real content. The plugin's templates use double-brace names (`references/templates-library.md`).

For work item templates use fields: text for structured input, choice lists for controlled vocabularies, dates for milestones, person fields for owners, labels for categories.

## Conditional sections

| Pattern | How |
|---|---|
| By audience | Sections headed "For engineering", "For design", "For business", marked "delete if not applicable" |
| By size | "Required for all", "Required for medium work (over 2 weeks)", "Required for large work (over a month)": architecture review, security review, rollback plan, communication plan |
| Optional depth | Collapsible detail for power users |

## Shared blocks

| Block | Content |
|---|---|
| Header | Table: author, status, created, last updated, reviewers, approver |
| Decision log | Number, decision, date, decided by, rationale |
| Change history | Version, date, author, change |
| Action items | `- [ ] task, owner, due date` |

## Components per template type

| Template | Use |
|---|---|
| Meeting notes | Contents (long meetings), task list, linked items, collapsible discussion |
| Decision record | Status label, metadata block, info and warning callouts, linked items |
| Project plan | Timeline, item query for epics, child-page list, status chart |
| Runbook | Code blocks, warning callouts for danger zones, collapsible troubleshooting, anchors |

## Layout

Two columns: main content (about 60%) and side facts (40%: metadata, quick links, status). Cards for overview pages: three equal panels with title, summary, link.

## Consistency

- Heading levels: one for the title, two for sections, three for subsections.
- Same callout meaning everywhere; same status colours.
- Same date format, voice and terminology (keep a glossary).
- Same footer or metadata block in every template.

## Versioning

| Change | Number | Example |
|---|---|---|
| Structural: sections added or removed | Major | 2.0 |
| Content or better instructions | Minor | 1.1 |
| Typo or format | Patch | 1.0.1 |

Migration: publish the new version beside the old, announce with a short guide, let new documents use the new one, migrate old ones only if useful, deprecate the old after 90 days, archive it (never delete).

## Catalog

Organize by document type (meetings, decisions, plans, runbooks), team, lifecycle (planning, execution, review, retrospective) and frequency (one-time, recurring, as needed). Keep a template index page with a description and link for each, tag templates consistently, put a "When to use" section in each, and link an example of a completed document.

## How you can tell it worked

- A template passes a trial fill by someone who did not write it, with no question about what a placeholder means.
- Each template shows owner, version and status in its header and has a change history.
- The catalog index lists every template with a "when to use" line.
