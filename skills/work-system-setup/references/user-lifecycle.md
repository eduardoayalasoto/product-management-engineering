# User lifecycle

Full checklists for adding, changing and removing people in the work system: provisioning, role templates, group naming, offboarding by time window, retention and access reviews. Extends `references/access-and-permissions.md`.

Use it when: someone joins, changes role or leaves, or an access review is due.

## Onboarding

### Before creating anything

- [ ] An approved request exists (ticket or people-system event)
- [ ] The person's record is verified
- [ ] Role-based access level chosen from the templates below
- [ ] Products needed identified (tracker, documentation, code host)
- [ ] Projects and spaces needed identified
- [ ] End date set for contractors and guests

### Account

- [ ] Account created automatically from the identity system (preferred) or manually
- [ ] Email domain matches the verified organization domain
- [ ] Single sign-on login verified
- [ ] Multi-factor enrollment confirmed
- [ ] Correct product access assigned

### Groups

- [ ] Organization-wide group
- [ ] Department group
- [ ] Team group
- [ ] Project groups as needed
- [ ] Permissions confirmed by trying a sample action

### Product configuration

- [ ] Tracker: project roles, boards, default dashboard
- [ ] Documentation: spaces and permission level
- [ ] Code host: repository access per team and branch rules

### Welcome

- [ ] Welcome message with access details and key links
- [ ] Onboarding page shared
- [ ] A buddy assigned for questions
- [ ] Optional training scheduled
- [ ] Usage guidelines linked

Notify the team lead; verify the account is active and the person can sign in.

## Role templates

| Role | Tracker | Documentation | Code |
|---|---|---|---|
| Developer | Create, edit, move items | Team space editor, documentation viewer | Write on team repositories |
| Product manager | Project administration (boards, workflow, areas) | Product spaces editor, team spaces viewer | Read, optional |
| Designer | Create, comment, move | Design and product spaces editor | None unless needed |
| Engineering manager | Administer managed projects, view others | Team space admin, all viewer | Admin on team repositories |
| Executive or sponsor | Viewer on strategic projects, dashboards | Viewer on relevant spaces | None |
| Contractor or external | Limited user on specific projects | Viewer on specific spaces | Read on specific repositories; expiry date; restricted network access |

## Group naming

```
org-<organization>      organization-wide
dept-<department>       department
team-<name>             team
project-<name>          project scope
role-<role>             role (role-admin, role-viewer)
```

| Group | Purpose |
|---|---|
| org-all-employees | Everyone employed |
| dept-engineering | Engineers, with the code host |
| dept-product | Product people |
| role-tracker-admins | Tracker administrators |
| role-docs-admins | Documentation administrators |
| role-org-admins | Organization administrators |

Document each group's purpose and membership rule in the documentation space and review groups every quarter.

## Role change

Add the new groups first, check access, then remove the old ones, and record the change. Never stack roles over time.

## Offboarding

| When | Do |
|---|---|
| Day of departure | Deactivate the account (or let the identity system do it); revoke all personal tokens and application authorizations; transfer critical page ownership; reassign open items; remove from all groups; write the removal in the offboarding record |
| Within 24 hours | Verify the person cannot sign in; check shared credentials and service accounts; review recent activity in the audit log; transfer space ownership; update project and area leads; remove from vendor accounts |
| Within 7 days | Confirm no lingering sessions; review integrations they created; check rules they own; update dashboards and filters; get the manager to confirm transfers |

Before deactivating, audit what they own: open items, projects they lead, spaces and pages, saved filters and dashboards. Reassign each before removal.

Retention: keep their content per policy; archive or transfer personal spaces; mark the account deactivated, not deleted, for the audit trail; process a deletion request when law requires.

## Quarterly access review

1. Generate a user and access report.
2. Send it to each manager for their team.
3. Managers confirm or flag each person.
4. The administrator applies approved changes.
5. File the evidence.

Checklist:

- [ ] Active accounts match the current people list
- [ ] No accounts for people who left
- [ ] Group membership matches roles
- [ ] Admin access limited to approved people
- [ ] Contractor and guest accounts have valid end dates
- [ ] Service accounts have a documented owner
- [ ] Accounts with no sign-in for 90 days are flagged
- [ ] Review date, manager sign-off, changes and exceptions with approval recorded; next review scheduled

## Automate where you can

Identity-system provisioning, group sync and deactivation on exit; an onboarding checklist triggered by the people system; groups assigned from department attributes; recurring review items; alerts for accounts without multi-factor after 7 days, admin group changes, a weekly list of new and deactivated accounts, and a monthly stale-account list.

## How you can tell it worked

- A new person passes the onboarding checklist and signs in with the right group on day one.
- A leaver has no access, no owned items and no ownership of pages by the end of the day, and the record shows it.
- The last review has a date, sign-offs and recorded changes.
