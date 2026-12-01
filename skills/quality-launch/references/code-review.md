# Code review

Purpose: review for supported defects with concrete consequences, each checked against its strongest counterargument. Most review output is unranked suspicion; this keeps only findings someone can act on.

Use it when: someone asks to "review this", "find bugs" or "is this fix safe". The same method applies to any built artifact where two parts must agree (a data pipeline, a configuration set, a formula model).

## Core idea

The defects reviewers miss are rarely inside one file. They are disagreements between participants that each look reasonable alone: caller and callee, producer and consumer, writer and later reader, two branches that should end in the same state. Review the agreement, not the file.

## Dimensions

| Dimension | Anchor | Where |
|---|---|---|
| Correctness (default) | Agreements between participants across a boundary | This file |
| Performance | Workload to resource demand to growth or contention to consequence | `references/performance-audit.md` |
| Security | Source to trust boundary to sink, with an attacker controlling the source | `references/security-audit.md` |

State the selected dimensions, the scope (default: working changes, else the whole product) and the comparison baseline before investigating. "Review this" means correctness only. Never silently reinterpret an unknown selection; ask. When reviewing changes, follow dependencies beyond the changed lines and separate defects the change introduced from defects it revealed. Report; fix only when asked. One root cause is reported once, with both impacts when it carries two.

## Engine

Map a flow, identify an obligation, inspect every participant, construct a violating execution, trace the consequence, try to refute, report. Build one minimal map first: inputs, major flows, state owners, external dependencies, observable effects.

For each consequential agreement note: participants; the value or effect exchanged; the authority (who decides the real answer); identity and lifetime or version; the required relationship and evidence for it; relevant orderings; the observable consequence. Establish the obligation without inventing intent, from specifications, contracts, language or protocol semantics, tests that encode expectations, or a necessary producer and consumer relationship. A consumer's implementation alone does not prove the consumer is right.

Force a violating execution where possible: make a requested value differ from the accepted one; keep two operations live and vary completion order; change identity or generation between observation and use; compare transitions that should end equivalently; inject failure between effects; try empty, exact-boundary and adjacent-boundary inputs. Establish each case is reachable.

Two lenses need an explicit probe, not a mention: **authority reconciliation** (a requested value is not an applied value; find downstream state still derived from the request) and **identity and correlation** (how a result finds its originating entity; run two operations concurrently and complete them out of order).

## Lenses

Overlapping diagnostic lenses, not a quota: 1 authority reconciliation; 2 identity and correlation; 3 freshness (values captured before a wait, then used); 4 lifecycle and derived state (paths that should end equivalently); 5 atomicity and partial failure; 6 replay and effect count (retries, duplicate delivery, dedup scope); 7 composition and precedence (merge and overwrite rules); 8 bounds, units and accounting; 9 framing and incremental processing (split items, the last item); 10 representation and information loss (the most frequent class: pending, absent, empty, zero, false and failed collapsing into each other; fields dropped between producer and consumer; unresolved values stored as resolved; casts and suppressed warnings at boundaries); 11 ownership, completion and progress; 12 decisions and dispatch (overlapping conditions, inverted tests, unreachable branches, handlers never wired, jobs never started); 13 verification and observability (checks that cannot fail, swallowed errors, effects whose absence nothing would detect).

## Refutation

A finding needs all five: a supported obligation; a feasible execution the real system permits; a concrete contradiction; an observable consequence; an examined counterargument.

| Outcome | Rule |
|---|---|
| Keep | Evidence establishes the defect and the checked counterargument does not prevent it |
| Drop | Cited evidence defeats the execution, obligation or consequence |
| Unresolved | An essential contract or runtime fact is unknown; list separately |

- A correctness defect can harm only the person who triggered it and still be serious; do not import security's attacker-and-victim test into correctness.
- Absorption is not prevention: a cache that usually holds or a retry that usually succeeds is a coincidence with good odds. Drop only on a named mechanism that makes the execution impossible.
- "It works nearly always" describes a race, not a refutation.
- A rare finding is still a finding; its fix is a choice (narrow an assumption, drop the case, refuse it clearly) unless it crosses a line such as lost data or a leaked secret (`references/independent-review.md`, Triage).
- Deduplicate by violated agreement, never by file. There is no quota; zero supported findings is valid.

## Parallel work

Partition complete flows or connected agreement groups, never files or lens classes. The coordinator builds the map; each worker gets a bounded flow, inspects both sides of its agreements, and returns candidates with evidence, completed refutations and unresolved relationships; the coordinator reconciles relationships crossing assignments, then strong candidates get a separate verification pass. Allow overlapping reads. Use the strongest available reviewer, one model family per run so results stay attributable, and tell workers they are reading, not editing.

## Report

```
Review scope / baseline / dimensions:

[Severity] [Dimension] Concrete consequence
  Expectation: required behavior and its evidence
  Trigger: feasible preconditions and execution
  Defect: the violated relationship
  Evidence: location for EVERY participant
  Impact: observable consequence and scope
  Refutation: strongest counterargument checked, and why it fails
  Remedy: minimal correction to the violated relationship
  Verification: executed versus established from source

Coverage / unexamined areas and essential unknowns:
```

Coverage means work performed: per dimension, examined with findings, examined with none, not applicable, or not examined with reason. Say "no supported findings in the examined scope", never that the work is bug-free. State what is well built and the limits of static review.

## How you can tell it worked

- Every finding names an execution that breaks an agreement, survived refutation, and cites both sides.
- Nothing reported is style or an ungrounded suspicion.
- Coverage states what was and was not examined per dimension.
- Unresolved items are listed apart from findings.
