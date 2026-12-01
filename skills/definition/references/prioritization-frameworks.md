# Prioritization frameworks

Purpose: choose and apply the right scoring method to rank customer problems, ideas and initiatives, with the independent-voting rule for group scoring.
Use it when: ranking needs, features or initiatives; selecting a framework; or settling a disagreement with numbers.

## Principles

- Never let customers design solutions. Prioritize problems (opportunities), not features.
- When a group scores, collect the votes independently before any discussion, so the most senior opinion does not anchor the rest. Reveal together, then discuss the largest differences.
- Scores are inputs to a conversation; record the decision and reason (`/pm:records`).

## Opportunity score

For each customer need, survey importance and satisfaction and normalize both to 0-1.

| Formula | Meaning |
|---|---|
| Current value = importance x satisfaction | What is delivered today |
| **Opportunity score = importance x (1 - satisfaction)** | Size of the gap; higher is better |
| Customer value created = importance x (S2 - S1) | S1 satisfaction before, S2 after a solution |

Plot importance (vertical) against satisfaction (horizontal); high importance with low satisfaction (upper left) is the sweet spot. It ranks problems, not solutions.

## ICE

For quick ranking of initiatives with little information. Considers value, risk and economics.

- **I**mpact = opportunity score x number of customers affected
- **C**onfidence (1-10): accounts for risk
- **E**ase (1-10): accounts for economics
- Score = I x C x E. Higher first.

## RICE

Splits impact for larger teams that need more granularity.

- **R**each = number of customers affected
- **I**mpact = opportunity score (value per customer)
- **C**onfidence = 0-100%
- **E**ffort = person-months
- Score = (R x I x C) / E

## Nine-framework overview

| Framework | Best for | Key point |
|---|---|---|
| Eisenhower matrix | Personal tasks | Urgent versus important; for an individual's own task management |
| Impact versus effort | Tasks, initiatives | Simple 2x2 for quick triage; not rigorous for strategic choices |
| Risk versus reward | Initiatives | Like impact versus effort but accounts for uncertainty |
| **Opportunity score** | Customer problems | Recommended for problems; importance x (1 - satisfaction) |
| Kano model | Understanding expectations | Must-be, performance, attractive, indifferent, reverse; for understanding, not ranking |
| Weighted decision matrix | Multi-factor decisions | Weight the criteria, score each option; helps stakeholder buy-in |
| **ICE** | Ideas and initiatives | Quick; impact x confidence x ease |
| **RICE** | Ideas at scale | (reach x impact x confidence) / effort |
| MoSCoW | Requirements | Must, should, could, won't now; only to trim a closed scope, and it comes from project management, so use with care |

## Choosing

| Situation | Use |
|---|---|
| You have survey data on needs | Opportunity score |
| Many ideas, little data, fast decision | ICE |
| A team needs to compare initiatives of different reach | RICE |
| Several criteria and stakeholders need consensus | Weighted matrix; agree weights first |
| Scope is fixed and must shrink | MoSCoW |
| Learning what delights or is expected | Kano, then rank with another method |

For assumptions, rank by impact x risk (`/pm:discovery`). Weighted matrix steps: list criteria, assign weights summing to 100%, score each option 1-5 per criterion, multiply and sum, then sanity-check the top result against intuition and investigate any gap.

## How you can tell it worked

- The chosen framework matches the data available and the score formula is written next to the ranking.
- Group scores were collected independently before discussion.
- The decision log records what was ranked, the scores and what was deliberately not done.
