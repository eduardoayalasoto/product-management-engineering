# Automation rules

How to describe and build rules that act on work items without a person: trigger, conditions, actions. Examples are neutral pseudo-rules; any tracker with rules, or a small script over Markdown files, can implement them.

Use it when: a manual step repeats every sprint, an alert is missing, or existing rules misfire or loop. Ready-made recipes are in `references/automation-recipes.md`.

## Rule structure

```
TRIGGER -> [CONDITION, ...] -> ACTION, ...
```

- Trigger: the event that starts the rule; exactly one.
- Conditions: filters that narrow when it fires; zero or more.
- Actions: what it does; one or more.
- Write a one-line purpose and an owner on every rule.

## Triggers

| Group | Trigger | Fires when | Typical use |
|---|---|---|---|
| Item | Created | A new item exists | Assignment, notification, clock start |
| Item | State changed | The state moves | Workflow side effects, notices |
| Item | Field changed | Any field changes | Sync, cascading updates |
| Item | Commented | A comment is added | Replies, response-time tracking |
| Item | Assigned | The owner changes | Workload notices |
| Item | Linked | A link is added or removed | Dependency tracking |
| Item | Deleted | An item is removed | Cleanup, audit entry |
| Sprint | Sprint started / completed | Sprint opens or closes | Announcements, carry-over |
| Sprint | Item moved between sprints | Scope changes | Scope-change log |
| Time | Schedule | Cron-style | Reminders, escalation, auto-close |
| Time | Stale | No update for N days | Nudges |
| Release | Version created / released | Release events | Release notes |

## Conditions

| Condition | Matches when |
|---|---|
| Field test | A field equals a value, for example priority = high |
| Filter match | The item matches a filter expression (`references/filter-examples.md`) |
| Related items | Linked or child items match a test |
| Actor test | The user who acted is in a group or role |
| Compare | Two values compare, for example estimate > 13 |

Operators: `=`, `!=`, `>`, `<`, `is empty`, `is not empty`, `changed`, `changed to <v>`, `changed from <v>`.

## Actions

| Group | Actions |
|---|---|
| Item | Edit field, change state, assign, comment, create item, create sub-items, clone, delete, link, record effort |
| Notify | Message to a person or group, message to a chat channel, call an external endpoint |
| Lookup and branch | Find items by filter, loop over them, if / else branches |

## Dynamic values

Rules need placeholders that resolve at run time. Whatever the tool calls them, you need these:

| Need | Neutral form |
|---|---|
| Item fields | `{item.id}`, `{item.title}`, `{item.state}`, `{item.priority}`, `{item.owner}`, `{item.type}` |
| Transition | `{from_state}`, `{to_state}` |
| Actor | `{actor.name}`, `{actor.contact}` |
| Dates | `{now}`, `{now + 7d}`, `{item.created + 3 business days}` |
| Conditional text | `if priority = high: "..." else: "..."` |
| Lists | Loop over child items and print id, title, state |
| Ratio | Done children divided by all children, as a percentage |

## Best practices

1. Name rules by what they do ("Assign backend bugs to the area lead"), never "Rule 1".
2. Put conditions before actions so nothing fires by accident.
3. Prefer a filter condition over field tests for precision.
4. Test in a sandbox project with sample items first; automation mistakes are hard to undo.
5. Prevent loops: rule A must not trigger rule B that triggers A; add a guard such as "only if the field changed".
6. Check the execution log weekly.
7. Document why the rule exists, not only what it does.
8. Use branches inside one rule instead of many near-identical rules.
9. Disable for a week before deleting.
10. Export or copy the rule text before major changes; version it.
11. Avoid hourly rules over large sets; a daily run is usually enough.
12. Handle failures of external calls: retry once, then notify the rule owner.

## Plain-file version

A script (or a checklist at the daily) that reads the item files and applies each rule: stale items, items without owner, children all done. Keep the rule list in `tracker/automation.md` with trigger, conditions, actions, owner and purpose per rule.

## How you can tell it worked

- Every rule has a name, purpose and owner, and none contains a loop (checked by reading trigger and action pairs).
- A sample item fires each rule once and only once in the sandbox.
- The execution log was reviewed in the last week and shows no repeated failures.
