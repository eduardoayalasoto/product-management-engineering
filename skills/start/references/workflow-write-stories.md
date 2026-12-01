# Flow: write-stories (backlog items, test scenarios, test data)

Purpose: break a feature into independently deliverable backlog items with acceptance criteria, then derive test scenarios and, if needed, synthetic test data.
Use it when: a requirements document or feature is agreed and the team needs sprint-sized items that QA can verify.

## Part 1: backlog items

1. Accept the feature in any form; if a requirements document exists, extract requirements to decompose. (`/pm:definition`)
2. Ask for the format if not given; recommend user stories as the default.

| Format | Shape | Rules |
|---|---|---|
| User story | "As a [user type], I want [capability], so that [benefit]" | Card, conversation, confirmation (acceptance criteria); check independent, negotiable, valuable, estimable, small, testable; link designs where relevant |
| Job story | "When [situation], I want to [motivation], so I can [outcome]" | Situation and context over role; ground in observed scenarios |
| Why-what-acceptance | Why (strategic context), what (deliverable), acceptance (criteria) | Carries business reasoning; independent, valuable, testable items |

3. Decompose into 5 to 15 stories, each small enough for one sprint and valuable alone; order by dependency and priority; write 3 to 5 acceptance criteria each; flag items needing design input or a technical spike. Error handling and edge cases get their own stories. One story equals one deployable unit of value: if it needs another to be useful, combine them. Above 15, group into epics or phases.
4. Output: format, story count, estimated effort if possible; per story title, the story, criteria as a checklist, priority (P0, P1, P2), effort (S, M, L), dependencies; a story map (must, should, nice to have); technical notes (APIs, data migration, infrastructure); open questions blocking implementation.
5. Offer: scenarios, test data, sprint capacity (`references/workflow-sprint.md`), converting between formats. Oversized items: split by the patterns in `/pm:definition`.

## Part 2: test scenarios

Input: stories, criteria, requirement sections, or a plain description. For each requirement generate happy paths, edge cases (boundaries, unusual input, concurrency), error scenarios, and security (auth, permissions, data access) and performance (load, timeout, large data) where applicable. For interfaces add rate limiting, timeouts, malformed requests and authentication failures. (`/pm:quality-launch`)

Per scenario: title, what it tests, preconditions, user role, a table of steps (action, expected result), postconditions, priority (Critical, High, Medium, Low). Then a coverage matrix (requirement versus happy path, edge cases, error handling, notes) and the test data required. Happy paths first, then layers. Every acceptance criterion maps to at least one scenario; include negative tests; flag scenarios that need special environments or mocked third parties.

## Part 3: synthetic test data

Define entities, columns with types and constraints, row count, relationships, distributions ("80% on the free plan") and realism rules (unique emails, chronological dates). Produce a generator script and the data in the format requested (CSV, JSON, SQL inserts or script) via `/pm:analytics`. Use realistic values, respect cardinality, make demo data tell a story where useful, and use only fake personal data, never real. Report: rows, columns, format, schema table (column, type, constraints, distribution), first five rows, files. Always give the script so the user can regenerate.

## How you can tell it worked

- Every story is valuable alone, has 3 to 5 testable criteria, and lists dependencies; oversized or underspecified ones are flagged.
- The coverage matrix leaves no acceptance criterion without a scenario.
- Generated data contains no real personal information and ships with its generator.
