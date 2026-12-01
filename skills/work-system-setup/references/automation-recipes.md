# Automation recipes

Neutral, ready-to-adapt rule recipes grouped by purpose. Each is trigger, conditions, actions, with the filter expressions explained in `references/filter-examples.md`.

Use it when: you know what you want automated and want a proven starting rule. Structure and cautions are in `references/automation-rules.md`.

## Assignment

| Recipe | Trigger | Conditions | Actions |
|---|---|---|---|
| Assign by area | Item created | Area is set | Assign to that area's lead (backend to backend lead, and so on) |
| Hand back for feedback | State changed to "Waiting for feedback" | none | Assign to reporter; comment asking for the missing information |
| Round robin | Item created | Type = story, owner empty | Find open sprint items per candidate; assign to the person with the fewest |
| Clear owner in backlog | State changed to Backlog | Owner not empty | Unassign; comment "returned to backlog" |
| Priority-based owner | Item created, type = bug | Branch by priority | highest: on-call; high: team lead; else: next available |

## State sync

| Recipe | Trigger | Conditions | Actions |
|---|---|---|---|
| Children done, parent moves | State changed to done | Item is a child; all siblings done | On the parent: move to review; comment "all children done" |
| Parent cancelled, children follow | State changed to cancelled | Item has children | For each child: move to cancelled |
| Group progress | State changed to done | Item belongs to a group | Comment on the group; update its progress field |
| Auto-close resolved | Daily | state = resolved and not updated for 7 days | Move to closed; comment "closed after 7 days in resolved" |
| Close inactive | Daily | state = waiting on customer and not updated for 30 days | Move to closed; comment; notify reporter |

## Notification and escalation

| Recipe | Trigger | Conditions | Actions |
|---|---|---|---|
| High-priority bug alert | Item created | type = bug, priority in (highest, high) | Message the engineering channel with id, title, reporter, priority |
| Stale high priority | Daily | state not done, not updated 5+ days, priority high | Comment; message the channel with id and owner |
| Escalate priority | Every 4 hours | type = bug, priority = high, state = open, created 24+ hours ago | Raise to highest; comment; email the lead |
| Overdue critical | Hourly | priority high, due date passed, state not done | Move to "escalated"; assign to the manager; notify |
| Needs attention | Daily | state = waiting for response, not updated 7 days | Comment to reporter; email the lead; add label |
| Blocker chain | Field changed | priority changed to blocker | Email lead and facilitator; post to the blockers channel; comment; add label |
| Mention notice | Commented | Comment mentions the owner | Email the owner with author and text |
| Deadline warning | Hourly | Response clock under 2 hours left, not done | Notify owner; comment; raise priority |

## Sprint

| Recipe | Trigger | Conditions | Actions |
|---|---|---|---|
| Carry-over note | Sprint completed | state not done | Comment "spilled over from {sprint}"; add label; email owner |
| Move to next sprint | Sprint completed | state not done | Add to the next sprint; comment "moved from {sprint}" |
| Sprint start notice | Sprint started | none | Post goal and committed item count to the team channel |
| Pull into sprint on start | State changed to in progress | Sprint empty | Add to the current sprint |

## Approval and quality gates

| Recipe | Trigger | Conditions | Actions |
|---|---|---|---|
| Large story needs approval | Item created | type = story, estimate >= 13 | Move to "pending approval"; assign to the product owner; notify |
| Auto-approve small bug | Item created | type = bug, priority low | Move to approved; comment |
| Security review | State changed to "ready for release" | label contains security | Move to "security review"; assign to the security group; notify |
| Test cases required | State changed to "ready for QA" | type = story, test cases empty | Move back to in progress; comment "test cases required" |
| Create test item | State changed to "ready for QA" | type = story | Create a linked test item "Test: {title}" for the QA group |
| Flag regression | Item created | type = bug, affected version already released | Add label regression; priority high; comment |
| Documentation required | State changed to done | label customer-facing, documentation link empty | Reopen; comment "documentation required" |
| Documentation task | State changed to in progress | type = epic | Create child task "Documentation for {title}" |

## Duplicates and hygiene

| Recipe | Trigger | Conditions | Actions |
|---|---|---|---|
| Possible duplicate | Item created | A lookup finds a similar title | Comment with the candidate id and title; add label possible-duplicate |
| Due date by severity | Item created | type = bug, priority = highest | Set due date now + 1 day |
| Fix version by area | Item created | Area = mobile | Set target release to the current mobile release |

## Effort and time

| Recipe | Trigger | Conditions | Actions |
|---|---|---|---|
| Log reminder | State changed to done | effort recorded is empty | Comment reminding to record effort |
| Overrun warning | Effort recorded | Spent > 1.5 x estimate | Comment; notify owner and lead |

## Release and reporting

| Recipe | Trigger | Conditions | Actions |
|---|---|---|---|
| Release notes draft | Release published | none | Find items with this release and state done; create a page "Release notes {version}" listing id, type, title |
| Multi-step approval | State changed to "request approval" | Budget above threshold | Branch: above the high threshold go to the executive; above the lower go to the director; add label pending-approval |

## Integration

| Recipe | Trigger | Conditions | Actions |
|---|---|---|---|
| Mirror to a code host | State changed to in progress | label needs-tracking | Call the host's endpoint with title, description, owner |
| Update an epic status page | State changed to done | type = epic | Call the documentation endpoint to update status and completion date |

## Plain-file note

Most recipes become a daily checklist or a short script over `tracker/*.md`: filter by front matter, then edit a field, append a comment line, or print a message. Start with the stale, unowned and carry-over recipes.

## How you can tell it worked

- Each adopted recipe is recorded with owner, purpose and the sandbox test that proved it.
- The number of recipes in use is small (under ten to start) and none depends on another to fire.
- After one sprint, the manual step each recipe replaces is no longer done by hand.
