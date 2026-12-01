# Stages 9 to 11 in detail: go live, every release, what comes next

Purpose: Taking the product to real users, running releases afterwards, and proposing what to build next.

Use it when you go live, run a release, or answer "what is next". The front door is in `references/stage-front-door.md`.

## 9. Go live

**Produces.** Production resources separate from development: identity instance with its own keys, email DNS and legal consent on; a real payment account and the billing file applied, if billing; a production database with every migration applied through the unlinked tool against its own connection URL and the ledger read back; the host's production environment with secrets generated afresh (never copied from development), set only at promotion after the product branch is pinned to development values; the production branch and the custom domain on the production site. Each dashboard change gets a screenshot.

**Enter it** when the owner says the product is ready for a real audience, after the front door and legal pages are live.

**Done when.** See "Go-live evidence" in `SKILL.md`; the same list is the go-live step of `/pm:quality-launch`.

**Doing it well.** The first release's review covers the whole product and runs before the production branch exists; whole-repository audits are proposed. On the owner's go, creating the production branch from the cleared commit is the promotion, in this order: apply what is pending, pin the product branch to development values, create the production branch, set production values and deploy again, attach the custom domain. From then on the product branch never builds with production's values; give it development values or a development site. Hosted CI is proposed as its own change.

Once done-when holds, propose an uptime monitor on the health route: who is paged and a status page the owner chose before it exists (public and linked from the footer, members only, or none). Record it with a screenshot. A production deploy nobody watches is a deploy that is down (`/pm:measure-operate`).

**Owner's part.** The domain zone and nameservers (turn zone signing off first); the production database project; the production identity instance, its own social sign-in clients, legal-consent switch and payment account; every token the agent uses, made and recorded; the provider tool signed in then out; setup secret keys made then deleted; time-boxed tokens revoked after the rest is checked; and the go each production step waits for.

## 10. Every release after

**Produces.** The release checklist with evidence, an independent review of the whole unreleased range, audits proposed on the release's changes, the owner's go, the promotion and the checks after. At each release the agent instructions get a pass, the plan's status is current, the previous release narrative moves to history, and finished stage briefs move with it.

**Done when.** The post-promotion checks pass (`/pm:quality-launch`).

## 11. What comes next

**Produces.** A proposal, not a build. The agent proposes the capability whose trigger fired (`references/capability-proposals.md`), the owner says go, and the next phases enter the plan, each with its own done-when. There is deliberately no default stage here: what follows depends on the product.

## How you can tell it worked

- Production's address serves the reviewed commit and every token is scoped, recorded and, if time-boxed, revoked.
- The product branch never builds with production values after go-live.
- After go-live the plan lists the next capability with its trigger instead of a default build.
