# The environment schema, host values and the history leak audit

Purpose: The contract of the environment schema, how to set values on the host safely, and how to audit repository history for leaked secrets before go-live.

Use it when you write or review the schema, set values on the host, or audit a repository before go-live. What to add per variable is in `references/variables-and-schema-in-depth.md`.

## The schema's contract

Runtime configuration is validated in one schema module; a required value missing is a refusal to build and to boot.

- It runs from the build configuration at build and dev start, not only on the first request: a public value is inlined when the build runs, so a boot check comes after the leak and static chunks are served with no request-time check at all.
- Keep the module pure (no server-only marker) so the build config and unit suite can import it; wrap it in a server-only module for the app.
- An empty string counts as unset. Drop empty values before parsing, since a bare `KEY=` copied from the example would otherwise pass a plain string check.
- A failure lists every problem in one message and never echoes a value.
- Check each key's shape where the vendor gives one, and make every public-prefixed key refuse a secret-shaped value. A unit test pins the refusal and that the message does not contain the secret. (A product's environment file once held the identity provider's secret key in the publishable variable; it was caught before anything was built with it.)
- A production build refuses every development-only value and a local evaluation switch unless the app URL is loopback.
- A host that scopes secrets away from the build still gets the public half and whatever the build reads validated at build; the server-only remainder is checked at boot.
- Required and optional differ and the schema says which; an optional value absent turns a feature off, pinned in both directions.
- Test-only and build-only values are checked by their harness or script, never by the runtime schema.

If a build or dev server ever ran with a secret in a public variable, that secret was served (inlined into every client chunk or handed out by the dev server). Rotate it.

## Setting values on the host

- The host does not read the local file. Every variable the deploy needs is set in the site's own environment, and public values must be present at build time.
- Any change takes effect only on a new deploy, and build-time values only on a rebuild.
- Mark every secret as secret. A plain host variable can be read back by anyone with access to the site or an account token; one marked secret is write-only once saved, so the operator's file may be the only readable copy.
- A secret never goes on a command line. Pass it on stdin or name the variable holding it; arguments land in shell history and process listings. Where a tool takes the secret only as an argument (a database tool's connection-string flag), expand it from the operator file's variable so the value never reaches history or a transcript, and run it only where nobody else can read the process list: the operator's machine, or for a development string only a CI runner with command echo off. Production's string stays on the operator's machine. A password a session printed is rotated the same day.
- Provider work by an agent runs on a token the owner issues for it, scoped to one environment where possible and recorded, otherwise short-lived and removed afterwards (`references/provider-access-who-holds-what.md`); any scratch dump that held values is deleted in the same session.
- At go-live the product branch's deploy gets development values or it writes to production.

## Leak audit of repository history before go-live

- Every secret a local secrets file ever set in history is rotated, and none of those files is tracked except a template with no secret.
- Make the clone whole first: confirm it is not shallow (otherwise fetch the full history), then fetch every branch and tag, and on hosts that expose them, every pull or merge request ref. List every env-style file any ref reaches with a full-history, no-replace-objects log restricted to env-file name patterns.
- That list cannot show a commit no ref reaches any more, which the host may still serve by id (a force-pushed or deleted branch, a moved tag, an expired merge request, a fork commit). Once code has been on a code host, rotate every secret still live that such a file could have set, listed or not. A development or test key is a secret; a placeholder or public-by-design value is not. Judge each without printing it.
- Rotate as for a leaked key, a password inside a connection string included. Never rewrite history to hide them: clones and forks keep the commits.

## How you can tell it worked

- A build with a missing required variable, a half-set pair or a secret in a public variable fails with a message that names the problem and prints no value.
- No secret ever appears on a command line or in a transcript.
- A leak audit lists every env-style file in history and each live secret it could have held was rotated.
