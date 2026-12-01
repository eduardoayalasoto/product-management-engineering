# Platform review portals

Purpose: how to prepare for, pass and live with a review portal for assistant plugins.
Use it when: you submit, change or answer a review of a listing in a platform directory.

## A platform review portal, in general

- **Identity:** verify the publishing identity (individual or business) first; only owners or members with the write permission may submit; some regions or residency settings block submission, so check the project's settings.
- **Domain verification:** serve the exact token the portal shows, as plain text, at the well-known path on the server's host or an eligible parent.
- **Listing addresses** (privacy, terms, support, site) answer 200 and identify the same publisher as the submission.
- **One universal endpoint,** not one per customer workspace.
- **Scan:** it imports every tool's name, title, description, schemas, security schemes, annotations and the instructions, and submits that snapshot. "Authorization required" has two causes: the server refusing the scanner (see `references/anonymous-surface.md`), and the portal misreading a server with no sign-in; fix the cause, not the message.
- **Review information:** run every test case against the test account first. Rejections cite outputs that do not match expected behaviour or add information the request did not ask for, personal identifiers included. Record a video against production. Write release notes. Provide a reviewer account if there is sign-in.
- **One review at a time per listing;** to change something under review, wait or cancel.
- **Rejection:** fix and resubmit, or appeal by replying with reasoning and new information. If the listing cannot take an update, the fallback is a new listing with the same identity and domain.
- **After publication the tool metadata is a versioned contract,** scanned daily. Keep the server compatible with the live definitions while an update is held: change schemas additively (a new optional argument), add a tool rather than repurpose one. A deploy takes effect at once, before any scan.

## How you can tell it worked

- Every test case ran against the test account before submission.
- The review video was recorded against production.
- Schema changes since publication were additive.
