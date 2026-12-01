# Permission schemes

How to define project and space permissions as a reusable scheme: roles, a permission catalog, archetypes, a project mapping and an audit with severities.

Use it when: you create a project or space, copy a scheme to another project, or audit what groups can do. Group lifecycle is in `references/user-lifecycle.md`.

## Principles

- Grant to groups, never to individuals.
- Least privilege: the narrowest role that lets the person work.
- Write why each grant exists.
- Audit regularly and after role changes.
- Version the scheme and keep an owner; changes need approval.

## Roles

| Role | Can | Typical groups |
|---|---|---|
| Project admin | Configure the project, manage roles, delete items | Project leads, engineering managers |
| Developer (member) | Create, edit, move, assign, link, comment, attach, record effort | Engineering, product |
| User | View, comment, create basic items | All employees |
| Viewer | Read items and boards | Stakeholders, contractors |

## Permission catalog

| Area | Permissions |
|---|---|
| Project | Administer project; browse project; view development information; view read-only workflow |
| Items | Create, edit, delete, assign, be assignable, close, resolve, move between states, link, move between projects, schedule, set privacy level |
| Comments | Add; edit all or own; delete all or own |
| Attachments | Create; delete all or own |
| Effort records | Work on items; edit all or own; delete all or own |

Delete, administer and privacy-level permissions are sensitive: grant them narrowly.

## Scheme archetypes

| Archetype | Tracker | Documentation space |
|---|---|---|
| Public | All sign-ins view, members edit | All view, members edit |
| Team | Team full access, stakeholders view | Team access only |
| Project | Stakeholders view, team edits, lead administers | Same split |
| Restricted | Named people only | Named people and groups |
| Admin only | Administrators only | Administrators only |
| Personal | Not applicable | One person only |

## Scheme document

Keep one file per scheme (`assets/samples/permissions.json` shows the shape):

```
scheme: name, description, version, last updated, owner
roles: name -> description, typical groups
permissions: area -> permission -> description, granted to (roles)
project mappings: project -> scheme, role -> groups
notes: usage, review cadence, change rule
```

Copy it per project, replace the group names, and review the assignments every quarter with the access review.

## Audit rules

`scripts/permission_audit.py` reads a file of schemes with grants (permission, group or user) and reports findings (`references/scripts.md`).

| Rule | Severity | Meaning |
|---|---|---|
| System administration granted to a group | Critical | Strictly necessary? Membership small? |
| Delete permission granted to a broad group (everyone, all users) | Critical | Restrict to leads or administrators |
| Sensitive permission to a direct user | High | Move to a group |
| Group holding three or more sensitive permissions | High | Split duties or trim |
| More than five direct user grants in one scheme | High | Migrate to groups |
| Direct user grant of an ordinary permission | Medium | Move to a group |
| Scheme with no administrator permission | Medium | Assign project administration |
| Two schemes differing by more than five permissions | Medium | Intended or drift? |
| One group holds every sensitive permission | Info | Consider separation of duties |

Score: critical 25, high 15, medium 8, low 3, info 1 points of risk each; health is 100 minus risk. Grades: excellent from 85, good from 70, fair from 50, else poor.

## Change control

1. Request with reason and the people affected.
2. Review by the scheme owner.
3. Apply to a test project first.
4. Announce 48 hours ahead for a minor change, two weeks for a major one.
5. Apply, re-run the audit, record in the change log (`/pm:records`).

## How you can tell it worked

- The audit script reports no critical or high finding on the production schemes, or each remaining one has a written exception.
- Each scheme file has an owner, version and review date, and every grant maps to a group.
- A test viewer cannot edit and a test developer cannot delete.
