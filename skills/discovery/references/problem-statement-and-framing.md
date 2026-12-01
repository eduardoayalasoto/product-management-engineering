# Problem statement, problem framing and hypothesis format

Purpose: state the problem before the solution, reframe it from several angles, and turn the chosen direction into a testable hypothesis.
Use it when: a request arrives as a solution, a team disagrees on what the problem is, or you need a short written problem and hypothesis before discovery work starts.

## 1. Problem statement

A problem statement says who has the problem, what they are trying to do, what gets in the way, the evidence, and the cost of leaving it.

| Part | Question | Example shape |
|---|---|---|
| Who | Which segment, defined by job or situation rather than demographics? | "Planners who rebuild the weekly schedule by hand" |
| Goal | What are they trying to achieve? | "Publish a schedule by Friday" |
| Obstacle | What blocks or slows them? | "Inputs arrive in three formats" |
| Evidence | What do we know first-hand? Source and date | "7 of 9 interviews; support tag counts" |
| Impact | What does it cost them or us, in a metric? | "About two hours per week; late schedules in 30% of weeks" |
| Not the problem | What is out of scope? | "Forecast accuracy" |

Template sentence: "<Who> need(s) a way to <goal>, but <obstacle>, which results in <impact>." Tests: it names no solution, it can be shown wrong, and someone outside the team understands it.

## 2. Problem framing (reframe before committing)

Run these moves and write the new statements next to the original:

1. **Five whys.** Ask why up to five times until you reach a cause the team can act on.
2. **Zoom out.** What larger goal does the user pursue? A different path to it may exist.
3. **Zoom in.** Which one step of the journey causes most of the pain?
4. **Flip it.** State the opposite goal; what would make the problem worse? This exposes hidden causes.
5. **Different actor.** Who else has this problem, or causes it?
6. **Constraint check.** Is the stated constraint real, or inherited?
7. **How might we.** Convert each framing into "How might we <outcome> for <who>?" and keep two or three.

Choose a framing by evidence (which has the most first-hand support) and impact, and record the others as discarded with the reason (`/pm:records`).

## 3. Lean hypothesis format

Write a hypothesis that an experiment can refute:

> We believe that **<change or solution>** for **<segment>** will achieve **<outcome>**. We will know we are right when we see **<measurable signal>** within **<time window>**.

Add: the riskiest assumption it rests on, the smallest test, the threshold that counts as success and the decision it triggers (continue, change, stop). For new-product demand use the "at least X% of Y will do Z" form from `references/ideas-and-experiments.md`.

## Hand-offs

Evidence for the "Evidence" row comes from `references/interviews.md`. The framed problem becomes the opportunity in `references/opportunity-solution-tree.md`. Large initiatives continue as an epic hypothesis in `/pm:definition`.

## How you can tell it worked

- The statement contains no solution and cites first-hand evidence with a date.
- At least two alternative framings were written and one was discarded with a reason.
- The hypothesis has a metric, a window and a decision attached.
