# Assistant platform listing: no sign-in, shared addresses and testing

Purpose: how a server without sign-in knows who is calling, how to limit users who share addresses, and how to test a plugin before approval.

Use it when: the plugin has an anonymous surface, you size limits for shared callers, or you test before the platform approves. Per-request hints, sign-in and tool declarations are in `references/assistant-platform-server-and-oauth.md`.

## A surface with no sign-in

Default to sign-in for a product with accounts. An anonymous surface is a product decision recorded in the decision log, with costs: a second front door, its own limits and lifetimes, a disclosure burden.

- **The identity is the anonymized user id, and it is the platform's statement only when the platform sent the request.** Check the caller first, by the platform's published egress address ranges (fetch the list on a schedule, keep the previous list through a failed refresh, accept only a successful response that parses, refuse every call with no list) or by mutual TLS (a certificate chaining to the platform's intermediate authority with its documented name).
- **Gate tool calls, not discovery.** The portal scanned from outside the platform's address ranges: an endpoint refusing everything from outside got "authorization required" and would not submit. Initialize, ping, tool listing and notifications return only the public tool list; tool calls stay behind the check. Three tests: an outsider lists the tools; an outsider's call with a forged subject is refused; a call from an allowed address succeeds.
- **The address checked must be the caller's.** Behind a CDN proxy every caller was the proxy's edge: the platform's connector check was refused and every per-address limit fell on a few shared addresses, while every page still answered success. Keep DNS unproxied, or trust the proxy's client-address header only on an origin that refuses traffic not sent through the proxy.
- **No subject, no action:** a tool error and nothing created.
- **A test mode that never reaches production:** local evals need a flag admitting any caller under a fixed test identity, separate from the flag that enables the surface, guarded in the environment schema (unit-tested both ways under a production setting). Put both on the pre-submission list: surface on in production, test mode off.
- **Declare "none" in the package and never complete a sign-in in the portal.** An address check on tool calls is not a sign-in.

## Shared addresses and limits

The platform calls from shared egress, so every user of a plugin arrives from a few addresses and a per-address limit throttles them together. Limit per user (the token's user, or the anonymized id on a surface without sign-in), and set any edge backstop for the MCP path an order of magnitude above one client's budget. Decide it before the listing, not after the first busy day.

## Testing before approval

Before approval the plugin runs only from a local source (a local marketplace in the desktop app or a coding agent). So:

1. **Protocol inspector:** every tool with representative, edge, missing-identifier and empty inputs; schema validation, authentication errors, annotations, the model-readable result.
2. **In the assistant, as a custom connector created as a plugin** against production: install it, start a new conversation, mention it. Run an evaluation set of direct requests, indirect ones, follow-ups reusing ids from an earlier result, writes that need confirmation, and requests that should call nothing; record the tool, arguments, result and confirmation for each, with the date.
3. **The complete plugin from a local source,** with the skills in play: each skill activates for its intended requests, similar phrasing behaves the same, unsupported requests do not activate the plugin, every starter prompt completes.
4. **Routing evals in CI or on demand,** the five and three review cases from one file, each run through a coding agent in non-interactive mode with the server attached, a read-only sandbox and tool approval set to approve, resuming the thread for a follow-up case and checking which tools fired. Pass the prompt on standard input without a shell (a prompt was split at an ampersand through the Windows command shell). It is evidence about the metadata, not a promise about the platform. Run it against a local server in test mode.
5. **The video,** last, against production (`references/assistant-platform-review.md`).

## How you can tell it worked

- Without sign-in: an outside tool listing succeeds, an outside call with a forged subject is refused and an allowed address succeeds.
- A per-user limit exists and the edge backstop is an order of magnitude above one client's budget.
- The evaluation set, the routing evals and the video are recorded with dates.
