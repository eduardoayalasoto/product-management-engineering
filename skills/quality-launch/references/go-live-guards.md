# Going live, selling only what runs, guards and monitoring

Purpose: the first promotion in order, the check that nothing sold is unbuilt, the health route and its monitor, and the two rules about new guards and hosted checks.

Use it when: the product moves from a link shared with nobody to one strangers use, a page sells or promises anything, you add an automated guard, or you propose hosted checks. Procedure for later promotions is in `references/release-readiness.md`; people and communication are in `references/launch-checklist.md`.

## Go live: the first promotion

Enter it when the owner says the product is ready for a real audience, after the front door and its legal pages exist.

1. **Production resources, separate from development:** the domain in its order; an identity provider's production instance with its own keys, its email records and express consent to the legal documents at sign-up; a real payment account when the product bills; an empty production data store whose changes wait for the go like every production change; production values ready for the host, with **generated secrets generated afresh, never copied from development**. Production values go into the host only at step 3, after the working line is pinned to development values and the release line exists; before that the host deploys the working line to production, so values set early make its next push read and write production data. Each dashboard change gets a screenshot.
2. **The first release has the whole product as its range:** round 1 of the review covers everything the product holds, run before the release line exists, with the whole-product audits proposed. Say in the brief that nothing is live, so every finding is introduced. Run the paid-launch check on the exact version before production billing exists.
3. **On the owner's go, creating the release line is the promotion**, from a clean copy at the version the last round cleared: apply every data change and reread the ledger; pin the working line to development values; create the release line from that version and nothing else and point the host's production deploys at it; put the production values in the host, then start a fresh production deploy (a changed variable takes effect only on a new deploy, and build-time values only on a rebuild); attach the custom domain, wait for its certificate and check the fresh deploy serves on it. Repointing a name that already serves something is named in the go message and waits for the go.
4. **Propose hosted checks** as their own change, now that there is an audience.
5. **Done when** the production address serves the reviewed version (added and removed probes); every runtime beside the app runs production's build on production's keys; the health route answers ok; pages carry the identity provider's production public key; a stranger can sign up on a phone with the legal consent shown, and that account is read back in production's identity and data store; every token belongs to one environment, is scoped and recorded, time-boxed ones are revoked and the provider's command-line tool is signed out; temporary production keys are deleted or rotated; nothing sold is unbuilt; the legal pages match the code and the owner approved their text; no document still describes production as unbuilt (searched by phrase); the environments record holds the verified mapping with its date.
6. **Then propose the uptime monitor** on production.

## The paid-launch check: sell only what runs

One list in code marks each area live or not yet. Every page that sells or promises reads it: plan table and its lines, checkout, terms, privacy text, footer. What is not live says "coming soon", cannot be configured and shows no sample data pretending to run. Hold each legal sentence to the code in both states of every flag.

A test fails while anything sold or promised as live is unbuilt. It runs **outside the normal suite** as its own command, so no variable or skip can turn it off, and passes on the exact version before production billing exists and at every promotion after. **The flag flips the day the thing goes live**, with every "not yet" sentence about it, because a lagging flag lies the other way. Moving an area to "not yet" is a product decision with its pages to update.

## The health route and the uptime monitor

The route exists from the first deploy; the monitor is proposed once the done-when above holds, since development has nothing to watch.

- **The health route answers success with a configuration-and-data-store status only when the configuration parsed and the data store replied, and a service-unavailable status otherwise.** It returns a count, never a row. Keep it at that address and in that shape so a monitoring service finds it.
- **The monitor checks that route and asserts on the data-store field, not the status code alone**, confirmed from a second location, with a heartbeat for every scheduled job and an alert route proven by a controlled failure. Until that drill has run, report the monitor as not yet proven.
- **The status page is the owner's call** (public, members only, or none), decided before the monitoring service creates one. A public one is linked from the footer.
- **Screenshot the monitor's settings and record the status page address**; what it probes and who it pages live in the monitoring service, so that record is the only place the next reader learns them. Re-point it if the custom domain arrives after it.

## Guards and hosted checks

- **Never ship a new fail-closed guard in the same change as the product it guards.** A check that has never passed is indistinguishable from a broken build, and the host may silently keep serving the previous deploy. Land the product, confirm it, then wire the guard as its own change.
- **The build is deliberately not gated on hosted checks.** The local gate plus a human go is the whole gate. Propose hosted checks at go-live or when a second person starts pushing to the working line. They run what the gate runs except the authenticated path, and are wired as their own change after their secrets exist.

## How you can tell it worked

- The first release's log shows the order above, with production values entered only after the working line was pinned.
- The paid-launch test passes on the exact version and is not part of the normal suite.
- The monitor's drill (a controlled failure that raised an alert) is recorded, or the monitor is reported as unproven.
- No guard shipped in the same change as the thing it guards.
