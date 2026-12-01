# Uptime monitoring

Know the product is down before its users do: what to check, from where, how alerts are routed and how status is communicated. Use it when you publish an app, add a health route or scheduled job, set up monitoring, or someone asks "is it down".

Watch production from outside it and tell someone who can act. Keep the monitoring service the owner already uses; these rules hold on any service with several check locations, content assertions, heartbeats and an API. Propose monitoring once going live is done (`/pm:app-lifecycle`), in its own change, and link the status page from the footer. Add monitoring for each new scheduled job and runtime afterwards.

## What holds, on any service

1. **One location is a false-alarm machine.** A blip between one checker and the host looks like an outage. Confirm a failure from a second location before anyone is woken.
2. **"Up" is not "working".** A page can answer success over failing payment webhooks, a paused database, an expiring certificate or domain, or a down sign-in provider. Check content, not the status code: a health route proving the database answered, with an assertion on that field. Watch certificate and domain expiry and every dependency the product cannot work without.
3. **Scheduled jobs fail silently.** Each job pings a heartbeat on success; the monitor alerts when the ping does not arrive within its grace period. For jobs scheduled in the database, either ping on success or assert, in the health route, on the newest successful run's age (`/pm:app-lifecycle`).
4. **A monitor running on what it monitors cannot vouch for it.** If product and monitor share a host, database or region, the outage that matters takes both down. Run checks and the status page outside the product's infrastructure.
5. **No alert route is the default failure.** Setup is done only when a controlled failure and its recovery notice reached the person who should act.
6. **Heartbeat URLs, tokens and webhook URLs are secrets.** Anyone holding a heartbeat URL can report a dead job alive. Never put one in a chat, commit, log or command. When a tool returns one, it goes straight into the secret store and is used through its variable (`$JOB_HEARTBEAT_URL`) from then on. Issuing a new one does not always retire the old: check, and rotate when exposed.
7. **Uptime with gaps is not 100%.** Minutes with no check are unknown, not up, and a paused monitor measures nothing. Report the covered time beside every percentage.

## Setting it up

1. **Inventory the dependencies.** Public address and health route, database, identity provider (including its sign-in host: sign-in can fail while every page answers success), payment webhooks, every scheduled job, every other runtime. Each gets a check or a heartbeat.
2. **Decide what the status page shows before anything is created.** Public, members-only or none, and which components. A public page publishes something, so it is the owner's call. Some services create the app and its public page in one call: tell the owner what it would show. Scheduled jobs and internal services usually stay off a public page.
3. **Reconcile before creating.** List existing monitors and compare targets. A monitor on the same target asserting less (status code only, where a database field is required) is not the check: create the full one and have the weaker removed. Read back a create whose answer was lost before retrying, and reuse its idempotency key where the service takes one.
4. **Create content, expiry, job, dependency and outside-runtime checks**, storing every heartbeat URL as a secret the moment it returns. If the service's create call would publish a page the owner declined, the owner creates that part in the dashboard; declining a page never means going without a monitor.
5. **Set the alert route with the owner**: who gets alerts, through which channel. Channels are often a dashboard step only a person can take; say so and wait.
6. **Prove it.** Cause a failure on purpose and watch the alert arrive, then end it and watch the recovery arrive. A check that fails from every location (an expected 200 on a path that answers 404) also exercises second-location confirmation. A heartbeat never pinged may never alert, because deadlines can start at the first ping: ping once through the stored secret the way the job will, then miss a run. Clean up what the test created. Until then, report the setup as "not yet proven".
7. **Record each monitor and its proof** in the environment record: target, where alerts go, what was proven, on which date.

## Reporting status

Report what was checked, from where and over what time. "Down" and "unknown" differ, as do "up" and "not checked yet". A status page that has not run its first check is not "all systems operational".

When an incident is open: state what users see, since when (in the checker's time zone), what is being done and when the next update comes. Close with recovery time and the cause once known, and hold a blameless review (`/pm:measure-operate`).

## Limits to name to the owner

Agents often cannot manage alert channels, delete monitors, invite teammates, change billing or publish incident updates. Checker addresses may not be published, so a site admitting only allowlisted addresses cannot be checked. Say which of these apply to the service in use.

## How you can tell it worked

- A controlled failure, confirmed from a second location, reached the person who should act, and so did its recovery.
- Every scheduled job has a heartbeat or a health-route assertion on its newest successful run's age.
- Uptime figures state their coverage.
