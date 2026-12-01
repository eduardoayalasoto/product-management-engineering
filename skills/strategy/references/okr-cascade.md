# Cascading objectives across levels

Purpose: link company, product and team objectives so each level supports the one above, measure how well they align, and keep the quarterly rhythm.
Use it when: several teams set goals in the same period, a team's goals do not visibly serve the company, or you need to audit a set of goals for gaps and overload. Writing a single set of objectives and scoring them is covered in `/pm:definition`.

## 1. The cascade model

| Level | Role | Owner |
|---|---|---|
| Company | Strategic objectives set by leadership | Executive team |
| Product | How the product organization contributes to the company goals | Head of product |
| Team | Specific initiatives and deliverables | Product managers and technical leads |

Three kinds of alignment:

| Kind | Meaning | Aim |
|---|---|---|
| Vertical | Every objective supports one above it | Nearly all objectives linked to a parent |
| Horizontal | Teams coordinate; no duplicate or conflicting goals | No overlap without an agreed owner |
| Temporal | Quarterly goals build toward the annual goal | A visible progression across quarters |

**Contribution.** Each level owns a share of the level above. Typical starting points: product owns 20-50% (about 30%) of company key results; each team owns 15-35% (about 25%) of product ones. Calibrate to the number of teams, their size and strategic importance. Platform or infrastructure teams often support every objective; specialist teams (data, machine learning) only the relevant ones.

## 2. Writing rules per level

- Three to five objectives per level, three to five key results per objective.
- An objective is **clear** (unambiguous), **compelling** (worth rallying around) and **challenging** (a stretch). Key result form: "[verb] [metric] from [baseline] to [target] by [date]".
- Key result types: metric-based (most), milestone-based (binary deliverables), health-based (keep stable). Prefer metrics; mix leading and lagging.

| Anti-pattern | Problem | Better |
|---|---|---|
| "Increase revenue" | Too vague | "Grow enterprise recurring revenue to a stated number" |
| "Be the best" | Not measurable | "Reach the top satisfaction score in the category" |
| "Fix bugs" | Too tactical | "Improve platform reliability" |
| "Launch feature X" | Output, not outcome | "Improve [metric] through [capability]" |

Metric families to draw key results from: acquisition, activation, retention, revenue, engagement, satisfaction, efficiency.

## 3. Alignment score

| Dimension | Weight | Measures |
|---|---|---|
| Vertical | 40% | Share of objectives with a valid parent |
| Horizontal | 20% | Share of team objectives that do not duplicate another team's |
| Coverage | 20% | Share of company objectives with at least one supporting objective below |
| Balance | 20% | Even distribution of objectives across teams |

| Overall | Reading |
|---|---|
| 90-100 | Excellent, well cascaded |
| 80-89 | Good, minor gaps |
| 70-79 | Adequate, needs attention |
| 60-69 | Poor, significant gaps |
| Below 60 | Misaligned: restructure |

Targets: vertical above 90, horizontal above 75, coverage above 80, balance above 80. Red flags: vertical under 70, horizontal under 50, coverage or balance under 60. The helper `scripts/okr_alignment.py` (`references/scripts.md`) computes these from a JSON cascade and lints counts, owners, baselines, targets and task-like key results.

**Warning signs:** identical objectives in every team (no specialization); a company objective nobody owns; one team carrying everything; objectives that change weekly; key results that are activities.

## 4. Quarterly rhythm

| When | Activity |
|---|---|
| Two weeks before | Leadership drafts company objectives |
| One week before | Product and team drafting |
| Week 0 | Finalize and review alignment |
| Week 2 | First check-in; adjust if needed |
| Week 6 | Mid-quarter review |
| Week 10 | Pre-close reflection |
| Week 12 | Score, record learnings, carry forward or close |

**Check-in format:** confidence (red, yellow, green); progress since last time; blockers; asks; forecast of the end-of-quarter score. Score key results from 0 to 1: 0.0-0.3 red, 0.4-0.6 yellow, 0.7-0.9 green, 1.0 done; consistently scoring 1.0 means targets are too soft.

**Annual link:** state the annual goal and give each quarter a measurable step toward it, so quarters build rather than restart.

## 5. Checklist before finalizing

- 3-5 objectives per level and 3-5 key results each; every key result has baseline and target.
- Parents validated; no conflicting objectives across teams; an owner on every objective.
- Check-in cadence and dates set.
- Company objectives with no team underneath are either assigned or dropped on purpose.

## How you can tell it worked

- Every non-top objective names an existing parent, and every company objective has support below it or a recorded reason.
- No key result is a task, and each has baseline, target and owner.
- The alignment score is recorded with the date, and any score under 60 has a restructure plan.
