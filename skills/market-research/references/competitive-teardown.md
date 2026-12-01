# Competitive teardown: signals, scoring and calibration

Purpose: take a deep, evidence-based look at two to four competitors across twelve dimensions and produce a scored comparison you can defend.
Use it when: before a strategy or roadmap session, when a rival changes price or ships something big, for a quarterly review, before a sales pitch, or when entering a segment. For a lighter landscape use `references/competitor-analysis.md`; for ongoing monitoring `references/competitive-intelligence-watch.md`. Deliverable templates are in `references/teardown-deliverables.md`.

## 1. Workflow

1. **Define competitors:** two to four, confirm which is the primary focus.
2. **Collect signals** from at least three source types per competitor (section 2). Checkpoint before scoring: pricing data, at least twenty reviews and a count of open roles for each.
3. **Score** every dimension for each competitor and for your own product (section 3). Checkpoint: each score has a number and at least one supporting evidence note.
4. **Produce outputs** (`references/teardown-deliverables.md`).
5. **Build the action plan:** quick wins, medium term, strategic.
6. **Package** for the people who decide.

Use only public, lawfully obtained information; do not use deception to extract details from rivals or their staff.

## 2. Signals to capture

| Source | What to record | What it tells you |
|---|---|---|
| Website and pricing | Tiers and price points; features per tier; main call to action and message; customer logos and case studies; integrations; trust marks (certifications, compliance statements) | Positioning, target customer, packaging |
| Reviews and ratings | Praise (strengths to respect); feature requests (gaps to exploit); bug mentions (quality); experience complaints (friction you can beat) | Real satisfaction, with counts |
| Open roles | Engineering volume (scaling or consolidating); named technologies (stack); sales-to-support ratio (product-led or sales-led); data and learning roles (coming capabilities); compliance roles (regulatory expansion) | Direction in the next two quarters |
| Search presence | Top 20 organic queries and their intent (informational, navigational, commercial); backlink strength; publishing cadence and topics; which pages rank | Acquisition strategy |
| Public conversation | Recurring praise, complaints and requests in forums and social channels | Voice of customer (`references/voice-of-customer.md`) |
| Customer intelligence | Win and loss interviews, churn reasons | The decision criteria that really mattered |

Record each signal with date and source type. Count mentions; "38 reviews cite confusing navigation" beats "users find it confusing".

## 3. Scoring rubric: twelve dimensions, 1 to 5

| # | Dimension | 1 (weak) | 3 (average) | 5 (best in class) |
|---|---|---|---|---|
| 1 | Features | Core only, many gaps | Solid coverage | Comprehensive and unique |
| 2 | Pricing | Confusing or overpriced | Market rate, clear | Transparent, flexible, fair |
| 3 | Experience | Confusing, high friction | Functional | Delightful, minimal friction |
| 4 | Performance | Slow, unreliable | Acceptable | Fast, high uptime |
| 5 | Documentation | Sparse, outdated | Decent | Comprehensive, searchable |
| 6 | Support | Email only, slow | Chat and email | Round the clock, quick |
| 7 | Integrations | 0-5 | 6-25 | 26 or more, or a deep ecosystem |
| 8 | Security | No mention | Claims a standard | Audited to recognized standards |
| 9 | Scalability | No larger-customer tier | Mid-market ready | Enterprise grade |
| 10 | Brand | Generic | Decent positioning | Strong, differentiated |
| 11 | Community | None | A forum | Active, vibrant |
| 12 | Innovation | No recent releases | Quarterly | Frequent and meaningful |

Example row: Competitor X, experience, score 2. Evidence: 38 review mentions of confusing navigation; seven steps before first value; no onboarding guide; a payment card required at sign-up. Sum of twelve scores is out of 60.

**Compact alternative** (seven dimensions, 1 to 10, default weights): experience 20%, feature completeness 25%, pricing and value 15%, integrations 10%, support and documentation 10%, performance and reliability 10%, security and compliance 10%. Bands: 9-10 exceptional, 7-8 above average, 5-6 average, 3-4 below, 1-2 poor. Weighted score = sum of score x weight. `scripts/weighted_matrix.py` (see `references/scripts.md`) computes it.

**Adjust weights to the buyer:** large organizations raise security and support and lower price; developer tools raise integrations and features and lower experience weight; small-business products raise price and experience and lower security; regulated sectors raise security sharply.

## 4. Calibration and bias control

1. **Anchor** by scoring your own product first.
2. **Several scorers:** two or three people score independently.
3. **Reconcile** any dimension where scorers differ by more than two points, with evidence on the table.
4. **Evidence for every score;** no feelings.
5. **Avoid halo:** score each dimension on its own, not from overall impression.
6. **Include rival strengths;** resist under-scoring them.
7. **Blind where possible:** judge features without knowing whose they are.
8. **Check against customer voice:** compare internal scores with review sentiment.
9. **Re-calibrate** quarterly as market expectations move.

Colour reading of a result: upper third advantage, middle parity, lower third gap.

## How you can tell it worked

- Each competitor has at least three source types behind the scores, and each score cites evidence.
- At least two people scored independently and differences above two points were reconciled.
- The weights are stated and fit the buyer the product serves.
