# Assistant platform listing: the server as the platform calls it

Purpose: what an assistant platform adds to any remote MCP server: what each request carries, what its sign-in client needs, how a tool declares it needs sign-in, how to limit shared callers, and how to test it all before approval.

Use it when: you build the endpoint, its sign-in or its address checks for an assistant platform, or test a plugin before approval. Package rules are in `references/assistant-platform-package.md`; the anonymous surface itself is in `references/anonymous-surface.md`. The anonymous surface, shared addresses and testing are in `references/assistant-platform-anonymous-and-testing.md`.

## What every request carries

The platform puts hints in the reserved metadata field of each request's parameters: locale, a user-agent hint, a coarse location (any part may be missing), an anonymized user id for rate limiting, an anonymized conversation id and an anonymized organization id, plus call, item, progress, trace and window ids. The user and session ids can also arrive as headers beside trace headers. A first connection's initialize may carry no metadata.

- **Accept the metadata field in the parameters of every request.** The protocol reserves it, and a server that validates parameters strictly and refuses unknown keys answers every tool call with an invalid-parameters error. A server had exactly that parser, found in code before its first call from this platform, because its other clients never sent metadata.
- **Keep none of it unless a feature needs it,** and name on the privacy page what is kept. Logging key names, never values, is enough to see what arrives; log a key that looks like an id, an address or a key as "?", and give the logging an end date the privacy page states.
- **Hints, not facts.** User agent and location are never grounds for an authorization decision, and the server works without them. A default that needed the user's local time came out in UTC because the location had a country and no time zone; a product named a new room after the event instead.
- **The anonymized user id is an identity only when the platform sent the request** (see the anonymous surface below).
- **The platform may try a newer protocol version first.** A connection's first request carried a newer version header and a method header; the server, which spoke two older versions, refused it with a 400, and within seconds the platform sent a classic initialize and continued on the older version. That 400 is what it falls back on, so answer an unknown version header with it, and log the refusal.

## Sign-in

The platform runs the authorization-code flow with PKCE as the client. The server and its authorization server need:

- **The protected-resource document** names the exact MCP address as the resource and the authorization server's exact issuer. An unauthenticated request gets 401 with a bearer challenge pointing at that document.
- **Authorization server metadata** with the same issuer string, authorization and token endpoints, **a code-challenge method list that includes S256** (servers are unsupported when it is omitted or lacks S256), support for client metadata documents (preferred when available) and/or a registration endpoint (registered once per connection and reused), and token endpoint auth methods the client uses (none for a public client, or a signed-key method with its key set at a well-known path on the client's origin). The platform requests the advertised standard scopes by default, so enable every advertised scope for the client.
- **The audience.** The platform appends the resource address to both the authorization and token requests. The authorization server copies it into the token, and the MCP server checks signature, issuer, audience, expiry and scopes on every call.
- **The issuer parameter in responses is a choice that decides the client id and redirect address.** If the authorization server advertises support, returns the issuer parameter in every success and error response exactly equal to the issuer, and lists the same issuer, the platform uses a stable redirect and stable client id; otherwise it uses a per-connection redirect and client id. Advertising support and then omitting it from one response, or returning a different string, makes the platform reject that response, so set the flag only after seeing it on an error response too. Either way, copy the exact redirect address the platform's management page shows into the provider's allowlist.
- **Keep the client valid.** If the authorization server expires, deletes or replaces the registered client or secret, users and reviewers get an invalid-client error.
- **What it cannot do:** client-credentials, service-account or signed-assertion bearer grants, custom API keys, customer-provided client certificates. A server whose only credential is a long-lived token needs real sign-in before it can be a directory plugin.
- **Ask for the least.** Users are told every permission requested; request only the scopes the listed tools use.
- **Worth it for a product with accounts:** sign-up inside the sign-in window (prove it with a fresh sign-up ending in a successful production tool call); honoring an earlier identity-token hint on reauthorization; one read-only profile tool, marked for the platform, so users can tell connected accounts apart; for enterprise domain restrictions, identity discovery with an email claim and a user-info endpoint returning a verified email.

## Which tools need sign-in

Declare it on every tool, even when the whole server has one policy: a tool without the declaration inherits whatever default the server advertises.

| Declaration | Means |
|---|---|
| No-auth scheme | Callable anonymously |
| Sign-in scheme with scopes | Needs sign-in with those scopes |
| Both | Starts anonymous; signing in unlocks more (package type mixed) |

Mirror it in the metadata field for clients that read only that. For the platform to show its sign-in prompt on a tool, it needs both halves: the declarations plus the protected-resource document, and at run time an error result whose metadata carries a challenge value with an error and a description. Whatever a tool declares, the server verifies the token on every call.

## How you can tell it worked

- A tool call carrying the metadata field succeeds (a test), and an unknown version header gets the 400 fallback.
- Without sign-in: an outside tool listing succeeds and an outside call is refused. With sign-in: the portal's connect succeeds with the test account.
- A per-user limit exists and the edge backstop is an order of magnitude above one client's budget.
