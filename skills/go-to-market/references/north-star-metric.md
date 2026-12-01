# North-star metric

Define one customer-centric north-star metric (NSM) and three to five input metrics that form a metrics constellation. Classify the business game first, then validate against seven criteria.

Use it when: choosing the key metric, setting up a metrics framework, deciding what to measure, or fixing a metric that feels wrong (for example, activity counted as value). For dashboards and metric specs see `/pm:analytics`.

## What it is and is not

- **Is:** a single customer-centric indicator of the value customers get, and a leading indicator of long-term business success. Key results can express the expected change in it.
- **Is not:** several metrics, a revenue or lifetime-value figure (revenue is lagging and not customer-centric), an objectives-and-key-results (OKR) set (that is a goal technique), or a strategy (though choosing it is a strategic choice).

## Step 1: Classify the business game

| Game | Core question | Typical shape of metric |
|---|---|---|
| Attention | How much time do customers spend with the product? | Time or sessions that count as meaningful use |
| Transaction | How many transactions happen between customers and the platform? | Completed transactions of a defined kind |
| Productivity | How efficiently do people finish their work or reach goals? | Tasks or outcomes completed per period |

The game decides which kind of north star makes sense.

## Step 2: Propose two or three candidates and validate

| # | Criterion | Meaning |
|---|---|---|
| 1 | Easy to understand | Everyone in the organization can explain it |
| 2 | Customer-centric | Reflects value delivered, not only revenue or raw activity |
| 3 | Sustainable value | Signals habit and long-term engagement |
| 4 | Vision alignment | Moves with progress toward mission |
| 5 | Quantitative | Numeric, clearly measured |
| 6 | Actionable | Teams can move it through product, marketing and operations |
| 7 | Leading indicator | Predicts future business success and revenue |

Also reject candidates that are vanity metrics or easy to game without delivering value. Recommend the strongest with the reasoning.

## Step 3: Input metrics

Define three to five inputs that most directly drive the north star. Each should be easier to move in the short term, directly contribute to the outcome, show where to focus, be ownable by one team, and together explain north-star movement without overlap.

## Output template

```
## North-star framework: [product]   Game: [attention / transaction / productivity]
Metric: [precise name]   Definition: [numerator, denominator, window]
Why this metric: [value, leading, actionable]   Current: [value or unknown]   Target: [goal]
Validation: criterion | pass? | notes   (seven rows plus not-vanity and not-gameable)
Inputs: metric | drives the north star by | owner | current | target
Constellation: north star -> inputs -> team actions (tree)
Counter-metrics: metric | what it protects against
Rejected choices: why not daily actives, revenue, or similar common picks
```

## Rules

- Measure value delivered, not activity; daily actives counts only if active use equals value.
- Counter-metrics guard against gaming (when a metric becomes a target it stops being a good measure).
- Revisit yearly or when the business model changes materially.
- Next steps: a full dashboard and metric specs (`/pm:analytics`), key results from these metrics (`/pm:strategy`), the queries to compute them.

## How you can tell it worked

- One metric is named with an exact definition and a game classification.
- Each of the seven criteria has a pass or fail with a reason, and three to five inputs have owners.
- At least one counter-metric and one rejected common choice are recorded.
