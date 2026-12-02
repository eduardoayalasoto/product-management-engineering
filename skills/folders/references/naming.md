# Naming convention

One convention for folders and files so names sort, link and read the same everywhere. Use it when: you name anything, or an audit flags a name.

## Folders

`<NN>-<slug>` for places and categories, `<NN.NN>-<slug>` for ID folders. The slug is lowercase, words joined by hyphens, no accents, no spaces, no dates, no versions. Say what the work is: `risks-and-dependencies`, not `stuff` or `team-docs`.

## Files

Pattern: `<type>-<topic>` or `<date>-<type>-<topic>`, all lowercase, hyphens, no spaces, no accents, ASCII only.

| Document | Pattern | Example |
|---|---|---|
| Meeting note | `YYYY-MM-DD-meeting-<topic>` | `2026-12-02-meeting-sprint-review.md` |
| Decision | `decision-<NNN>-<topic>` | `decision-014-payment-provider.md` |
| Report | `YYYY-MM-DD-report-<kind>` | `2026-12-04-report-weekly.md` |
| Sprint page | `sprint-<NN>-planning`, `sprint-<NN>-retrospective` | `sprint-07-planning.md` |
| Spec or design | `design-<topic>`, `spec-<topic>` | `design-checkout-flow.md` |
| Interface guide | `guide-<integration>` | `guide-payments-api.md` |
| Register | `<kind>` | `risks.md` |

## Dates and versions

- Dates are ISO: `2026-12-02`. They go first so files sort by time.
- A living document keeps one name; its history is in version control or in a change line inside it. Do not name files `final`, `final2` or `new`.
- A document that must keep versions side by side ends in `-v02`, two digits.

## Words to avoid in names

Personal names, `misc`, `other`, `temp`, `old`, `copy`, tool names. Put the person in the owner column of the index.

## Language

Folder and file names follow the product's language (the profile's locale); accents are dropped (`planeacion`, `descripcion`). The page title inside a file may use accents.

## How you can tell it worked

- `audit` reports no name errors.
- Sorting a folder by name sorts meetings and reports by date.
- Nobody has to open a file to know what kind of document it is.
