# Assistant platform listing: after publication and the pre-submission list

Purpose: what each kind of change needs once a plugin is published, and the list to clear before every submission.

Use it when: you change a published plugin's server, tools or listing, or you are about to submit. The portal steps up to publication are in `references/assistant-platform-review.md`.

## After publication

**The server's tool metadata is now a versioned contract,** scanned daily; a rescan action runs one right after a deploy.

| Change | Do | Users see it |
|---|---|---|
| A tool deleted | Deploy | When a scan sees it gone |
| A tool added | Deploy, rescan | After it passes automated checks; unavailable until then |
| A tool's description, schema or annotations | Deploy, rescan | After it passes; the old definition stays live meanwhile, tool by tool |
| Security declarations, a tool's metadata, interface resources or policy | Deploy | After continuous review passes |
| The server's instructions | Deploy | After the affected tools' checks pass |
| Results or business data only, contract unchanged | Deploy | Immediately |
| Interface content at the same resource address | Deploy | Immediately; cached content may last up to an hour |
| Listing fields, assets, skills, review materials, countries | A new archive with a raised version, same plugin, reviewed, then published (the current version stays published) | When the approved version is published |
| The server's origin | A new plugin | When it is published |
| The server's path | Treat as permanent; a change is a support conversation | |

- **Keep the server compatible with the live definitions while an update is held:** a deploy takes effect at once, before any scan, while the platform keeps calling with the old schema. Change schemas additively (a new optional argument), add a tool rather than reshape one, and roll back a deploy that breaks the live contract rather than wait for review.
- **Appeal a tool finding** in the portal: it covers held tool changes from that scan, pauses automatic updates while open (withdraw it to change the server), and does not cover package changes, authentication or shared instructions. Fixing a valid finding and rescanning is usually faster.
- A plugin first submitted through an earlier form: download the release archive of the published version and build the next version from it.
- Each release that changes tools also owes the privacy page (if a returned field changed), the routing evals and the product's public docs page.
- **Removal is one-way:** unpublishing without a replacement makes the plugin unavailable; deleting removes it everywhere. The platform may remove inactive, unstable or non-compliant plugins.

## Before you submit

- [ ] The decisions recorded in the decision log (sign-in, endpoint, tools, publisher, project, countries).
- [ ] The checker passes on the package and its archive, and a test pins the archive to the folder.
- [ ] Every tool called through a custom connector against production, with the date.
- [ ] A tool call carrying the metadata field succeeds (a test).
- [ ] Without sign-in: an outside listing succeeds and an outside call is refused. With sign-in: the portal's connect succeeds with the test account.
- [ ] No input asks for a key, password or code and no reply carries one.
- [ ] Every reply leaf, nested and error ones included, is named on the privacy page (a test, both ways); no internal or diagnostic id the next call does not need.
- [ ] Hints match behavior: irreversible effects in tools of their own, marked destructive; anything the public sees open-world.
- [ ] Five and three cases pass in the routing evals and with the test account; the video opens without an account.
- [ ] The four addresses answer success and name the same publisher; support reaches a person; the domain token is plain text.
- [ ] Developer identity, legal pages' entity and manifest author are one entity; the project has global residency.
- [ ] The Authentication field reads what the package declares, checked before Connect; the scan is current with no required findings.
- [ ] With sign-in: the reviewer account signs in from a fresh browser on another network with no emailed code, its plan lets every case succeed, its data is seeded.
- [ ] Production: the surface enabled, any test mode off; release notes say what changed.

## How you can tell it worked

- After publication, every schema change was additive and held definitions kept working.
- Every item on the pre-submission list is ticked with evidence or recorded as waived.
- Changed listing fields went out as a new archive with a raised version.
