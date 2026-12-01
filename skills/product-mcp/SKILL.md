---
name: product-mcp
description: "Use when a product will be opened to outside AI agents through a remote server speaking the Model Context Protocol (MCP): adding the server or a tool, adding sign-in to it, listing it in a directory or registry, or publishing a companion package. Helps a product manager decide who may connect, what an agent may and may never do, how tool copy is reviewed, what limits and logs are required, which clients are verified, and how listings are kept current."
---

# Product MCP: let outside agents use the product, safely

**Build the remote server and prove it with one real client before listing it anywhere.** Start with one hosted endpoint. Build a package or submit to directories only when the owner chooses those distribution targets.

**Keep product-specific facts in the product's own records.** This skill names them by what they hold:

- **The API contract:** every route and tool, what it accepts, returns and refuses.
- **The distribution record:** one row per listing (directory, registry, package) with state, date and how it is updated; and each client verified, with date and what was called.
- **The decision log:** dated decisions that had real options, each with its reopen trigger (`/pm:records`).
- **The backlog:** deferred work, each item with the trigger that reopens it.

## What binds, in order

1. **A tool is a route.** Apply `/pm:access-control` first: the caller is resolved by the three functions, deterministic code decides what it may do, and anything a person wrote that a tool returns is untrusted text.
2. **Apply the sign-in provider's setup per environment** and reread every setting when you copy to another environment.
3. **Apply this skill to the server and its distribution.**
4. **Let each directory's current page override this skill.** Reread it before every submission and record the date; where it and this skill disagree, follow the page and correct the skill.

## Decide these first, in the decision log

| Decision | Default | The other choice and its cost |
|---|---|---|
| Does anything answer without sign-in? | Authenticate every call, including the opening handshake | An anonymous surface buys users with no account but costs a new kind of caller (an identity only the platform can vouch for), its own limits and lifetime, a disclosure burden, and a package that declares it before first upload (`references/anonymous-surface.md`) |
| Who may connect? | An admitted caller gets the full grant a new API token carries, so admit by the permission that mints such a token, checked on every call | A role compared by name, or a neighbouring permission, hands write access to whichever role gains that permission later. A caller without it gets a clear refusal, never a narrower connection |
| What must an agent never do? | A written list, held in code, and repeated in the instructions and README | Examples: an audience product's agents cannot ask, vote or delete; a monitoring product's cannot delete, change billing, manage tokens or publish incident notes (`references/tools.md`) |
| What if the workspace does not exist yet? | Refuse with "organization not found" and a message to open the dashboard first | Agent-started sign-up: provision the workspace on the first authorized call |
| The path | One path, chosen once | Sign-in audience and both discovery documents name that exact address |

## The rules every change meets

- **Descriptions, titles and the server's instructions are product copy, and each sentence is a claim.** Directories score and show them; agents choose tools from them alone. Review them like code: a sentence can promise behaviour the handlers do not keep.
- **Every argument has a description and every tool an output schema; a test holds both against the real handlers.**
- **Every tool carries a title and the hints a directory requires** (read-only or destructive, and the others).
- **The tool list has a size budget.** Every client loads it into the model's context; pin it in a test.
- **Log every call, refused ones included, before the server is listed anywhere.** It is the only way to learn which clients and directories call you.
- **A client is supported only once a happy path with it is recorded:** date, client, what was called, by this product and against this product.
- **Update every published package and listing after promoting a tool-surface change.** A description or schema change is a surface change.
- **Publish everything from the owner's account.** Check which account the command line is logged in as before any listing.

## The stages, in order

1. **Ordinary functions first.** The server and the REST interface call the same module, so they cannot disagree about what a call does.
2. **Build a stateless HTTP route with the required controls** (`references/server.md`).
3. **Build the tools with both required tests** (`references/tools.md`).
4. **Configure sign-in for the member endpoint, then prove a real grant with one real client.**
5. **Write the API contract, a public developer page pinned to the code by a test, and the distribution record.**
6. **Release with an independent review of the whole release,** descriptions and instructions included (`/pm:delegation`, `/pm:quality-launch`).
7. **Publish listings or the package from production, after promotion and on the owner's go** (`references/distribution-and-clients.md`).

## References

| File | Holds | Use it when |
|---|---|---|
| `references/anonymous-surface.md` | Who may call it, who may connect, what an anonymous surface costs | Deciding on sign-in, an anonymous surface or who may connect |
| `references/server.md` | The first call, the route and its errors, limits, the per-call log, proving it | Building or changing the route, its limits or its log |
| `references/tools.md` | Naming, choosing tools, descriptions, arguments, results, annotations, instructions, the two tests | Adding or changing any tool or the instructions |
| `references/distribution-and-clients.md` | Listings, the companion package, verified clients, keeping listings current | Listing the server, releasing a package, writing setup instructions |
| `references/platform-review.md` | Preparing for and living with a platform review portal | Submitting or changing a listing in a platform directory |
| `references/directories-and-registries.md` | Each kind of listing, what it takes and scores, order of updates after a tool change | Choosing where to list, preparing a submission, answering a score |
| `references/companion-package-release.md` | Releasing the package, its CI, what a product release owes it | Cutting a package release or after a tool-surface change |
| `references/companion-package.md` | The public repository and local package: README, package rules, one version, release procedure, CI | Building, releasing or updating the package |
| `references/directories-server-building-and-lists.md` | Server-building listings, connector directories, catalogs, curated lists, update order after a tool change | Listing in one of these |
| `references/client-setup.md` | Client kinds, what to verify, setup instructions | Recording a verified client or writing setup instructions |
| `references/assistant-platform-package.md` | The plugin package: manifest limits, declared sign-in, the skill inside, pinning the archive | Building a package for an assistant platform directory |
| `references/assistant-platform-server-config.md` | Declared sign-in in the package, the routing skill, pinning the archive | Writing the package's server configuration or skill |
| `references/assistant-platform-anonymous-and-testing.md` | Anonymous surface, shared addresses, testing before approval | The plugin has no sign-in, or you test before approval |
| `references/assistant-platform-annotations-and-copy.md` | Tool hints, names, listing copy, the tests that hold them | Annotating tools or writing listing copy |
| `references/assistant-platform-after-publication.md` | Changes after publication and the pre-submission list | Changing a published plugin or about to submit |
| `references/assistant-platform-server-and-oauth.md` | Per-request hints, sign-in client needs, per-tool declarations, shared addresses, testing before approval | Building the endpoint or its sign-in for a platform |
| `references/assistant-platform-data.md` | Restricted data, replies, privacy page, annotations, listing copy, the tests that hold them | Choosing listed tools, shaping replies, writing the privacy page |
| `references/assistant-platform-review.md` | The portal from identity to publication, rejection, changes after publication, the pre-submission list | Working in a platform portal or changing a listed plugin |
| `references/scripts.md` | The listing-package checker | Before every package upload |

Related: `/pm:access-control`, `/pm:ai-in-product` (agents inside the product), `/pm:legal-privacy` (what listings must disclose), `/pm:quality-launch`, `/pm:go-to-market`.

## How you can tell it worked

- A real client connects to the deployed server, signs in, lists the tools and calls one as a member, and tests cover each tool's permission check.
- Every tool has a title, hints, argument descriptions and an output schema, held by a test.
- The distribution record shows, for each listing and client, a date and what was called.
