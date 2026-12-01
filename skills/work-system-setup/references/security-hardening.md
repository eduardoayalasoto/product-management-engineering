# Security hardening

A checklist to harden the identity, access, data and application settings of a work system (tracker, documentation space, code host) with a schedule for repeating it.

Use it when: a work system is set up, an audit or client review is coming, or an incident suggests weak settings. Joiners and leavers are in `references/user-lifecycle.md`; the permission model is in `references/permission-schemes.md`.

## Identity and authentication

Single sign-on rollout:

1. Verify your domain and claim all organization accounts.
2. Configure the sign-in protocol with your identity provider.
3. Set an authentication policy that enforces single sign-on for managed accounts.
4. Test with a pilot group before everyone.
5. Disable password sign-in for managed accounts.

Checklist:

- [ ] Domain verified and accounts claimed
- [ ] Attribute mapping: email, display name, groups
- [ ] Single logout configured
- [ ] Policy enforces single sign-on
- [ ] Emergency fallback administrator account, stored securely
- [ ] Automatic user and group sync from the identity provider

Multi-factor:

- [ ] Required for all managed accounts, by policy not by recommendation
- [ ] Hardware keys preferred for administrators; authenticator app minimum for others
- [ ] Text-message codes disabled
- [ ] Recovery codes generated and stored securely

Sessions:

- [ ] Idle timeout at most 8 hours; absolute timeout 24 hours
- [ ] Re-authentication for sensitive operations
- [ ] Concurrent sessions monitored
- [ ] Sessions end on password change

## Access controls

Network allow-list:

- [ ] Enabled, with office ranges, VPN exits and automation server addresses
- [ ] Each range documented with its reason; reviewed quarterly
- [ ] Mobile and remote users covered by VPN or conditional access

API tokens:

- [ ] Inventory of all tokens, with purpose and owner
- [ ] Maximum lifetime 90 days with scheduled rotation
- [ ] Service accounts for integrations, not personal tokens
- [ ] Usage monitored; tokens revoked on departure
- [ ] Delegated sign-in for user-context integrations; tokens only for service-to-service
- [ ] Tokens kept in a secret manager, never in code or pages; narrowest scopes

Permission model:

- [ ] Global permissions reviewed quarterly
- [ ] Groups, not individuals
- [ ] Role-based access in the tracker
- [ ] Documentation space admin only for named owners
- [ ] System administrators limited to two or three people
- [ ] Any "anyone" or "all signed-in users" grant audited
- [ ] Direct user grants removed where a group exists

## Audit and monitoring

Monitor: sign-ins and failures; permission changes (project, space, global); account creation, deactivation and group changes; token creation and revocation; app installs and updates; data exports; administrator configuration changes.

Setup: enable the organization audit log; retain at least one year; export to a central log store; alert on suspicious patterns; review monthly; document the response procedure.

| Alert | Level | Examples |
|---|---|---|
| Immediate | Critical | More than 5 failed sign-ins in 10 minutes; admin rights to an unexpected user; token created by a non-service account; bulk export or deletion; new app with broad permissions |
| Same day | Warning | New admin; permission set change; authentication policy change; allow-list change; user deactivation to confirm |

## Data protection

- [ ] Data region chosen and products pinned to it; documented for audits; note that some metadata may be global
- [ ] Encryption at rest and in transit verified; consider customer-held keys where offered
- [ ] Restrictions for sensitive pages and items; classification labels (public, internal, confidential)
- [ ] Attachment types restricted if needed; bulk exports monitored
- [ ] Rules to detect personal data and credentials

## Mobile devices

- [ ] Managed enrollment required; device encryption and screen lock enforced
- [ ] Remote wipe available; rooted or jailbroken devices blocked
- [ ] Copy and paste limited to managed apps; app-level PIN
- [ ] Approved devices and OS versions; automatic updates
- [ ] Offline access limits and cache duration; logs reviewed monthly

## Third-party apps

- [ ] Approved list; installs restricted to administrators
- [ ] Review permissions and vendor certifications before install; read-only versus read-write scope
- [ ] Owner and business reason recorded per app
- [ ] Quarterly audit; remove apps unused for 90 days; alert on new installs and permission changes

## Compliance documentation

Policy for the work system, access control matrix (roles, permissions, reason), incident response plan, data classification, third-party risk notes, yearly security review. Map controls to the frameworks your clients require (for example SOC 2, ISO 27001, GDPR, HIPAA) and keep evidence.

## Schedule

| Task | Frequency | Owner |
|---|---|---|
| Permission audit | Quarterly | Administrator |
| Token rotation | Every 90 days | Integration owners |
| App review | Quarterly | Administrator |
| Audit log review | Monthly | Security |
| Allow-list review | Quarterly | Administrator |
| Authentication policy review | Half-yearly | Security |
| Full assessment | Yearly | Security |
| User access review | Quarterly | Managers and administrator |
| Data region check | Yearly | Compliance |
| Mobile audit | Quarterly | Administrator |

## How you can tell it worked

- Every checklist line is ticked, waived with a written reason, or has an owner and a date.
- A test account without multi-factor cannot sign in, and no token is older than 90 days.
- The audit log has a dated monthly review and the schedule shows next due dates.
