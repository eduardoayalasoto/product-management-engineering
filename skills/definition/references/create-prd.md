# Create a product requirements document (PRD)

Purpose: write the shortest document that lets a team decide and start: what to build first, for whom, why, and how success is measured.
Use it when: a feature or product needs a written agreement on problem, segments, value and first version, or an existing requirements document needs review. Skip it when the profile defines the product through other artifacts; scope, success and use cases must still live somewhere.

## Lean by default

About one to two pages (roughly 600 to 1,000 words); two or three segments may run longer, yet every section stays as short as it can be. Longer only on request.

- Complete means no gap that blocks a decision about the first version, not every question answered. The prompts below are a checklist to choose from.
- A section with little to say gets a line or two. Leave out Contacts entirely if unknown. Never pad or write "TBD".
- Market segments and value propositions are always included: they are the spine.
- Do not invent. What you do not know goes to the assumptions and open questions, marked as such.

## Procedure

1. **Start from what was given.** Read supplied files. If the problem, the target users or the success measure is missing, stop and ask: at most three short questions in one message, no PRD in that reply. Ask only what only the user knows (evidence of the problem, the users, the success metric); research what public sources can answer. If the user says to proceed, mark the gaps as assumptions. Constraints, prior art and scope preference are asked only for the detailed version.
2. **Research when it sharpens a decision** (market, alternatives, regulation, recent change) and cite the source beside the claim. A finding enters the document only if it changes a decision; the rest goes in your reply.
3. **Think first, outside the document:** what problem, for whom, how will we know, what is the smallest first version that tests it?
4. **Write the eight sections.**

| # | Section | Content |
|---|---|---|
| 1 | Summary | 2-3 sentences: what, for whom, why now |
| 2 | Contacts (optional) | Roles and comment for key stakeholders |
| 3 | Background | Context; why now; what changed or became possible |
| 4 | Objective | What and why it matters to customers and the company; one line on alignment with vision and strategy; 1-3 measurable key results |
| 5 | Market segment(s) | Segments defined by problems or jobs, not demographics; two or three at most for version one; constraints |
| 6 | Value proposition(s) | One per segment, in six parts (below) plus a one or two sentence statement |
| 7 | Solution | 7.1 UX or prototypes (key flow or link); 7.2 key features (must-haves for version one, a line or two each); 7.3 technology (only if relevant); 7.4 assumptions and open questions |
| 8 | Release | What is in version one, what comes later, what is explicitly not done; relative timeframes, not exact dates |

**Six-part value proposition:** Who (the segment); Why (the job and the problem in the way); What before (how they do it today and what hurts); How (how the solution gets the job done: the key capability); What after (improved outcome, what becomes possible); Alternatives (what they would use without us and why they would choose us). The detailed version can add a value curve against alternatives (`/pm:strategy`).

Alignment check: the Solution delivers the "How"; the key results measure the "What after". If they do not line up, fix that before anything else.

5. **Language:** accessible, short sentences, no jargon, written for a reader outside the team.
6. **Header:** feature name, author, date, status (draft). **Save** as a document named after the product.
7. **Say what you left out** in the reply, in one line (for example competitive analysis, detailed flows, rollout plan), and offer: detailed version, tighter scope, a red-team pass (`/pm:discovery`), stories for engineering (`references/user-stories.md`).

## Reviewing an existing PRD

Return gaps first, then cuts. Check: anything missing that blocks a version-one decision? Segments present? A six-part value proposition per segment? Does the solution deliver the How and do key results measure the What after? Are assumptions marked? What can be cut without losing anything the team needs?

## Rules of thumb

- Be opinionated about scope; if the idea is large, phase it and specify phase one only.
- A number or a named user group beats an adjective. "Improve NPS" is weak; "raise NPS from 32 to 45 within 90 days of launch" is checkable.
- Non-goals matter as much as goals. Open questions must be genuinely unresolved.
- Weave research into Background with attribution.

## How you can tell it worked

- A new reader can state the problem, the segment and the first version's scope after one reading.
- Each key result measures a named "What after", and every assumption is marked as one.
- The release section lists what version one will not do.
