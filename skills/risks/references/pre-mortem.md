# Pre-mortem

Purpose: imagine the launch has failed and work backward to find the real risks, separate them from overblown worries and unspoken ones, and turn the launch-blocking ones into owned actions while there is still time to act.

Use it when: a plan or specification is about 80 percent done and a launch is coming; early enough to change course, late enough to have substance. The registers it feeds are described in the risks skill.

## Step 1: Gather the plan

Read the specification, launch plan or description: the product, the target users, the key assumptions, the timeline. The more detail, the sharper the result. Research competitors or market conditions only if relevant.

## Step 2: Imagine the failure

Suppose the product launches in 14 days and fails: users do not adopt it, targets are missed, trust takes a hit. Ask:

- What went wrong?
- What did we miss or execute badly?
- What were we overconfident about?

Generate risks across these categories:

| Category | Examples |
|---|---|
| Technical | Performance, scalability, integration failures, data quality |
| User | Adoption barriers, usability, unmet expectations |
| Business | Revenue or cost impact, competitor response, timing |
| Operational | Support load, missing documentation, training needs |
| Dependencies | Other teams, third-party services, regulation, cross-team handoffs |

Include cross-functional views (engineering, design, go-to-market, support). With the team, collect risks anonymously before discussing them so the quiet or junior voices count (`/pm:cadence`, anonymous input and voting): written risks that others can upvote bring the most widely shared worry to the top.

## Step 3: Classify each risk

| Type | Meaning | What to do |
|---|---|---|
| **Tiger** | A real problem you see that could derail the project; based on evidence, experience or clear logic | Act |
| **Paper tiger** | A concern others raise that you do not believe in: unlikely or overblown | Document why, so stakeholders align; do not invest in it |
| **Elephant** | You are unsure it is a problem, but the team is not talking about it enough: an unspoken worry or unvalidated assumption | Investigate before launch |

Default to "tiger" when unsure: it is better to address a risk early. Elephants come out only when people can raise them without attribution, and they are the highest-value output because they surface what the team avoids discussing.

## Step 4: Classify tigers by urgency

| Urgency | Rule | Example |
|---|---|---|
| Launch-blocking | Must be solved before launch | Core feature broken, regulatory blocker, a customer dependency unmet |
| Fast-follow | Must be solved within 30 days after launch | Performance issues, incomplete secondary features |
| Track | Monitor after launch; solve if it becomes an issue | Nice-to-have features, edge cases |

If too many launch-blocking tigers appear, recommend delaying or phasing the launch.

## Step 5: Action plans

For every launch-blocking tiger: describe the risk clearly, name a concrete mitigation (specific and assignable, not "be careful"), the owner (function or role), and a decision or completion date. For fast-follow tigers give the planned response and owner; for track tigers give the trigger condition that would escalate them. For elephants, recommend an investigation approach and a conversation starter that frames it constructively.

## Output

```
## Pre-mortem: [product or launch]

Date: [today]   Status: draft | reviewed

### Summary
Tigers: [n] (launch-blocking [a], fast-follow [b], track [c]); paper tigers: [n]; elephants: [n]

### Launch-blocking tigers
| # | Risk | Likelihood | Impact | Mitigation | Owner | Date |

### Fast-follow tigers
| # | Risk | Likelihood | Impact | Planned response | Owner |

### Track tigers
[Risk and trigger condition]

### Paper tigers
[Concern and why it is manageable; what would make it real]

### Elephants
[Unspoken worry, how to investigate, how to raise it]

### Go or no-go checklist
- [ ] All launch-blocking tigers mitigated
- [ ] Fast-follow plan documented and assigned
- [ ] Monitoring in place for track tigers
- [ ] Rollback plan defined
- [ ] Support briefed
```

Save as Markdown. Register the tigers and elephants in the risk register (`/pm:risks`) and the launch gate in `/pm:quality-launch`.

## Notes

- Be honest and constructive; the goal is launch readiness, not blame.
- Push past the obvious risks: the most dangerous are the ones nobody mentions.
- Revisit the pre-mortem two to three weeks before launch to check mitigations are on track.
- If it reveals many launch-blocking tigers, offer to create test scenarios for the riskiest areas or to update the plan with the mitigations.

## How you can tell it worked

- Every risk is classified as tiger, paper tiger or elephant, and every tiger has an urgency.
- Every launch-blocking tiger has a specific mitigation, an owner and a date.
- At least one round of anonymous input was collected before the discussion.
- The pre-mortem was revisited before launch and its risks appear in the register.
