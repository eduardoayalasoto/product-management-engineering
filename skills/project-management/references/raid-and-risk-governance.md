# RAID, risk responses, monitoring metrics and risk governance

Purpose: responses chosen by decision rule, risk monitoring metrics, who decides at which exposure, biases that distort risk work, and a maturity path.
Use it when: choosing between avoid, mitigate, transfer and accept with numbers, setting up risk reviews and committees, or raising the maturity of risk practice.

Writing, scoring and the register itself: `/pm:risks`. Numbers and formulas: `references/risk-quantification.md`. Dependencies and assumptions have their own skills (`/pm:dependencies`, `/pm:capacity-changes`).

## RAID in one view

| Letter | Item | Question | Where it lives |
|---|---|---|---|
| R | Risk | Might it happen? | `/pm:risks` register |
| A | Assumption | Are we taking it as true without proof? | `/pm:capacity-changes` |
| I | Issue | Has it happened? | Issue log (`references/monitoring-control-and-closure.md`) |
| D | Dependency | Do we need something from someone else? | `/pm:dependencies` |

A risk that materializes becomes an issue; a failed assumption becomes a risk or an issue; a late dependency is an issue with a date. Review the four together weekly.

## Response by decision rule

1. **Avoid:** for high impact with high probability when avoiding costs less than the expected loss and an alternative exists (proven technology instead of the newest, remove the risky feature, change approach).
2. **Mitigate:** if risk EMV > mitigation cost x 1.5, do it; else if impact exceeds the tolerance threshold, consider partial mitigation; else accept. Judge a mitigation by cost efficiency, feasibility (people and time) and the residual risk.
3. **Transfer:** insurance for predictable losses; fixed-price contracts move cost risk to the supplier; penalty clauses for schedule; revenue sharing for market risk; service agreements or outsourcing for operations. Transfer never removes the accountability for the outcome.

| Risk type | Transfer mechanism | Cost efficiency | Risk you keep |
|---|---|---|---|
| Technical | Fixed-price contract | High | Low |
| Schedule | Penalty clauses | Medium | Medium |
| Market | Revenue sharing | Low | High |
| Operational | Insurance or service agreement | High | Low |

4. **Accept:** low impact and low probability, or mitigation costs more than EMV, or within tolerance. Active acceptance holds a reserve and a response plan; passive acceptance only monitors. A recorded decision names who accepted.

## Monitoring metrics

- Risk velocity = (new risks - resolved risks) / period.
- Risk burn rate = EMV reduction / period.
- Coverage ratio = mitigation budget / total EMV.
- Mitigation success rate = successful mitigations / attempts; average resolution days; cost of risk management = spend / project budget.
- Leading indicators: utilization trend, stakeholder satisfaction, technical debt growth, velocity variance, budget burn against plan. Lagging: actual delays, overruns, defect rates, complaints, turnover.
- Review targets worth holding: every open risk with an active plan (over 90 percent), resolution under 7 days for high and under 30 for medium, mitigation spend under about 20 percent of total EMV.

Dashboards by audience: executive (heat map, top 10 by EMV, appetite versus exposure), program (trend, mitigation status, cross-project correlation), project (the register, actions, score changes, mitigation cost).

## Who decides, by exposure

| EMV level | Authority | Response time | Documentation |
|---|---|---|---|
| Under 50 | Project manager | 24 hours | Register update |
| 50 to 250 | Program manager | 48 hours | Assessment report |
| 250 to 1000 | Business owner | 72 hours | Summary and options |
| Over 1000 | Executive group | 1 week | Full analysis and recommendation |

(Currency in thousands; scale to your organization.) Committees: project risk team weekly; portfolio risk board every two weeks for cross-project risks; executive risk group monthly for strategic risks. Escalation triggers: EMV passes a threshold, probability or impact changes sharply, a mitigation fails, a new category appears. Role assignments: `references/raci-and-contact-matrix.md`.

## Biases that distort risk work

Optimism (underestimating likelihood), anchoring (first number wins), availability (recent events weigh too much), confirmation (looking for support). Counter with independent assessments from several people, a named devil's advocate, history before opinion, and a pre-mortem (`/pm:risks`).

## Emerging categories to scan

Digital: privacy and security, legacy integration, adoption, supplier lock-in. Regulatory: changing rules, cross-border data, sector compliance, audit evidence. Sustainability and governance: environmental, social and ethical expectations, long-run maintainability. For privacy rules see `/pm:legal-privacy`.

## Maturity path

1. Ad hoc: qualitative lists, project level only. 2. Managed: standard process, some numbers, portfolio roll-up. 3. Defined: simulation, risk-adjusted decisions, cross-functional. 4. Quantitative: live monitoring, predictive indicators, automated reporting. 5. Optimizing: continuous improvement, external benchmarks.

Ninety-day start: days 1 to 30 assess maturity, set appetite and tolerance, set governance, train the core team; days 31 to 60 introduce EMV and schedule simulation, dashboard templates, register standards, start history; days 61 to 90 connect to portfolio reviews, set reporting rhythm, run the first portfolio risk review, plan improvements.

## How you can tell it worked

- Each response in the register states its decision rule (EMV against mitigation cost, tolerance, or reserve) and, for acceptance, who accepted.
- The risk review rhythm, committee and thresholds are written down, and the last escalation matched the table of authority.
- The register shows trend metrics (velocity, burn, coverage) and no open critical row lacks an owner or a mitigation.
