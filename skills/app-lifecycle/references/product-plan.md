# The product plan

Purpose: the phases and stages that carry the product from its first screen to release and beyond, each with scope and status. The status lives here and only here.

Use it when you plan the next stage, are asked what is done or what comes next, and at every release.

## Rules

- Phases start from the default stages (`references/stages-brief-to-design.md`, `references/stages-sample-screens-and-setup.md`, `references/stages-slice-and-proof.md`, `references/stage-publish.md`, `references/stage-front-door.md`, `references/stages-go-live-to-next.md`) or from a capability row (`references/capability-proposals.md`). A product's plan may merge, split or reorder the default stages; its plan wins.
- Stage skips and deferrals name the owner's decision and a return trigger. A broad go does not waive an unnamed stage. Example: "Owner deferred browser permission proof until the second role exists; resume before that role ships." A stage left "not started" behind later work with no recorded deferral is a defect.
- Each stage states its own done-when, something a person can check when finished. The default done-whens are a starting point; write the product's own.
- State the phase split, cadence and builder-hour estimate in the plan message. The coordinator chooses boundaries by what agents handle well, what slows them and what improves quality (`/pm:delegation`). Two to four phases usually fit a first version; the suggested grouping is stages 0 to 3, 4 to 7, and 8 to 9, not a mandate. Put phase boundaries at deploying pushes: a phase that spans one gets a review round in its middle. The owner may leave the exact split to the agent.
- Estimate the whole plan and each part in rough builder hours, labelled as estimates. Take each number from a recorded phase of the same shape and name it, or call it an assumption; a build of another shape is no basis. When the log holds this build's earlier estimates beside actual hours, scale a code-read estimate by their ratio and say so. Count measured full gate runs and the review series in phase estimates, including a rerun after fixes; stage estimates count touched tests and coordinator checks. Options put to the owner show rough builder hours and the lasting service, store, job or vendor obligations beside each. State elapsed-time costs separately when they differ. Experience: estimates read from code ran two to three times too high while the log already held the ratio; full gates took far longer than guessed and ran several times per delegated piece.
- Keep stage checks light and complete the phase checks in order: touched tests and coordinator checks per stage, then the full gate, visual checks, docs check and fresh review series before the closing push and preview (`/pm:quality-launch`).
- Keep owner-tried status on each visible phase, separate from technical completion. Awaiting a preview does not hold the next runnable phase. Keep explicit owner-only done-when evidence open with technical readiness recorded separately. Feedback becomes stages of the phase in flight; only exclusive owner decisions wait. The release go message names every visible phase not yet tried.
- Each stage line names its journeys, specs and completion evidence: scope, done-when, status and the brief (active while in flight, archived when done: `references/stage-brief.md`). At stage end mark it done against its done-when or state what keeps it open. List the journeys it changes and their committed end-to-end specs; stages adding none say so. A "click-through pending" that survives for weeks while later stages proceed is the failure this prevents.
- Status lives here. The product section carries at most three lines of it with a link back.
- The narrative of what each release shipped (contents, what its reviews and gates found) moves to the release history at the next release. Rules a release taught go into the agent instructions; the story does not.
- Planned capabilities stay explicitly planned. A row that is proposed or in flight is never written as though it exists.

## Skeleton

```markdown
# Product plan

Phases and stages from first screen to release and beyond, with scope and status. Status lives here; the product section carries at most three lines with a link back; release narratives move to <release history path> at the next release.

## Status
<One short paragraph: current phase and stage, what is in production and what is not, what waits on whom.>
Estimated total: <rough builder hours, labelled estimate>. Parts: <estimates>.
Cadence: <phase split; coordinator stage checks and full phase close>. Contract: <suites; owner-chosen omissions with reason and revisit trigger>. One full gate run: <measured duration>.

## Phases

### Phase 1: <scope>
Estimate: <hours, labelled>. Done when: <clickable, deployable state and phase-check evidence>. Status: <not started | in flight | technically ready, evidence | complete, evidence>. Owner preview: <not tried | tried, date and feedback>.

- <stage>: <scope>. Estimate: <hours>. Journeys and specs: <journeys and committed spec paths, or none changed>. Done when: <what a person can check>. Status: <not started | in flight (what keeps it open) | done (date, evidence) | deferred (owner decision, return trigger)>. Brief: <active or archived path>.

### Phase 2: <scope>
...
```

A filled stage line by kind: the first real slice (sign-in landing on the member home, workspaces, a host's rooms, the public room page, questions and upvotes). Journeys and specs: sign-in and room ownership map to one signed-in spec; anonymous participation to one public spec. Done when: hosts cannot see each other's rooms; anonymous phone users can ask and upvote once; a submitted script tag renders as text; the signed-in suite passes twice consecutively; touched tests pass; the core docs describe the slice. Status: done, with date, test log, diff and docs evidence, and the coordinator's screen look.

## How you can tell it worked

- Every stage line has a done-when, a status with evidence or a named owner deferral, and a brief path.
- A reader finds the current status in one place and the product section only points to it.
- Estimates carry a source (a recorded phase or "assumption") and are labelled as estimates.
