# Diagnostic mode

This is what `/pm:start` runs with no argument. It answers: where are we, what is next, and what is approaching. It only reads; it proposes and waits for approval before writing.

## Steps

### 1. Load context

1. Profile (`.pm/profile.json`, `.pm/profile.md`). Its `current_stage`, `milestones` and `calendar` are the starting point, not truth; they are verified in step 3.
2. Run `pm_diagnose` (or, without the MCP server, read the risk and dependency registers yourself). It returns: overdue or due-soon risks and dependencies, incomplete rows, missing ceremonies and outdated indexes.
3. Read, in this order and only what is current:
   - the plan (`paths.plan`) and its milestones and critical path section;
   - the latest planning and the latest review (`ceremonies.planning_dir`, `ceremonies.review_dir`);
   - the latest report sent (weekly or equivalent);
   - the work log and the decision register (end of the file);
   - meeting notes from the last few days (`paths.meetings_dir`, via `meetings_scan` / `meetings_read`);
   - open tasks from your task manager, if the profile names one.
4. If the product has a folder `INDEX.md`, run `folder_standard.py audit` (`/pm:folders`) and carry its errors and archive candidates into the diagnosis as housekeeping actions.
5. If a source cannot be read (permissions, tool down), say so in the diagnosis and continue. Do not complete from memory.

### 2. Extract what is new

From meeting notes and messages, pull out with a citation:

- **Decisions** (what, who decided, date) → candidates for the decision register.
- **Actions** with owner and date. Anything without an owner or date goes in as an open question; it is not completed.
- **New risks** and **new dependencies** (something another team must deliver).
- **Assumptions** someone took as true without evidence.
- **Scope changes** (`/pm:capacity-changes`).

### 3. Reconcile

Compare every claim in the plan against the latest evidence (levels in `/pm:records`):

- Milestone marked done without evidence → ask for it.
- Something confirmed in a meeting but not marked → "done in reality but not marked".
- Two documents that disagree → **contradiction**: list both with source and date; do not pick one unless the user decides.

### 4. Determine stage and gate

With `product-lifecycle.md`: main stage, parallel stages, exit criteria of the next gate that are met and unmet, and the critical path to it.

### 5. Anticipate

With `/pm:risks` and `/pm:dependencies`: what triggers inside the profile horizon (`anticipation_horizon_days`, default 14), what has had no movement for longer than normal, and which milestone depends on something unconfirmed. Also check `calendar.holidays` and `calendar.breaks` that fall inside the horizon.

## Output (fixed format)

```
# Diagnosis · <product> · <date>

## 1. Stage and gate
Main stage · parallel stages · next gate · what is missing to cross it (with source)

## 2. What is next (max 5, in order)
| # | Action | Owner (role) | Date | Why now |

## 3. To raise and register
Decisions, risks, dependencies, assumptions and changes detected that are not yet in their register

## 4. Reports due
| Report | For whom | Date | Status (not started / draft / ready) | What feeds it |

## 5. Approaching
Risks and dependencies inside the horizon, with the triggering signal and the mitigation or plan B

## 6. Contradictions and unverified items
Each with both sources; what could not be read

## 7. Open questions (max 4)

## 8. Proposed file changes
List of file → what would change. Nothing is applied until approval.
```

Output rules: every row cites its source; no personal names (use roles); spell out acronyms the first time; cause before impact; if there are more than five actions, show the five that unblock the most and say how many remain.

## After approval

Apply only what was approved, in this order: registers (risks, dependencies, decisions) → plan and derived pieces → indexes and work log → report drafts. Finish with a summary of what changed and what remains as a draft to send.

## How you can tell it worked

- The user can decide what to do today without opening another file.
- Every line of the diagnosis traces to a named source.
- Unreadable sources and contradictions are listed, not hidden.
