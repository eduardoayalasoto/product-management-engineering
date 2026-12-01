# Correctness lenses, with detection tells and probes

Purpose: thirteen overlapping lenses for the correctness dimension of a review, each with how you detect it. A class name alone changes nothing about what a reviewer looks at. They are diagnostic aids, not a classification scheme and not a quota.

Use it when: you review a change or a built artifact where two parts must agree, or a round came back clean and you doubt it. The method and report format are in `references/code-review.md`.

Lenses 1 and 2 are the ones strong reviewers, human and machine, miss most often, and the only two that warrant an explicit forced probe rather than a read-through. Both are failures of looking, not judgment: each participant reads sensibly, and the defect exists only in the relationship between them.

## The lenses

1. **Authority reconciliation.** Follow a proposed value through validation, normalization, negotiation or commit; find downstream state still derived from the proposal when the authority can return something different, and check reconciliation happens before the first consequential use. A requested value is not an applied value. *Probe:* build an execution where the effective answer differs from the request, then ask which stored state, screen, later call and log line still carry the request.
2. **Identity and correlation.** Trace how an operation's result finds its originating entity; establish the key's uniqueness, stability and lifetime under overlapping operations, reordering, removal and reuse. A label, index, position or arrival order is suspicious exactly when one of those can fail. *Probe:* run two operations concurrently and complete them out of order; then remove one mid-flight and reuse its slot.
3. **Freshness and generations.** Mark every value captured before a yield, wait, callback, timer or lock release; decide what can change before it is used, whether the operation still targets the intended entity and version, and what the code does with a stale result (ignore, apply, apply silently).
4. **Lifecycle and derived state.** Compare every construction, replacement, restoration, reset, failure and termination path; look for derived fields or cached decisions re-established on one path and wrongly retained on another. Two paths meant to end equivalently are an agreement like any other.
5. **Atomicity and partial failure.** Split multi-effect operations at each failure and cancellation point; is partial state permitted, recoverable and accurately reported? Look for success reported before the required effects are durable.
6. **Replay and effect cardinality.** Follow retries, duplicate delivery, repeated callbacks and re-entry; compare the delivery guarantee with the required effect count, especially where an effect costs money, sends a message or changes a shared total. Inspect deduplication scope, lifetime and behavior after partial success.
7. **Composition and precedence.** Trace independently produced pieces through merge, reduction, ordering and dispatch; compare the real overwrite and selection rules with the intended authority, including transformations after the merge that quietly reorder or rekey.
8. **Bounds, units and accounting.** Follow counts, lengths, offsets, capacities and totals through every transformation; check empty and boundary cases, overflow, rounding, and whether measurement and consumption use the same unit and representation.
9. **Framing and incremental processing.** Compare logical item boundaries with actual read, write, iterator and callback boundaries; test split items, combined items, partial writes, early termination, buffering, flush and finalization, especially the last item.
10. **Representation and information loss.** Compare what a producer can emit with the distinctions a consumer relies on; trace round-trips for distinctions that disappear. It is the highest-frequency class in every corpus examined, so give it more than one pass. Three sub-shapes carry most of it:
    - *The nullish family.* Pending, absent, empty, zero, false and failed are six different states that collapse into each other easily: a failed read returning an empty result, a never-started resource reported as broken, a guard that excludes one missing marker but not the other, a string "false" landing in a boolean, a sentinel like -1 counted as a value. *Probe:* for each value that can be missing, list which of the six it can be and check the consumer distinguishes the ones that matter.
    - *Projection and field-set drift.* A producer (query, transfer object, serializer, mapper) stops emitting a field and consumers degrade silently. *Probe:* diff the field set a producer selects against every field its consumers read, including nested projections and the fields a renderer touches; also look for a field read under a name the producer never emits.
    - *Unresolved values stored as resolved ones.* A promise, handle or loading state persisted or compared as if settled. *Probe:* find who reads a not-ready value without checking.

    Then the ordinary axes: signed versus unsigned, canonical forms, precision, encoding, equality semantics. **Tell:** a cast, an escape from the type system, a non-null assertion or a suppressed warning at a boundary is where contracts go to die; treat each as a candidate.
11. **Ownership, completion and progress.** Trace who may mutate, release, cancel and complete an operation or resource; inspect exceptional exits and competing terminal paths for premature release, missing completion, deadlock or use after ownership changed hands.
12. **Decisions and dispatch.** Enumerate the meaningful states and inputs for consequential predicates and dispatch tables; look for overlapping conditions, inverted tests, missing cases and what the fallback does, including the default a framework supplies when the code says nothing. **Include reachability:** can any input reach each consequential branch, and does anything start each scheduled or registered thing? A predicate that can never be true, a handler never wired, a writer whose output can never reach storage and a job whose scheduler never starts read as perfectly correct code, and they are common in real systems and almost absent from planted test corpora.
13. **Verification and observability.** Follow what happens when each step fails and what would make the failure visible: checks that cannot fail, oracles measuring something other than what they claim, exceptions swallowed into a success path, gates that skip their subject, effects whose absence nothing would detect. *Probe:* for each guarantee the system claims, name the observation that would break if it stopped holding; if there is none, the guarantee is decorative. Silent failure is systematically absent from planted corpora and heavily present in real fix histories ("and nothing noticed"); do not let a benchmark-shaped checklist talk you out of looking.

## Using them

- They overlap on purpose. One defect can be lens 1 and lens 3 at once; report the root cause once.
- Absence of findings under a lens is a valid result; do not manufacture one to fill a table.
- Finding nothing under lenses 1 and 2 deserves a second look only if you never constructed their probes; a read-through reliably returns nothing there.
- No lens is language- or framework-specific. If one seems inapplicable, say which property of the system makes it so.

## How you can tell it worked

- Lenses 1 and 2 each have a recorded probe with the execution constructed, not just "looked at".
- Each finding names its root-cause lens once and cites the evidence location.
- A "none found" under any lens states what was examined or why the lens does not apply.
