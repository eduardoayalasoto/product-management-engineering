# Roadmap communication

Purpose: present a roadmap and its changes to executives, engineers and customers in the right format and tone, without false precision.
Use it when: you need to share plans, announce a feature, send a stakeholder update, or turn a change history into a draft of notes. To build the roadmap itself use `references/outcome-roadmap.md`; user-facing release notes for a shipped release live in `/pm:cadence`.

## 1. Pick the format

| Format | Best for | Cost |
|---|---|---|
| Now / next / later | Uncertainty and strategic flexibility; direction without false precision | Cannot answer "which day" |
| Timeline | Fixed-date commitments and launch coordination | Needs active risk and dependency management |
| Theme-based | Outcome-led planning and cross-team alignment; initiatives grouped by problem space or objective | Needs a clear owner per theme |
| Goal-aligned | Showing how work serves objectives | Every item must map to a key result |

**Now / next / later template**

- **Now (this period):** committed work in progress, with owner, success measure, dependencies and known risks.
- **Next (one to two periods):** prioritized bets with a confidence level, discovery still needed before committing, resource assumptions.
- **Later (beyond):** strategic themes and direction, labelled as not a commitment.

**Quarterly table:** period, theme, key initiatives, success measures, risks (one row per period).
**Theme table:** theme, problem statement, initiatives, linked measure, owner (for example activation, retention, expansion).
**Goal-aligned table:** objective, key result, initiative, milestone, team. Any item that maps to no objective or key result is a candidate to remove.

## 2. Tailor to the audience

| Audience | Lead with | Include | Leave out |
|---|---|---|---|
| Board and executives | Outcomes, progress against strategic goals, risk | Trade-offs and the decisions needed from them | Implementation detail |
| Engineering | Scope, sequencing, dependencies | Status, blockers, resourcing consequences | Marketing language |
| Customers | Value and a timing window | What is available now and what is coming | Internal codenames, dates you cannot keep |
| Commercial and support teams | What changes for the people they serve | Talking points, known limits, who to ask | Roadmap items still in discovery |

Use windows (a quarter, "later this year"), not dates, unless a date is committed to a third party; say which items are commitments and which are intentions.

## 3. Stakeholder update (periodic)

```
Subject: Product update, <period>
Progress against the plan:
Movement in the measures that matter:
Risks and blockers (cause first, then effect):
Decisions needed (what, from whom, by when):
Focus for the next period:
```

Keep terms consistent across all documents; never hide a dependency or a risk; every next action has an owner.

## 4. Feature announcement (six parts)

1. The problem people had. 2. What is new. 3. Why it matters. 4. Who benefits most. 5. How to start. 6. How to give feedback.
Write an outcome headline, not a feature name.

## 5. Release notes in two layers

| Layer | Reader | Content |
|---|---|---|
| User-facing | People who use the product | Highlights; new; improved; fixed; known limits. Lead with value, group by job, state behavior changes and migration steps explicitly |
| Internal | Teams that operate it | Scope and range of changes, rollout plan, monitoring checks, rollback criteria, known issues and mitigations |

## 6. Changelog from commit history

Use the commit-subject grouping helper (`scripts/changelog_from_commits.py`, see `references/scripts.md`) to draft the internal layer: it groups by prefix (features, fixes, performance, documentation, refactors and so on) and lists breaking changes first. The draft is raw material; rewrite each line in user language before it goes into user-facing notes, and drop changes with no visible effect.

## 7. Quality check before sending

- The audience is stated and the framing fits it.
- Outcomes and trade-offs are explicit, not only a list of features.
- Terms match earlier communication.
- Risks and dependencies are visible.
- Next actions have owners and dates or windows.
- Nothing in it is a commitment you cannot keep.

## How you can tell it worked

- Each version of the roadmap names its audience and separates commitments from intentions.
- Every update states decisions needed, with owner and date, or says none are needed.
- No item in a customer-facing version is dated more precisely than the commitment behind it.
