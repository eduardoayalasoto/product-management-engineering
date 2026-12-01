# Review sub-cases: performance and security anchors

Purpose: the two specializations of the review engine in `references/code-review.md`. The anchor changes; the refutation discipline and report contract do not. One refutation rule is inverted for security, so read that section before running both in one review.

Use it when: you select performance or security as a dimension of a code review, or the product has no web surface (a command-line tool, a library, a daemon) and the data-backed audits do not apply.

## Performance review

**Anchor:** workload, then resource demand, then growth or contention, then a material consequence. The agreement tested is between what the code assumes about its workload and what the workload will be; code written against seed data agrees with a world that will not exist in production.

The universal core, before any technology checklist:

- **Repeated work:** scans, parsing, serialization, allocation, initialization or I/O performed again where a single pass, a hoist or a reuse would do.
- **Growth relationships:** how resource use scales with input size, concurrency and elapsed time. Superlinear growth in any of the three is the finding; the constant factor is not.
- **Retention:** queues, buffers, caches and collections that grow with no bound, eviction policy or backpressure. Unbounded retention is a failure with a delay on it.
- **Copying and conversion** on a hot path, especially at a boundary where both sides could agree on one representation.
- **Serialization and contention:** lock duration and scope, single-threaded chokepoints, head-of-line blocking, work held inside a critical section that did not need to be.
- **Amplification:** retries, polling, fan-out and cache misses multiplying one request into many. Check the multiplier under failure, not success.

Apply technology specializations only where the technology exists (do not report the absence of a database concept in a program with no database). For data-backed applications the checklist is in `references/performance-audit.md`.

**A performance finding needs all three:** a reachable workload established from the code and context, a resource cost or growth relationship, and a material consequence (latency a user feels, a cost paid, a limit hit, a failure). Refute against real bounds, amortization, reuse, call frequency and deliberate trade-offs: a nested loop over a collection capped at four is not a finding; a missing cache in code called once at startup is not a finding. **Label measurement versus static deduction, never invent a timing,** and never report absent caching, a nested loop or a missing index as a finding on its own; without a workload they are observations.

## Security review

**Anchor:** source, then trust boundary, then sink, with an attacker who controls the source. Where correctness asks "can this happen", security asks "can someone make this happen on purpose": an adversary constructs the unlikely execution deliberately.

The full procedure (entry-point mapping, the high-value paths, the keep-or-drop rule, the coverage backstop, the high-miss checklist) is in `references/security-audit.md`; run it rather than restating it. What survives when the product has no web surface:

- **Trust boundaries:** every point where data crosses from a less trusted origin into a more trusted context: arguments, environment, configuration files, standard input, file names, archive members, network responses, plugin surfaces, deserialized state and model output.
- **Sinks:** where a value becomes an instruction: process execution, dynamic evaluation, query construction, path resolution, template rendering, deserialization, outbound requests, permission writes and logging.
- **Injection by representation confusion:** a value interpreted in the sink's syntax rather than as opaque data; encode for the sink, not at the input (the same disagreement as correctness lens 10, with an adversary steering it).
- **Validator and consumer differentials:** the check and the use disagree about what the value means: unanchored patterns, prefix allow-lists, normalization on one side, validation on one representation and execution on another.
- **Fail-open paths:** error, timeout, cancellation, cache-miss and boundary branches defaulting to allow (correctness lens 12 finds them; security decides what they cost).
- **Secrets and sensitive data in transit to the wrong place:** logs, traces, error bodies, temporary files, crash dumps, anything an unprivileged local user can read.
- **Privilege and identity:** which principal an operation runs as, and whether the check and the action name the same object.

### The inverted refutation rule

Under correctness, a defect harming only the person who triggered it is still a defect. Under security it usually is not a finding: if the only victim is the attacker, on their own machine, account, tenant or data, and no shared system or privilege boundary is crossed, drop it. **The refutation is forbidden** for outbound-network sinks, shared billing or quota, data exposure, cross-tenant or cross-principal flows, and server-side execution or rendering.

Keep the tests separate per finding when running both dimensions: a defect dropped as a security finding may still be a correctness finding with a real consequence, and is reported as one.

**A security finding needs five things,** with the trigger read adversarially: a supported obligation (the trust assumption and what establishes it); a feasible execution including who the attacker is and what they control; a concrete contradiction (the boundary that fails to hold); an observable consequence naming the victim, who must not be only the attacker; and an examined counterargument (a real check at the sink, an unreachable path, an upstream validator, a non-dangerous sink). Findings are review results, not confirmed exploits; say so.

## How you can tell it worked

- Every performance finding states its workload, its growth relationship and its consequence, and labels measured versus deduced.
- Every security finding names attacker, source, sink and victim, and a dropped one states which refutation applied.
- When both dimensions ran, a security-dropped item was still considered as a correctness finding.
