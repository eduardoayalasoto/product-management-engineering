# The domain in order, proxy or DNS-only, and before the first users

Purpose: The order a custom domain comes up in, which hosts sit behind a proxy, and what to tighten before the first users.

Use it when you bring up a custom domain, choose proxy or DNS-only per host, or run the pre-first-users checklist. Credential rules are in `references/provider-access-who-holds-what.md`.

## The domain, in order

Each step waits until the one before is verified, because each vendor checks DNS before it issues anything. Where one site still deploys the product branch, step 3 comes last, at the promotion, after step 4's keys.

1. The owner adds the zone and checks imported records against current DNS (the apex, every subdomain, mail and verification records), adds any the scan missed, and sets every imported A, AAAA and CNAME record to DNS-only unless the table below allows that host behind the proxy (providers often proxy them by default when a domain is added in the dashboard). Turn zone signing (DNSSEC) off at the registrar if it is on, since changing nameservers with it active can make the domain unreachable. Then change nameservers and wait until the zone shows active; turn signing back on from the new provider afterwards. Some host-provided DNS does not support zone signing; keeping it means external DNS.
2. Email and identity-provider records, exactly as each vendor lists them and DNS-only, until each shows verified.
3. The host's custom domain on the site that will serve production. Repointing a record that already serves something (apex, www, a host the owner's site or mail uses) waits for the owner's go. Where one site still deploys the product branch on development values, attach the domain at the promotion, once the fresh production deploy is the one serving: attached earlier, strangers who find the domain sign up into development. When the domain is the apex or www, hosts often add both, so both need records. The certificate follows once records verify, typically within the hour.
4. Production's keys on the host at the promotion step and not before: after the product branch is pinned to development values and the production branch exists, because until then a push deploys to production. Then a fresh deploy; the owner deletes the setup's own secret keys once the rest of go-live's done-when is checked, since reading the first account back needs a secret key. Production identity keys refuse sign-in on any host but the configured domain, so check sign-in on the domain once its certificate is issued.

A hostname minutes old fails for some third parties. A webhook registration or vendor verification right after the record was made can fail to resolve for about twenty minutes, and a resolver that asked before the name existed keeps its "no such name" answer for the zone's negative TTL. Retry on a timer rather than debug.

## Proxy or DNS-only, host by host

Keep one table in the environments doc: every hostname, whether it goes through the proxy, and why.

| Host | Through the proxy? | Why |
|---|---|---|
| Static or function host that does not support a proxy in front | No, DNS-only | No certificate provisioning behind it and a cache that outlives a deploy; so no proxy firewall and no origin seal; flood limits are the host's own, and only the host's client-IP header is trusted |
| Long-lived app host | Either | Proxied, the zone's TLS mode must be the full one (the strict mode may not work as intended); a nested subdomain stays DNS-only unless the zone has an advanced certificate product |
| A server of your own with a valid certificate | Either | Proxied, with the strict full TLS mode; a new server has its certificate and reads ready before the record moves |
| Email, identity-provider and verification records | No, DNS-only | the vendor's records, exactly as listed |

- The TLS mode is one setting for the whole zone unless a configuration rule sets it per hostname, so a zone holding two kinds of origin needs that rule.
- A proxied host is what makes the origin seal possible (`references/capability-proposals-rows.md`).
- A proxied hostname can get the zone's own robots file; a DNS-only host serves the origin's untouched. With bot-preference sync on and an AI-crawler policy set to block, the proxy prepends managed lines to the origin's file or serves its own, and its training disallow names a crawler token that also governs grounding in some assistants, so the site drops out of those answers. After nameservers change, read the served file on every proxied host (not the repository's) and keep the block only if the owner meant it; the owner turns it off in the dashboard.

## Before the first users

- Every token belongs to one environment, is scoped and recorded; time-boxed ones are revoked and the identity provider's command-line session is signed out.
- Setup secret keys are deleted; where the app's own were used they are rotated, every holder updated.
- Every host secret is marked secret, above all the irreplaceable generated keys.
- Operator environment files have a copy in a password manager (a holder like any other, never a place a command runs), listed in the copies table and updated at every rotation.
- On every proxied hostname the served robots file says what the owner meant.
- An outside monitor watches the health route and the identity provider's sign-in host (`/pm:measure-operate`).
- The owner decides what defaults leave open, each applied on their go: on proxied hostnames a minimum TLS of 1.2, HTTPS forced, and HSTS with a short max-age first and no subdomain or preload clause until every subdomain serves HTTPS (a browser enforces it for the whole max-age; a DNS-only host sends its own, so read the served header first); a CAA record only once it names every authority that issues for the domain (host, proxy, identity subdomains), since one left out stops that certificate renewing; zone signing where the DNS provider signs, with the DS record added at the registrar; DMARC past monitor-only once every sender is aligned; TLS to the database enforced. A first product audit found minimum TLS 1.0, HTTPS not forced, no HSTS, no CAA, no zone signing and monitor-only DMARC, all left at defaults.

From the first promotion on, production changes only on the owner's go: migrations, deploys, configuration (`/pm:quality-launch`). Before it, the agent's production writes are the setup the go-live list names. Development stays the agent's to change while nobody else depends on it. Before hosted CI or a second operator, operator files get a copy in a password manager and each operator gets tokens of their own; CI gets development-only tokens, and production's operator secrets never reach CI.

## How you can tell it worked

- The served robots file, HSTS header and TLS minimum on each proxied host match what the owner decided.
- New users signing up on the domain land in production's identity instance and database, not development's.
- Each hostname is in the proxy table with its reason.
