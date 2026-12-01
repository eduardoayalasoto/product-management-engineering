# What happens to a request around the app

Purpose: the host mechanics behind release rules about limits, client addresses, deferred work and redirects. The questions are the same on any host: what answers before the app, what the edge can and cannot limit, which header carries the client's address, and whether deferred work survives the response. The answers are your host's, and they are dated: read its current documentation before relying on a number, and correct the line when it moves.

Use it when: you write or change an edge rule, read a client address, defer work past a response, write a redirect, or a deploy behaves differently with no change to explain it.

## The site and its configuration

- **Connect the host to the release line only.** Per-branch values are usually deploy contexts available on every plan; limiting a variable to build, runtime or function scope is often a higher plan feature. The simpler shape is two sites, each building only its own line, with preview deploys off; set the build filters right after creating a site through an API and read them back, since a created site may ignore them.
- **Build settings live in a file in the repository, not the dashboard**, so a fresh site cannot come up unconfigured (command, output folder, runtime major version).
- **The adapter that turns the build into functions is an input to every release.** Whether to pin it is a recorded decision: unpinned, a rebuild may re-derive the edge chain and a control you did not touch can change with no diff to show.
- **The host may not read your local environment file.** Every variable in the variables record must be set in the site's own environment; values compiled into the browser bundle are needed at build time.

## How the edge treats a request

With DNS-only in front of the host, everything before the app happens at the host's edge, in layers, and a layer that answers ends the chain: firewall rules by address or location, then a managed web application firewall (often a top plan only), then rate limiting, then password protection, edge code before and after the cache, the cache, serverless functions (where the app runs), redirects, static files, not-found.

On the plans a new product starts on there is usually no web application firewall and nothing for an origin seal (a proxy adding a secret header the app requires) to hang on. What is there is rate limiting, enough for floods, and a handful of firewall rules, enough to block one abusive address by hand; record any rule set in the integrations record with a screenshot.

### Rate limiting

- A rule is declared inline in edge code or in the site's configuration file; options such as method, excluded path and error behavior may exist only in the inline form. A rule that must match writes and leave reads alone is therefore an edge function that does nothing (a passthrough) with a rule attached. A passthrough that fails must let the request through.
- **The platform enforces the limit before your code runs.** A refused request gets a 429 and never reaches the app, possibly with no retry hint.
- **Enforcement lags by seconds,** so a smoke sees the first refusal a little past the number.
- **Rules are validated after the build and an invalid one is logged, not failed:** read the deploy log after touching them.
- Rule counts per site depend on the plan; know the plan before adding another.
- **Write limits are write limits** in an app where every write is a form action sent as a write-method request to the current page. Give a member surface and a public surface separate rules, because a public surface is often one shared address (an office, a classroom, a venue). State the numbers in the integrations record and pin them in a unit test that imports both configs. Exclude webhook routes from the member rule: a provider retries in bursts and a refused webhook is a lost event.

### An edge-refused action never returns its error shape

The action never ran, so the browser's awaited call rejects with a generic transport message. Route every awaited action through one client helper that converts a rejection into the error shape screens already render, with a generic honest message (the browser cannot read the status), add an error boundary for whatever still throws, and unit-test both paths. The structured retry delay comes only from the per-actor budget inside the action; the edge sends none.

### What the edge cannot do

- **Per-actor fairness** is a data-store-backed budget inside the action, with budgets in the architecture document.
- **Bot challenges** only where abuse shows.
- **A web application firewall and an origin seal** wait on a plan or host that has them. Introducing a proxy in front of a host that does not support one is a hosting decision, not a configuration; until then forwarded-address headers are caller-supplied and never trusted.

## Client address and deferred work

- **For an app-side per-address limit, read only the address header the host itself sets.** Validate it as an address, normalize mapped forms, fall back to loopback only when the app address is local, refuse a deployed request with no usable address rather than giving it a shared bucket, and store a keyed daily hash, never the address.
- **Work deferred past the response relies on the runtime keeping the process alive.** Treat it as unverified until seen working on a deploy: if it is lost, the response is unaffected and only the deferred writes go missing, so the post-deploy smoke checks for the row its own call wrote. Deferred calls throw outside a request scope (a unit test calling a handler directly); catch that and count the work as unscheduled.

## Verifying and redirects

- **Nothing runs locally: a development server has no edge.** The proof is the deploy log plus the smoke, which trips the member rule with write-free requests (a signed-out request that redirects, or one to an identifier that does not exist), checks the health route still answers while your address is refused, checks the other surface is still open, and runs last because it refuses your own address for a minute.
- **Re-run it after every deploy,** not only the one that added the rules: identical configuration has been seen to enforce, stop and enforce again, most likely from an unpinned adapter.
- **A redirect target with no query of its own can inherit the original query** and loop. Give every redirect that drops a parameter a nonempty query of its own, and pin that in a unit test, since the local gate has no edge to reproduce it.

## How you can tell it worked

- The deploy log lists each rate-limit rule as valid, and the smoke tripped the member rule without a write.
- A unit test pins the numbers of both rule sets and the redirect queries.
- No code reads a forwarded-address header other than the one the host sets.
