# Decision rights

Purpose: agree, per kind of product decision, who recommends, who decides, who is consulted and who is informed, so decisions are neither stuck nor remade.
Use it when: ownership of decisions is unclear, a decision keeps returning, a new team or sponsor joins, or before a strategy session.

## Roles
| Letter | Role | Meaning |
|---|---|---|
| **D** | Decides | One person; has the final call; accountable for the outcome |
| **R** | Recommends | Prepares the options and a recommendation; can be several people |
| **C** | Consulted | Gives input before the decision; two-way |
| **I** | Informed | Told after the decision; one-way |
| **V** | Veto (optional) | Can block for a stated reason such as legal, security or safety |

Rule: exactly one D per decision. Two Ds means no D. Keep V rare and named with its reason.

(The RACI variant uses Responsible, Accountable, Consulted, Informed; the D/R/C/I form above is preferred for decisions because it names who actually decides.)

## Product decision matrix (template)

| Decision | Product | Engineering | Design | Data | Business sponsor | Legal or risk | Customers or users |
|---|---|---|---|---|---|---|---|
| Vision and strategy | R | C | C | C | D | C | I |
| Which segment first | R | C | C | C | D | I | C |
| Quarterly objectives | R | C | C | C | D | I | I |
| Roadmap order within objectives | D | C | C | C | C | I | I |
| Scope of a release | D | R | C | I | I | C | I |
| Technical approach | C | D | C | C | I | V | I |
| Design direction | C | C | D | I | I | I | C |
| Pricing and packaging | R | I | I | C | D | C | C |
| Metrics definition and targets | R | C | I | D | C | I | I |
| Launch go or no-go | R | C | C | C | D | V | I |
| Stop or sunset a feature | R | C | C | C | D | C | C |
| Exception to a policy or standard | R | C | I | I | C | D | I |

Adapt the columns to your organization; replace roles with teams. Do not name individuals in the template; map roles to people in a separate roster.

## Procedure
1. **List decisions** that recur or have stalled; use real cases from the last quarter.
2. **Sort by reversibility and impact.** One-way, high-impact decisions get explicit rights; two-way decisions go to the lowest competent level.
3. **Fill the matrix** in a working session; find any row with zero or two Ds and resolve it.
4. **Test with examples**: walk three past decisions through the matrix; check it would have changed or confirmed the outcome.
5. **Agree the rules**: how long consultation lasts (a stated deadline), what happens if a consulted party stays silent (proceed), how disagreement escalates (to the next D above, with both views written).
6. **Publish and record**: store it where the team works; log material decisions with `/pm:records`; review each quarter or on a reorganization.

## Decision record fields
Decision, date, D, recommendation and alternatives considered, who was consulted and their positions, reason, reversibility, review date.

## Escalation
Escalate when D and a V disagree, when the decision exceeds the D's authority (budget, risk), or when two teams claim D. Escalate with a one-page summary: options, recommendation, what is needed and by when. Engage sponsors through `/pm:stakeholders`.

## Pitfalls
- Consensus as default: it hides the D and slows decisions.
- Consulting everyone: C is for people whose input can change the outcome.
- Informing late: I means told promptly, not discovered.
- Matrix written once and never used.

## How you can tell it worked
- Every decision row has exactly one D, and any V has a stated reason.
- Three past decisions replayed through the matrix match what the team now considers the right owner.
- The next contested decision is settled by pointing at the matrix, with a decision record written.
