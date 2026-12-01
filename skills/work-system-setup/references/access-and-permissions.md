# Access and permissions

Decide who can see and change what, how people join and leave, and how access is reviewed.
Use it when: a project starts, a contractor joins or leaves, or an access review is due. Product-level access design is in `/pm:access-control`.

## Roles and groups

| Group | Tracker | Documentation | Notes |
|---|---|---|---|
| Admins | Configure, manage users | Manage space | One or two people |
| Project lead | Edit, manage sprints | Edit, approve | |
| Team | Edit own area | Edit | |
| Contractors | Edit assigned items | Edit assigned pages | Time-limited |
| Stakeholders | Read | Read, comment | |

Grant by group, never by person. Each person gets the narrowest group that lets them do their job (least privilege).

## Onboarding

1. The project lead raises a request with role, group, start and end date.
2. The administrator provisions identity and group membership.
3. The person confirms access works; tracker and docs are both checked.
4. Welcome pack: overview page, roles, cadence, templates.

## Contractors and offboarding

- Set an end date at creation; access expires by default.
- On exit: remove from groups the same day, reassign open items, transfer page ownership, revoke shared credentials and rotate any secret they held.
- Confirm removal in writing in the access register.

## Identity and single sign-on checklist

- [ ] Accounts come from the identity system, not local passwords
- [ ] Single sign-on enforced for tracker and docs
- [ ] Multi-factor authentication required
- [ ] Groups synced from the identity system where possible
- [ ] Guest or external accounts flagged and time-limited
- [ ] Administrator actions logged

## Secrets

Request credentials early (the example in `assets/impediment-register.md` shows what late credentials cost), store them in a secret manager, and never write them in tickets or pages.

## Review cadence

Monthly for contractors and administrators; at every milestone for everyone. Record date, reviewer and changes.

## How you can tell it worked

- Every account maps to a group and has an owner and, for contractors, an end date.
- A departing contractor has no access by the end of the day.
- The last access review is dated and its changes are recorded.
