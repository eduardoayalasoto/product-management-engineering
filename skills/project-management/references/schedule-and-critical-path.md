# Work breakdown, schedule, critical path and buffers

Purpose: turn the scope into a work breakdown structure, estimate with ranges, compute the critical path and place buffers so the committed date has a stated confidence.
Use it when: building or re-baselining a schedule, deciding how much buffer to hold, or explaining why a date moved.

## 1. Work breakdown structure

1. Start with the deliverables from the charter, not with activities.
2. Split each until a node can be estimated, owned by one role and accepted on one criterion (a work package). A common size: between a day and about two weeks of effort.
3. Check the 100 percent rule: the children of a node cover the parent fully, without overlap.
4. Number the nodes (1, 1.1, 1.1.1) and keep the numbers stable; they tie the schedule, cost and RACI together.
5. Write the dictionary entry for each work package (see `references/charter-and-scope-baseline.md`).

## 2. Estimate with a range

For each work package give optimistic (O), most likely (M) and pessimistic (P) durations.

- Expected duration = (O + 4M + P) / 6
- Standard deviation = (P - O) / 6
- For a chain of independent tasks add the expected values and add the variances (square of each deviation); the deviation of the chain is the square root of the sum.

Adjust effort by complexity before converting to duration: simple x1.0, moderate x1.2, complex x1.5, very complex x2.0 (`references/capacity-and-resources.md`). Ask for estimates from the people who do the work, and record who estimated.

## 3. Sequence and critical path

1. List dependencies between work packages: finish-to-start (default), start-to-start, finish-to-finish, start-to-finish; add leads and lags only when real.
2. Forward pass: earliest start (ES) and earliest finish (EF = ES + duration). Backward pass from the project end: latest finish (LF) and latest start (LS = LF - duration).
3. Float (slack) = LS - ES. The **critical path** is the chain with zero float; it fixes the minimum project duration. Near-critical chains (float under about 10 percent of duration) need watching too.
4. Mark external dependencies as nodes with an owner and a date (`/pm:dependencies`); a late external input is the commonest critical-path threat.
5. Re-run the path whenever a task finishes late, scope changes or a dependency moves.

Ways to recover time, in order of preference: remove scope (priority tags), start in parallel what has no real dependency (fast-tracking, raises rework risk), add capacity to critical tasks only where work can be split (crashing, raises cost), swap sequence. Never shorten by cutting tests or acceptance.

## 4. Buffers and confidence

Do not hide padding in each task. Hold it in the open at the end of the chain or in front of a critical milestone.

- Simulate the chain (random durations drawn from each O, M, P, run thousands of times). Read P50 (even odds), P80 (commitment) and P95 (tail).
- Buffer = P80 - P50. Example: P50 six months and P80 seven and a half months means 1.5 months (25 percent) of buffer; a wide gap signals high uncertainty, so spend risk effort on the tasks that contribute most variance.
- Commit externally at P80, plan internally at P50, treat P95 as the worst case to plan contingency against.
- A script does the simulation: `references/scripts.md` (`risk_analysis.py` takes `schedule_tasks`).
- Feeder buffers: where a non-critical chain joins the critical path, give it its own buffer so its delay does not hit the end.
- Report buffer use as a burn: share of buffer consumed against share of critical path completed. Consuming buffer faster than progress is amber; buffer gone with work left is red.

## 5. Baseline and tracking

- Freeze the schedule baseline at the planning gate (`references/lifecycle-phases.md`); keep the baseline dates next to the forecast dates, never overwrite them.
- Track: milestone slip in days, percent complete by work package (done or not done, avoid "90 percent"), critical-path float, buffer burn, planned versus actual effort.
- Schedule variance for health scoring: the share by which the forecast duration exceeds the planned duration (`references/health-review.md`).

## 6. Typical failure points

| Symptom | Likely cause | Response |
|---|---|---|
| Every task "on time" and still a late milestone | Float consumed on the critical chain, not measured | Track float and buffer burn, not task dates |
| Estimates always short | Single-point estimates, optimism | Ranges; compare actual to estimate per estimator and correct |
| Surprise at integration | Dependencies listed by activity, not by deliverable | Date every dependency with an owner |
| Date promised before the plan | Commitment made at P50 or at a wish | Re-state at P80 with the assumptions |

## How you can tell it worked

- Every work package has an owner, a range estimate and a dependency list; the WBS passes the 100 percent rule.
- The critical path and its float are written down and re-computed after each late task.
- The committed date states its confidence level (P80 or similar) and the buffer behind it, and buffer burn is reported.
