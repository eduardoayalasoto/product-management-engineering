# Flow: write-prd (requirements document, then attack it)

Purpose: produce a lean product requirements document from an idea or problem, and optionally red-team its load-bearing assumptions before commitment.
Use it when: scope must be agreed with stakeholders and engineering, or an existing plan needs a hard second look before you commit.

## Part 1: write the PRD

1. **Take the input in any form**: feature name, problem statement, user request, vague idea, or uploaded material (brief, research, thread, email). (`/pm:definition`)
2. **Fill only the gaps that matter.** Extract what the input gives; answer what research can answer instead of asking. If any of three things is missing, ask in one message, three questions at most: the user problem (who, how painful), the target users (segment, current workaround), the success metrics (what moves if it works). Ask about constraints, prior art and scope only if the user wants the detailed version. If the user says "just write it", mark the gaps as assumptions.
3. **Generate the document**, lean by default (one to two pages), detailed on request. Header: title, author, date, status Draft. Eight sections: summary, contacts (if known), background, objective, market segments, value propositions, solution, release. Segments and value propositions are always present; each proposition uses six parts (who, why, what before, how, what after, alternatives). Put what the first version will not do in release, and what is unknown under solution as assumptions and open questions.
4. **Review.** State in one line what you left out on purpose. Offer: the detailed version or an expanded section; tightening scope further; a pre-mortem (`references/workflow-pre-mortem.md`); breaking it into stories (`references/workflow-write-stories.md`); a stakeholder update (`/pm:stakeholders`). Save as Markdown in the location named by the profile and log decisions (`/pm:records`).

Rules: be opinionated about scope (a tight document beats an expansive vague one); if the idea is too big, propose phasing and specify only phase 1; non-goals matter as much as goals; metrics must be specific ("raise NPS from 32 to 45 within 90 days of launch", not "improve NPS"); open questions must be genuinely unresolved; weave research into background with attribution.

## Part 2: red-team the plan

Input: a PRD, roadmap, strategy memo, one-line bet or "the current document". (`/pm:discovery`, adversarial review)

1. Extract every claim and keep only the load-bearing ones (if false, the plan dies).
2. For each, state the strongest version of the claim, then attack that version; no strawmen.
3. Write each failure as "Fails if ___", concrete and falsifiable.
4. Rank by (impact if wrong) x (likelihood of being wrong) x (cheapness to test). Treat the risk as real unless the plan cites evidence against it, but say plainly what is well reasoned and never invent a weakness.

Output: **top kill-assumptions** (three to five): claim, fails if, evidence to get this week, kill criterion, cheapest test; **what is well reasoned**; **what could not be assessed**. Lead with the ranking. If the plan is strong, say so and name the one thing still worth checking. It differs from a pre-mortem: the pre-mortem narrates failure afterwards; the red team attacks live assumptions and hands you the test. Ask the user before adding a second-model pass. Offer to turn the top assumption into an experiment, run a pre-mortem, or rewrite the riskiest section.

## How you can tell it worked

- The document names its three inputs (problem, users, metrics) or marks each missing one as an assumption, and the release section lists exclusions.
- Success metrics carry a baseline, a target and a date.
- A red-team output has at most five assumptions, each with a kill criterion and a test that can run this week.
