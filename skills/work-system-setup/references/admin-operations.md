# Administration operations

Recurring administrator work beyond joiners and permissions: groups, single sign-on setup, app management, performance, integrations, global settings, governance, change management, recovery, incidents and metrics.

Use it when: you administer the work system, plan a global change, or must answer an incident or an audit. Related: `references/user-lifecycle.md`, `references/security-hardening.md`.

## Groups

1. Create groups by team, by role and by project (naming in `references/user-lifecycle.md`).
2. Write each group's purpose and membership rule where the team can read it.
3. Assign default permissions per group, then add people.
4. Verify membership by listing it.
5. Review and clean up quarterly.

## Single sign-on setup

1. Choose the identity provider.
2. Enter the entity id, sign-in address and signing certificate from the provider.
3. Test with an administrator while password sign-in stays on.
4. Test with a normal user.
5. Enable for the organization, then enforce.
6. Turn on automatic provisioning.
7. Verify: sign-in succeeds and the log shows successful sign-in events.
8. Monitor the sign-in log.

## Application management

1. Evaluate the need and the vendor's security evidence (assessment, test reports, certifications).
2. Try it in a sandbox.
3. Purchase or start a trial through the subscription page.
4. Install, configure, train users.
5. Verify it appears in the installed list and passes a health check.
6. Monitor use; review yearly for continued need.

## Performance

| Area | Actions |
|---|---|
| Tracker | Archive old projects; rebuild the index when search is off; remove unused workflows and schemes; watch queues and threads |
| Documentation | Archive inactive spaces; remove orphaned pages; watch index and cache |
| Cadence | Daily health check; weekly performance report; monthly capacity planning; quarterly optimization review |

## Integrations

| Common | Purpose |
|---|---|
| Chat | Notifications for the tracker and documentation |
| Code host | Link commits and branches to items |
| Meetings | Links from items and pages |
| Customer systems | Via a connector, only when in scope |

Steps: list the scopes needed; authenticate (tokens go to a secret manager, not text); map fields and data flow; test with sample data; document a runbook; train users; verify delivery with a test event; monitor health.

## Global settings

| Area | Settings |
|---|---|
| Tracker | Org-wide item types and type sets; workflow templates and schemes; shared fields and contexts; notification rules and email text |
| Documentation | Org-wide templates; theme and branding; which components are enabled |
| Security | Password policy, session length, token controls, data region, audit log |

Audit log: enable comprehensive logging, export through the platform's interface, retain according to policy (compliance regimes often require up to seven years).

## Governance

- Access: quarterly review of everyone; remove inactive accounts; limit organization administrators to two or three; audit their actions monthly; require multi-factor for all administrators.
- Naming: project keys of three or four capitals; type names in Title Case; shared fields with a prefix; spaces prefixed by team or project; descriptive page titles; labels lowercase with hyphens.

## Change management

| Change | Procedure |
|---|---|
| Major | Announce two weeks ahead; test in a sandbox; write a rollback plan; run off-peak; review after |
| Minor | Announce 48 hours ahead; record in the change log; monitor |

## Recovery

- Daily automated backups; weekly manual check; 30-day retention; copy kept off site.
- Quarterly recovery drill; document the procedure; measure recovery time and data-loss window.

## Incidents

| Level | Meaning | First response |
|---|---|---|
| P1 | System down | 15 minutes |
| P2 | Major function broken | 1 hour |
| P3 | Minor problem | 4 hours |
| P4 | Enhancement | 24 hours |

Steps: acknowledge and log; assess impact and level; tell stakeholders; find the root cause (platform health page and provider status); fix; verify with an affected user and a health check; hold a post-mortem and record lessons (`/pm:risks`).

## Metrics

System health: active users (daily, weekly, monthly), storage use, API limits, integration health, response times. Usage: busiest projects and spaces, content growth, engagement, search patterns. Compliance: review completion, audit findings, failed sign-ins, token use.

## Escalation

| Escalate to the vendor | Involve security | Delegate to |
|---|---|---|
| Outage, org-wide slowness, data loss or corruption, licence questions, complex migrations | Incidents, unusual access, audit preparation, security review of a new integration | Tracker expert for project settings; documentation expert for space settings; sprint facilitator for team workflow; project lead for planning input |

Tell the tracker expert about new shared workflows, fields, permission sets and automation; the documentation expert about new templates and space permission sets; the project lead about usage, capacity, cost and compliance status; the sprint facilitator about team access, board options, rules and integrations.

## How you can tell it worked

- Each global change has an announcement date, a test record and a rollback plan.
- Backups were restored in a drill in the last quarter, with measured recovery time.
- The incident record shows time to first response within the level target.
