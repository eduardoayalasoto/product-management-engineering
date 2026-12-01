# The server: who may call it, the route, limits and log

Purpose: the rules for the hosted endpoint that outside agents connect to.
Use it when: you build or change the route, its sign-in or its limits, or need the first-call and error rules (the anonymous-surface decision is in `references/anonymous-surface.md`).

## The first call

- **Refuse a missing workspace by default:** "organization not found", with "Open your organization's dashboard before connecting".
- **Provision on the first authorized call only when the owner chooses agent-started sign-up**, with membership required and automatic first-organization creation enabled at the provider. Verify the token and spend the admission budget before creating anything.

## The route

- **Stateless HTTP with JSON replies.** A POST runs messages; no session id, no streaming channel, no batches (refuse and log them), no resources or prompts. Answer the client's protocol version when supported and the newest otherwise.
- **Accept the reserved metadata field on every request.** Clients send hints there on every call; a schema that refuses it breaks real clients. Keep strict input checking on a tool's arguments, never on the request's parameters.
- **Check headers before the body:** content type JSON (else unsupported media type), accept naming both reply types (else not acceptable), body through the one bounded reader (16 to 64 KB is plenty).
- **GET and OPTIONS without credentials get the same 401 and challenge as POST**, so a native client that probes first discovers sign-in; with credentials, method not allowed. Other methods are method not allowed without reading a credential.
- **Every 401 carries the challenge header** pointing to the path-specific resource-metadata document, plus an invalid-token marker when a credential was presented.
- **Discovery is public, open to any origin, cached an hour:** the protected-resource document at the path-specific address and at the root alias, both naming the exact endpoint; the authorization-server document relays the provider's after checking its issuer, and answers an uncached bad-gateway when the provider cannot be read.
- **The route grants no cross-origin browser access.** A request with no fetch metadata and no origin is a native client judged by its bearer alone; one that carries either must be same-origin by the app's origin check.
- **Discovery paths and the route bypass the session middleware;** the route authenticates the bearer itself and never reads a session cookie.

## Errors: three layers

| Layer | When | Shape |
|---|---|---|
| HTTP | Authentication, organization, membership, rate, negotiation, size | The product's error object, with the challenge header on 401 and retry-after on 429 |
| Protocol | Malformed JSON, invalid request, unknown method or tool, invalid arguments | A standard protocol error |
| Tool | The call ran and the product refused it: not found, a limit, a lifecycle state | HTTP 200, error flag set, the error object as text, no structured content |

**A verifier or membership outage is "authorization unavailable" (503), never 401.** A 401 sends the client through the whole sign-in flow, which cannot repair an outage. A budget refused inside a tool call follows the tool layer and carries the retry delay in the error object as well as the header.

## Limits

- **An admission budget per verified user, spent before the membership lookup,** keyed on the user alone, not the client: registration is open, so a client id costs nothing to mint, and a refused member could otherwise multiply live lookups.
- **One workspace budget shared by every surface, token and client** (for example 30 a minute free, 120 paid) is simpler to explain on a pricing page than one per surface.
- **The unauthenticated path is still open.** Invalid credentials spend no actor budget and each refusal writes a log row, so a flood of garbage bearers costs a call and an insert each. Set an edge backstop high: directories' servers call from shared addresses.

## The per-call log

- **One function writes every row,** so no surface drifts; auth functions report the caller as they establish it, so a refusal still says who it was.
- **Columns:** time, source, auth kind, method (or route pattern), tool, workspace, a countable actor (token row id, or a keyed hash of the user), client label, status, outcome (ok or the error code, including tool errors inside a 200), duration.
- **Client label** comes from the verified OAuth client id first, then the client's self-reported info, then the user agent; self-reported info never attributes a write.
- **No arguments, content, addresses or tokens.** Retention is a number the privacy page states and a test holds equal to the job that enforces it (13 months is a reasonable default).
- **Written after the response,** so logging never delays or changes a reply; a failed write is counted and dropped.
- **To learn what a client sends, log shapes, never values:** header names, parameter key names, protocol versions. Names are the caller's text too; drop one that looks like an address, id or key. A diagnostic never costs the row; retry a write only after an error that proves nothing was written.

## Proving it

- **Prove a real sign-in grant outside the gate** with a script driving registration, PKCE, sign-in and consent (with an explicit choice between two organizations), code exchange and a tool listing, against a test environment only; it prints allowlisted claims, statuses and tool names.
- **Have the owner prove the endpoint with one real client against production,** and record client, date and what was called.
- **After every deploy:** the three discovery documents answer 200; an unauthenticated POST to the member endpoint returns 401 with the path-specific metadata address and no invalid-token marker; the log holds the smoke test's own row.

## How you can tell it worked

- An unauthenticated probe gets the challenge, a signed-in client lists and calls tools, and a demoted member is refused on the next call.
- Each of the three error layers has a test, including "outage is 503, not 401".
- The log shows the smoke test's row with client, outcome and duration and nothing from the request body.
