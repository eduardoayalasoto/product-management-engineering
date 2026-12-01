# Assistant platform listing: the portal and the review

Purpose: the path from the publishing account to the months after publication, in the order the work happens. It extends `references/platform-review.md` with the steps a plugin submission actually met.

Use it when: you work in a platform's submission portal, answer a review, or change a listed plugin. Package rules are in `references/assistant-platform-package.md`. Changes after publication and the pre-submission list are in `references/assistant-platform-after-publication.md`.

## Before the first upload

- **The publishing identity.** Verify it on the platform: individual verification to publish under your own name, business verification for a company. The directory shows the identity chosen when the draft is created, whatever the archive says, and **it must be the entity the privacy policy and terms name** and the manifest's author. A product verified as an individual whose legal pages named a company was rejected.
- **Permissions.** Organization owners can submit; other members need an apps-management write permission, and a read permission to see drafts and review status.
- **A project with global data residency,** since regional-residency projects may not submit plugins with servers.
- **Production serves the plugin:** a public secure endpoint (not a local or testing one), the surface enabled, any test mode off.
- **The domain-verification route.** The portal shows a token at connect time. Serve exactly that token as plain text (not JSON) at the platform's well-known challenge path on the MCP host or an eligible parent domain. Keep it in configuration, not code, with an empty value answering 404. If another plugin already uses that address, use a parent origin or a different hostname rather than replacing its token.
- **The four listing addresses** answer success and identify the same publisher; the support page reaches a person.
- **One universal endpoint,** not one per customer workspace (template addresses are for developers the platform already has a relationship with).

## Create the draft

1. Choose upload, pick the verified developer identity, upload the archive. A server goes in the first archive.
2. The metadata view shows the package version and findings; copy them, fix the package, upload again. Skill scans must finish before submission and can take up to two hours.
3. **Open the servers view and read the Authentication field before pressing Connect.** It comes from the uploaded `mcp` configuration and has no editor. If it is not what the package declares, stop and fix the package before any sign-in: an existing client registration can lock credential changes, and a draft taken for sign-in stayed so through a new version; only a new plugin fixed it.

## Connect and scan

- **Connect:** check the address and Authentication, complete the domain challenge, then connect and authenticate (if the server requires it) with the test account. For a provided client, register the portal's callback with the provider first and type the client secret into the portal.
- **The scan imports** every tool's name, title, description, schemas, security declarations, metadata and annotations, any interface resource metadata with its policy, and the server's instructions, and stores the snapshot with the draft. **Submitting sends the snapshot,** so rescan after the last deploy, and keep the server matching it until the decision.
- **"Authorization required" has two causes:** the server refusing the scanner (it called from outside the platform's address ranges; see `references/assistant-platform-server-and-oauth.md`), and the portal taking a server without sign-in for one with it. For the second, never sign in.
- Required setup and validation errors must be resolved; other automated findings can go to the review team. Only one server per plugin.

## Review information

What the archive supplied is shown read-only and changes only with a new archive; the reviewer's credentials are typed in the portal and never travel in the package.

- **Test cases:** run all five positive and three negative cases against the test account before submitting. Rejections cite outputs that do not match expected behavior, that add information the request did not ask for (personal identifiers included), or that fail on one of the surfaces the plugin is offered on.
- **The video,** about three minutes and narrated, against production: on the web through a custom connector (an unapproved plugin runs only as a local install), and on each other surface the plugin is offered on. Show every positive case, one negative case, and the platform's confirmation before a destructive step.
- **Release notes:** what this version changed.
- **The reviewer account,** for a server with sign-in: a dedicated test account in a test organization, never a real user's, seeded with sample data, with the permissions and plan every case needs (a free plan's limit can fail a create case when sample data already uses the allowance); the login address, tenant details and step-by-step instructions; it works immediately without second-factor approval, emailed or texted codes, magic links or private-network access, so it is an email-and-password account that someone has signed in to from a fresh browser on another network, confirming no new-device code; it does not expire and stays available for later reviews; if credentials or steps change, submit an updated draft.
- Country availability and translations come from the package.

## Submit, decision, appeal, publish

- **Submit** for review, then the policy attestations. **Only one review is active per plugin:** to change something under review, wait or cancel, fix and resubmit. No estimate is given and support should not be asked to expedite; a first submission took about three weeks, and reports run from days to months. Include the plugin id in anything sent to support.
- **Rejection** names the failed checks. Common: reviewers could not connect with the address and credentials; a test case did not produce the expected result; replies carry user-related data the privacy policy does not name; annotations do not match behavior; an unverified or mismatched publishing identity. One first rejection cited three at once (identifiers the request did not need, a policy that did not name returned fields, and annotations that did not match).
- **Fix, then submit a corrected archive;** or appeal by replying to the rejection with reasoning and new information. If the rejected plugin cannot take an update (a known issue), the fallback is a new plugin: same identity and domain, new id, the corrected package, and the Authentication field checked again before connecting.
- **Approval does not publish.** Publish on the owner's go. A published plugin is found by direct link or exact name; wider placement is the platform's choice, never requested. Before any press release or public announcement, write to the platform's press contact to coordinate. A country allowlist applies from publication.

## How you can tell it worked

- The review came back with no fix request on any item verified above.
- The Authentication field in the portal matched the package before the first connection.
- After publication, every schema change was additive and the held definitions kept working.
