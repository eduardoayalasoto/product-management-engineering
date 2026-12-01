# Environments, configuration and secrets

Keeps development and production apart and says how configuration and secrets move between them. Use it when you set up an environment, add a variable, hand a credential to an agent or rotate a key.

## The split

| | Development | Production |
|---|---|---|
| App | Runs on the developer's machine, plus an optional deployed development site | Deployed from the production branch only |
| Identity | The identity provider's development instance | Its production instance, with its own keys |
| Data | A development database project of its own (or, by the owner's choice, a branch of production) | The production database project |
| Configuration | A local file, never committed | The host's own environment variables |

- The app refuses to build and boot on a partial configuration.
- Never pair one environment's identity instance with the other's database, even for a day: each sign-in writes rows keyed to that instance's user ids.
- A placeholder in the environments doc means "not yet"; the stage that creates the thing fills it.

## Record the verified mapping

- Record which project, branch or instance each environment uses, each database's major version, the check date and the command that showed it. Re-read it, never remember it: mappings move (a development database can be promoted to production).
- Never infer the target from a per-machine file (an MCP server's config, a CLI link). The last thing it named may have been production.
- A development branch of the production database can hide: it is a child of production and may not appear in project listings. The owner reads it in the provider's console.
- Once the product runs more than its host builds, the mapping becomes an inventory of every account, machine, runtime, hostname and operator checkout per environment, read from providers and dated.

## Branches and operator commands

- The product branch is where work lands. The production branch moves fast-forward only, after the local gate, an independent review and a human go. Until it exists, every push to the product branch deploys, so every push needs a review first.
- At go-live, scope the product branch's deploy to development values (a per-branch variable) or run two sites that each build only their own branch. Otherwise it writes to production.
- One operator checkout per environment. Production's sits at the production branch's tip and refuses a tree that differs or has local changes.
- Operator tooling has no production default: a command that names no target is refused before any request.
- Refuse any option a command does not read. Never echo a value, even in a refusal.
- A secret goes in on stdin or by naming its variable, never as an argument (history, process lists).
- A preview tunnel to a development server is public: development only, sent to the owner only, never in a deployed runtime's configuration, closed afterwards.

## Variables

Every new variable gets three things in the same change: a placeholder in the committed example file, a row in the variables doc, and a line in the schema that fails when it is missing.

Variables doc columns: name, used by, scope (server, client, test, both), source, rotation (what it costs), risk if leaked (none, low, medium, high, critical).

- No secret is ever client-side. Only the framework's public prefix reaches the browser, and every such value must be safe to publish.
- The schema runs at build and at dev start, not only at boot, because public values are compiled into the bundle. An empty string counts as unset. A failure lists every problem and never echoes a value. Each key's shape is checked where the vendor gives one, and a public variable refuses a secret-shaped value.
- Kinds and handling: the app's public URL (set on the deploy; every URL handed out is permanent); generated secrets (cookie signing, token peppers: generated now, production's generated afresh, never copied); irreplaceable keys (encryption keys, link signing: keep an off-machine copy, list as irreplaceable); database and identity secret keys (critical); webhook signing secrets (empty until needed); optional switches (empty means off, not broken); development-only switches (a redirect that sends all email to a discard address: gated on the dev server and their own flag, refused by every production build and deploy); pairs (both set or both empty); operator values (one per environment, read only by scripts).
- If a build or dev server ever ran with a secret in a public variable, that secret was served: rotate it.
- The host does not read the local file. A change needs a new deploy (a rebuild for build-time values). Mark every secret as secret.

## Where every copy lives, and rotating

Every holder keeps its own copy: the host, each worker, each box, the operator files. Once there is more than one, keep a table: secret, made by, copies in each environment, read at runtime by, what happens if lost. Include copies that should not exist (stale worktrees, backups of env files) and ones that are missing.

A planned rotation revokes last:

1. Make the new value beside the old where the vendor allows two.
2. Put it in every holder, operator files included, and deploy each. A push redeploys only the app.
3. Check it through a path that uses each holder (a real email, a real ping).
4. Revoke the old value. Update the operator file before the next deploy or the deploy puts the old value back.

Keys that seal stored data, and link-signing secrets, rotate only after a leak, with a re-encryption or reissue pass. Log each rotation.

## Who holds provider access

- The owner creates every provider credential the agent uses; the agent mints none (app-generated secrets excepted).
- Ask for the smallest token the vendor offers, one per environment, and record it when made (permissions, maker, expiry, rotation cost); some cannot read their own policy back.
- Where only account-wide tokens exist, time-box and revoke them after setup; sign out CLI sessions too.
- Setup secret keys made for the agent are deleted afterwards; if it used the app's own, rotate them.

## The domain, in order

Each step waits for the one before it to be verified.

1. The owner adds the DNS zone, compares imported records with current DNS, sets records to DNS-only unless a host is meant to sit behind the proxy, turns DNSSEC off before changing nameservers and waits until the zone is active.
2. Email and identity-provider records, exactly as listed, DNS-only, until verified.
3. The host's custom domain on the site that serves production. Repointing a live record waits for the owner's go.
4. Production keys on the host only after the product branch is pinned to development values, then a fresh deploy.

A new hostname fails for some third parties for about twenty minutes: retry on a timer. Keep a table of every hostname, proxied or not, and why. Before the first users: tokens scoped and recorded, setup keys deleted, secrets marked, operator files copied to a password manager, served `robots.txt` read on every proxied host, an outside monitor on the health route and sign-in host, and the owner's decision on minimum TLS, forced HTTPS, HSTS (short max-age first), CAA, DNSSEC and email policy.

## Pre-go-live checklist

- [ ] Production identity and database have their own keys; none shared, operator credentials included.
- [ ] Every secret a local env file ever held in history is rotated; none of those files is tracked except a template. History is never rewritten to hide them.
- [ ] Every public variable is safe to publish.
- [ ] Every deploy variable is set on the host; secrets marked; generated secrets fresh.
- [ ] No development-only value exists on a production holder; the production build refuses one.
- [ ] Irreplaceable keys have an off-machine copy; the example file and variables doc list every variable the code reads.

## How you can tell it worked

- Every variable the code reads has a row stating where it lives in each environment.
- A one-line check names which database and identity instance each environment uses, with the date.
- A rehearsed rotation retired a key with no holder failing.
