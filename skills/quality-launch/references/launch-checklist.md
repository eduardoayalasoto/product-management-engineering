# Launch checklist

Purpose: everything needed around a launch beyond the technical gate: first promotion, people and communication, support readiness, monitoring, launch day and the first days after.

Use it when: a product or major feature goes into real use for the first time, or for an audience that has not used it. The technical preconditions are in `references/release-readiness.md`; principles are in `references/release-gate.md`.

## 1. Decide that it is ready

- The owner has said the product is ready for a real audience, after the front door and legal pages exist.
- Earlier gates are demonstrated or have a recorded exception.
- Success criteria and the first metrics are defined (`/pm:measure-operate`).
- Launch is not scheduled on a day the project profile forbids (for example, a Friday), or when the people who would fix problems are away.

## 2. Production resources, separate from development

- Domain, certificates and provider access scoped and recorded.
- An identity provider production instance with its own keys, mail records and express consent to the required legal documents at sign-up.
- A real payment account connected when the product bills.
- A production data store, created empty; its migrations wait for the go, like every production change.
- Production secrets generated afresh, never copied from development; set in the production environment only at the moment of promotion, after the working line is pinned to development values (otherwise the next publication reads and writes production).
- Every provider change has a dated screenshot.

## 3. The first promotion

Run the release readiness procedure with the whole product as the range. The review round covers everything the product holds, before the release line exists, and the brief says nothing is live yet so every finding counts as introduced. In order, from a clean copy at the reviewed version: apply every data change and reread the ledger; pin the working line to development values; create the release line with the reviewed version and point production at it; put production values in place and start a fresh production deploy (a configuration change takes effect only on a new deploy, a compiled-in value only on a rebuild); attach the custom domain and wait for the certificate. Repointing a record that already serves something is named in the go message and waits for the go.

Done when: production serves the reviewed version (added and removed probes); every runtime beside the app runs production's build with production's keys; the health route answers; a stranger can sign up on a phone with consent shown and the account is read back from production's identity and data stores; every token belongs to one environment, is scoped and recorded, and time-boxed ones are revoked; nothing sold is unbuilt; legal pages match the product and the owner approved their text; no document still describes production as unbuilt; the environments record has the verified mapping and date.

## 4. People and communication

| Item | Check |
|---|---|
| Stakeholders | Each group told what changes, when and what they must do (`/pm:stakeholders`) |
| Users | Release notes drafted in user terms (`/pm:cadence`); training or guide ready for the first users |
| Support | Channel, hours, escalation and known issues given to support before launch; a way to report problems |
| Internal teams | Sales, success, operations and documentation briefed; the people who maintain what is replaced know the date |
| Message owners | Who sends each message, when, and through which channel; all drafts approved |
| Rollback | Who decides, how fast, and whether it has been rehearsed |

## 5. Monitoring

- A health route that answers success only when configuration parsed and the data store replied, returning a count, never a row.
- An external probe of that route that asserts on the data-store field, not only the status code, confirmed from a second location; a heartbeat for every scheduled job; an alert route proven by a controlled failure. Until that drill has run, report the monitor as not yet proven.
- Decide whether there is a status page and who may see it before the monitoring service creates one.
- Record what the monitor probes and who it alerts, because that lives in a service the repository does not show.
- Land new fail-closed guards (strict checks that block a build) as their own change after the product is confirmed, never together with the product they guard; propose hosted automation once there is an audience or a second contributor.

## 6. Launch day

- Re-run the checks yourself on the exact version; read the real exit codes.
- Promote, verify in order, then smoke last.
- Watch the metrics and the support channel at agreed intervals; keep the rollback decision-maker reachable.
- Announce only after verification shows the new version serving. Never announce a listing as live before it serves the version.

## 7. First days

- Review adoption and incidents daily at first (`/pm:measure-operate`).
- Record issues as registers (`/pm:risks`), decisions (`/pm:records`) and changes (`/pm:capacity-changes`).
- Hold the post-launch review on the agreed date.

## How you can tell it worked

- The "done when" for the first promotion holds with evidence, not intention.
- Support, stakeholders and users were informed before the change reached them.
- The monitor was proven by a controlled failure, or is reported as unproven.
- A named person owns the rollback decision and the first-days review is scheduled.
