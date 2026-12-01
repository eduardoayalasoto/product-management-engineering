# Assumptions: identify and prioritize

Purpose: surface the beliefs an idea depends on, then decide which to test first. Good teams expect at least three quarters of their ideas not to perform as hoped, so the work is finding which quarter matters.
Use it when: stress-testing an idea, preparing an assumption register, or choosing what to test before building.

## 1. Identify (devil's advocate)

Think from three seats about why the idea might fail: product (viability, market fit, strategy), design (usability, adoption barriers), engineering (feasibility, performance, integration). Be thorough and constructive; the aim is to strengthen the idea.

| Risk area | Question | Applies to |
|---|---|---|
| Value | Will it create value? Does it solve a real problem? Will they keep using it? | all products |
| Usability | Will people work it out? Is onboarding fast enough? Does it add cognitive load? | all |
| Viability | Can we sell, monetize, finance, support, scale and keep it compliant? Is it worth the cost? Can marketing, sales, finance and legal support it? | all |
| Feasibility | Can we build it with current technology? Is the integration possible? Is it efficient and scalable? | all |
| Ethics | Should we do it at all? Does it put customers at risk? | new products (add for existing when relevant) |
| Go-to-market | Do we have channels? Will customers try it? Is the message right for the channel, and is the timing and launch approach right? | new products |
| Strategy and objectives | Are these the best problems to solve? Can others copy the strategy? Have political, economic, legal, technological and environmental factors been considered? | new products |
| Team | Right people, right tools, will the team stay long enough? | new products |

Existing products use the first four; new products use all eight. For each assumption record: what could go wrong, confidence (high, medium, low) and a suggested test.

## 2. Prioritize (impact x risk)

Score each assumption on two axes:

- **Impact:** the value gained by validating it and the number of customers affected (in ICE terms: opportunity score x customers).
- **Risk:** (1 - confidence) x effort to test or to build.

| Quadrant | Decision |
|---|---|
| Low impact, low risk | Defer; test after the higher-priority ones |
| High impact, low risk | Proceed to build; little to learn |
| Low impact, high risk | Reject the idea; not worth the investment |
| High impact, high risk | The leap of faith: design an experiment now |

Group assumptions that one experiment can test together. For each assumption that needs testing, design an experiment that maximizes learning for minimum effort, measures behavior and has a metric and a threshold (see `references/ideas-and-experiments.md`). Present as a prioritized table or matrix: `# | assumption | category | impact | risk | decision | experiment`.

## 3. Keep a register

Log every assumption in the project's assumption register (`/pm:capacity-changes`) with category, owner, evidence, test and date. Critical ones that fail become risks (`/pm:risks`).

## How you can tell it worked

- Each idea has assumptions in every applicable risk area, not only value.
- The leap-of-faith assumptions are named and each has an experiment with a threshold.
- Low-impact, high-risk items were dropped explicitly rather than left in the list.
