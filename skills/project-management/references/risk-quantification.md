# Risk quantification: weights, expected value, schedule simulation, correlation, appetite

Purpose: the quantitative methods that go beyond the plain probability times impact score of `/pm:risks`: category weights, expected monetary value, schedule percentiles, correlation, value at risk, real options and risk appetite.
Use it when: a risk needs a money or date figure, a contingency reserve must be sized, or portfolio exposure must be compared with the organization's appetite.

The register in `/pm:risks` stays the working record (P x I, levels 15/8/4). Use this file to add numbers to the rows that matter and to size reserves. A script runs the arithmetic: `references/scripts.md` (`risk_analysis.py`).

## 1. Weighted score by category

Score = probability (1 to 5) x impact (1 to 5) x category weight.

| Category | Weight | Definition |
|---|---|---|
| Technical | 1.2 | Technology, architecture, integration, performance |
| Resource | 1.1 | Availability, skills, retention |
| Schedule | 1.0 | Dependencies, critical path, external factors |
| Business | 1.3 | Market, customer, competition, strategy |
| Financial | 1.4 | Overrun, funding, cost variability, currency |
| Regulatory | 1.5 | Compliance, legal, governance |
| External | 1.0 | Supplier, partner, environment |

Likelihood scale: 1 under 10 percent, 2 11 to 30, 3 31 to 60, 4 61 to 85, 5 over 85. Impact scale: 1 minimal, 2 minor delay or cost, 3 significant on schedule or budget, 4 major disruption, 5 failure or critical compromise.

Weighted-score levels: up to 8 low (accept), 9 to 15 medium (monitor), 16 to 20 high (mitigate), above 20 critical (urgent). Response bands by score: above 18 avoid, 12 to 18 mitigate, 8 to 12 transfer, below 8 accept with a contingency plan. Quick rule from the shape: likely but low impact, mitigate; unlikely but severe, hold a contingency; severe and likely, avoid.

Category sub-scores, when you want more than a guess:
- Technical = (technology maturity x 0.3 + integration complexity x 0.4 + performance variance x 0.3) x 1.2, each factor 1 to 5.
- Resource = (skill availability x 0.4 + team stability x 0.3 + utilization ratio x 0.3) x 1.1.
- Typical effects to calibrate against your history: scalability limit adds 15 to 30 percent schedule; third-party integration failure 20 to 40 percent; key person leaving takes 3 to 6 months to replace plus 2 to 4 weeks of handover; skill gap cuts productivity 15 to 30 percent; over-utilization degrades quality 20 to 40 percent.

## 2. Expected monetary value (EMV)

EMV = sum of probability x cost over the scenarios of a risk. Portfolio EMV = sum over open risks.

Worked example: interface to a third party fails. Minor disruption 60 percent, cost 50; major redesign 30 percent, cost 200; platform change 10 percent, cost 500 (currency units). EMV = 30 + 60 + 50 = 140, so hold a contingency of 140 for this risk.

Use it to decide:
- Mitigate when EMV > mitigation cost x 1.5; consider partial mitigation when impact exceeds the tolerance even if EMV is lower; otherwise accept.
- Cost efficiency of a mitigation = mitigation cost / EMV reduction.
- Risk-adjusted budget = base budget x (1 + risk premium), where premium = portfolio risk score x risk tolerance factor.

## 3. Schedule risk: three-point and simulation

Expected = (O + 4M + P) / 6; deviation = (P - O) / 6. Simulate the task chain thousands of times with durations drawn between O and P around M, and read P50, P80, P95. Buffer = P80 - P50 (for example, 6 and 7.5 months give 1.5 months, 25 percent). Commit at P80. Details: `references/schedule-and-critical-path.md`.

## 4. Portfolio correlation

Risks that move together add up faster than independent ones. With individual EMVs r_i and correlation c_ij between -1 and +1:

Portfolio exposure = square root of ( sum r_i squared + 2 x sum of c_ij x r_i x r_j ).

Positive correlation: one event hits several projects (a shared supplier, a funding cut). Negative: mutually exclusive or compensating. Zero: independent. Look for concentration: the same cause across many projects deserves one shared mitigation.

## 5. Value at risk and real options

- Value at risk: the loss not exceeded over a period at a stated confidence (for example, a monthly figure at 95 percent). Methods: from history, from a normal assumption, or by simulation.
- Real options, to value flexibility: expand (scale what works), abandon (stop early), delay (wait for better conditions), switch (change approach). Option value is adapted from option pricing: value = S x N(d1) - K x exp(-r x T) x N(d2), where S is the current project value, K the investment needed, r the risk-free rate, T the time to the decision point. Use it only to argue for staged funding, not as a precise number.

## 6. Risk appetite and tolerance

| Appetite | Target score | Suits | Contingency reserve | Confidence needed for big decisions |
|---|---|---|---|---|
| Conservative | 0 to 8 | Core operations, compliance, customer-facing | 20 to 30 percent of budget | 90 percent and above |
| Moderate | 8 to 15 | Process or technology upgrades, expansion | 15 to 20 percent | 70 to 80 percent |
| Aggressive | 15 and above | Innovation, new markets | 10 to 15 percent | 60 to 70 percent |

Tolerance by potential loss (scale to your currency and size): level 1 under 100 k, project team decides; level 2 100 k to 500 k, business unit approves; level 3 500 k to 2 M, executive group; level 4 above 2 M, top governing body. Schedule tolerance: under 5 percent monitor, 5 to 15 percent active mitigation, over 15 percent escalate and re-plan.

Risk-adjusted value = standard NPV x (1 - risk score x penalty rate), penalty per score point: conservative 0.8 percent, moderate 0.5, aggressive 0.2.

## How you can tell it worked

- Each quantified risk shows its scenarios, probabilities and EMV, and the reserve in the budget equals the sum you chose to hold.
- The committed date comes from a P80 figure and states the buffer, and the largest-variance tasks have a named mitigation.
- Portfolio exposure is compared with the stated appetite, and correlated risks share one mitigation owner.
