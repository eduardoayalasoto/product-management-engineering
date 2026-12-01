# Capability proposals, rows 2: email to companion repository

Purpose: The second group of capability rows (transactional email, deletion webhooks, retention job, API tokens, remote MCP server, companion repository), with what each is, when to propose it, the owner's part and where the how lives.

Use it when a trigger from the table in `references/capability-proposals.md` fired for one of these rows and you are writing the proposal.

## Transactional email
App-owned delivery with durable receipts and idempotent retries.
- **When:** a flow must reach someone outside the session.
- **Owner:** create the email-service account, verify the sender domain and its DNS, supply sending credentials.
- **How:** `references/transactional-email.md`; `/pm:access-control` (threat model); the flows document and, once the capability exists, the emails document (`/pm:records`).

## Identity-provider deletion webhooks and personal data
Verified, replay-safe handling of user and organization deletion for workspace data.
- **When:** before the first paying customer, or the first deletion request.
- **Owner:** configure the webhook endpoint and events, add its signing secret, confirm the deletion obligations.
- **How:** `references/identity-production.md`; `/pm:access-control` (webhooks: verify signatures, handle replays idempotently, process only events you own).

## Retention or purge job
A job that enforces the retention promise, idempotent (a unique key per run or a receipt per unit of work), with no public cron endpoint.
- **When:** the first promise about retention on a legal page.
- **Owner:** choose the retention period; configure the scheduler account and credentials.
- **How:** `/pm:access-control` (scheduled work); `references/changes-backups-and-recovery.md` (data the product holds); the cron document once the job exists.

## API tokens
Workspace-owned, scoped, shown-once tokens with peppered hashes and revocation tombstones.
- **When:** the phase that gives an outside agent access.
- **Owner:** no provider account; the agent generates the pepper and the owner adds it to the deployment environment.
- **How:** `/pm:access-control` (leaked tokens); `references/environments-and-secrets.md` (generated values are generated, never left as placeholders).

## Remote MCP server with OAuth
An MCP route that outside agents (custom connectors, inspectors) reach with the identity provider as the authorization server, acting as a signed-in member with that member's permissions rather than a pasted token. Every call is authenticated; a surface that answers without sign-in is a product decision with its own costs, not part of this row. Its tools carry descriptions, titles, annotations and output schemas that directories score, held by a test.
- **When:** an outside agent should act as a member and a pasted token is the friction, or a connector directory requires OAuth.
- **Owner:** apply and re-read the OAuth application settings on each identity instance and run a real connector grant in one client against production when approved; pick extra distribution surfaces; for selected directories submit from the owner's own verified accounts and supply a reviewer account with sample data where sign-in is required. Some directories also need identity verification under the exact name the legal pages use.
- **How:** `/pm:product-mcp`; `references/identity-production.md`.

## Public companion repository
A public repository for the product's issue tracker and, if the owner chooses those surfaces, its MCP package (a stdio wrapper of the REST API), registry entry, desktop bundle manifest or directory listings. Its README says what exists, that issues are public and that pull requests are closed; once the package exists, lead with what the server does because directories read the README. Its own agent instructions hold the package's release procedure. Link it from support and the footer, and update shipped surfaces after releases that change the API.
- **When:** the first public page that needs a place to report a bug, or the MCP package.
- **Owner:** say go to create it (it is public from the first second); later, the package registry's two-factor publish and the MCP registry login.
- **How:** `/pm:product-mcp`.

## How you can tell it worked

- Each proposal names its trigger, owner part and test plan before code.
- Deletion handling, retention and tokens are proposed before the first paying customer or the promise that needs them.
- No row is called built until the integration notes say it is connected.
