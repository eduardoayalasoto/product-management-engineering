# Capability proposals, rows 1: monitoring to share cards

Purpose: The first group of capability rows (uptime monitor, flood limits, error tracking, analytics, legal pages, share cards), each with what it is, when to propose it, the owner's part and where the how lives.

Use it when a trigger from the table in `references/capability-proposals.md` fired for one of these rows and you are writing the proposal.

## Rows

### Uptime monitor and status page
An external probe of the health route (configuration and database reachability), with a status page the owner chose (public by default, linked from the footer), plus an outside check on every other runtime: a worker's health route, a dead-man check on each scheduled job, because none of them reports through the app's health route.
- **When:** once go-live's done-when holds; not before, since development has nothing to watch.
- **Owner:** choose public, members-only or no status page before anything is created, and who is alerted; create the monitor where the service does not let an agent.
- **How:** `/pm:measure-operate`; `references/choosing-defaults-sharing-and-operations.md`; `references/changes-backups-and-recovery.md` for incident basics.

### Edge flood limits
Separate write-method-only per-IP rules on the member and public surfaces, backed by per-actor budgets in the app.
- **When:** the first deploy is done and a public write surface exists.
- **Owner:** nothing beyond connecting the host.
- **How:** `references/choosing-defaults-sharing-and-operations.md`; `/pm:access-control` (abuse and floods in the threat model); the product's host notes.

### Error tracking
Capture and alerts for failures users meet; nothing is wired until this fires.
- **When:** the first real users, or the first server error nobody saw.
- **Owner:** create the project, supply deployment credentials, configure alert recipients.
- **How:** `references/environments-and-secrets.md` (variables); record the wiring in the product's integration notes.

### Behaviour analytics, cookieless
Session recordings and heatmaps on a standalone static landing document, cookies off and both storage consents denied; the tag stays off without a project id.
- **When:** a landing page exists and the privacy page can promise it.
- **Owner:** create the project, switch cookies off and capture the setting in a screenshot, ask the vendor to mask the URL parameters the agent names (or decide with counsel to record them), then supply the project id.
- **How:** `/pm:analytics`; `references/choosing-defaults-sharing-and-operations.md`.

### Legal pages and consent at sign-up
Terms and privacy checked against the code, with the identity provider's express consent at sign-up. When another product from the same company already has legal pages, keep its boilerplate (controller, rights, authority, law, accounts, acceptable use, payment, liability), rewrite everything about processing from this product's code, and add a unit test pinning the pages to it: it fails when code reaches a provider the policy does not name or when an area the policy calls unbuilt ships.
- **When:** before the first stranger is asked for anything, with the front door; the deploy URL is shared with nobody until then.
- **Owner:** supply controller, contact and actual provider details; approve the text; enable the provider's consent setting.
- **How:** `/pm:legal-privacy`; `references/stage-front-door.md`; `/pm:ui-design` (what a screen may claim). A promise with no job behind it yet is logged in the backlog.

### Share cards and icons
File-based share images and icons, neutral cards for unguessable URLs, verified from raw responses, a well-formed vector icon and a checked-in raster favicon.
- **When:** any public page that will be pasted into a chat; the front door already is one.
- **Owner:** nothing.
- **How:** `references/choosing-defaults-sharing-and-operations.md`.

## How you can tell it worked

- The proposal for each row states its trigger, the owner's part and where the how lives.
- A monitoring row is proposed only after go-live, and a legal-pages row before the first stranger arrives.
- No row is described as built until the integration notes say it is connected.
