# Generic documentation interface

The documentation operations the plugin assumes, how each is backed by plain files, and what a connector must offer. Use it as the template for any documentation-tool adapter.

Use it when: you connect a documentation tool, write an adapter for one, or need to know whether a skill's step works with files alone.

## Data model

| Concept | In files | A connector should expose |
|---|---|---|
| Space | Folder `docs/` with an index file | Space with key, owner, permissions |
| Page | `docs/<name>.md` with a header (owner, version, status, last reviewed, labels) | Page with title, body, version, parent |
| Page tree | Folders and the index file | Parent and child relations |
| Label | `labels:` line in the header | Labels on pages |
| Template | `templates/<name>.md` (`skills/work-system-setup/assets/`) | Page templates or copy-from pages |
| Comment | A dated `## Comments` section or review notes | Page comments |
| Archive | `docs/archive/` with a note at the top | Archive state or an archive space |

## Operations

| Generic operation | Plain-file way | Connector needs | Write? |
|---|---|---|---|
| Create space | Create `docs/` and `docs/README.md` from the proposed tree (`skills/work-system-setup/scripts/space_structure_generator.py --format plan`) | Create space | Yes |
| List spaces and pages | List folders and the index | List spaces, list pages, list descendants | No |
| Read page | Open the file | Get page with body and version | No |
| Create page | Create the file under its parent folder | Create page with parent and body | Yes |
| Create page from template | Copy the template and fill placeholders | Create a page from a template or copy a model page | Yes |
| Update page | Edit the file, bump version, set last reviewed | Update with current version plus one | Yes |
| Search | Search the files; filter by label and header fields | Search by expression | No |
| Label page | Edit the `labels:` line | Add label | Yes |
| Comment | Append to the page's comments | Add comment | Yes |
| Move or archive page | Move the file, add the archive note | Move page, set state | Yes |
| Set permissions | Row in the access register | Space or page permissions | Yes |
| Embed live items | Generate a table from item files and print the filter under it | Embedded query component | Yes |
| Audit content | Build an inventory file and run `skills/work-system-setup/scripts/content_audit.py` | Export page metadata | No |

## Body format

Programmatic page creation often accepts only the tool's structured body format, not Markdown and not informal markup. Before writing:

1. Check the accepted format in the connector's own description of the operation.
2. Convert the page from Markdown with the component table in `skills/work-system-setup/references/doc-components.md`.
3. Read the page back and check that components render and links resolve.

## Updating without losing edits

Read the page first and note its version and the last editor. Apply your change to that version, send the update with the next version number, and read it back. If the version moved while you worked, merge instead of overwriting; never replace what another person saved (`/pm:records`).

## Fallback when the connector lacks an operation

Typically space creation, deletion, labels, permissions and template objects are manual. Say so, give the manual step from `skills/work-system-setup/references/doc-space-architecture.md` or `skills/work-system-setup/references/permission-schemes.md`, and note in the page header what was done by hand.

## Template deployment check

After creating a template page in each target space: read it back, check it is non-empty and has its components, check any embedded filter returns results, and if anything fails restore the previous body using the version rule above (`skills/work-system-setup/references/template-governance.md`).

## How you can tell it worked

- A documentation step from any skill can be done with files alone, and with the connector where one exists.
- Every connector write was approved, read back and, for updates, made against the latest version.
- Template deployments to each space have a recorded read-back check.
