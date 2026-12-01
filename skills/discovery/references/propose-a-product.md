# Propose a product (research an idea, then propose what to build)

Purpose: when someone has an idea, or a product in use needs a next step, research what is missing, set the idea against the evidence and propose something the owner can review, interface first. Everything produced is an informed hypothesis, never a finding, until people use and pay.
Use it when: "I have an idea", "is this worth building", "what next". Not for an agreed change, a bug or a small interface tweak: those go straight to a plan or build.

The owner decides (thesis, segment, what is built, when). The agent owns the evidence and the proposal document, and says plainly where evidence and the owner's idea disagree. This is not an interview: questions come last and only those the evidence cannot decide.

## Steps

1. **Read first.** All material the owner shared (notes, research, data, links, screenshots, competitor names), then the product's existing brief, decision log and earlier proposals. Reuse the existing proposal document; do not create a duplicate. If the product implements a published method, write that method's steps (each with a source) before the use cases.
2. **Research what is missing.** Up to five alternatives people actually use, including doing nothing, spreadsheets, agencies and manual workarounds, kept distinct from direct competitors. Compare segments if still open, then value proposition and value curve against alternatives (`/pm:strategy`, `/pm:market-research`). Quotes from public discussion only if the owner wants them: verbatim, checked against the page, with link and read date; exclude posts by a vendor, its staff or paid posts; flag quotes reached through mirrors or archives. Omit market size, share and funding figures without a source. Every source gets an address and a read date.
3. **Mark every claim by kind.**

| Kind | Used as |
|---|---|
| Observed fact or reported behavior | Evidence, with source and date |
| Owner constraint or preference | A decision: recorded, not argued |
| Agent inference | Marked as inference, with the evidence behind it |
| Unsupported assumption | Named and tested before anything rests on it |

   A competitor's marketing proves how it positions itself, not what it delivers. "I want this segment" is a decision; "this segment will pay" is a hypothesis.
4. **Check feasibility before drawing screens.** Verify the API, platform rule, data access or per-user cost that could make it impossible or unprofitable, and say what you checked.
5. **Propose.** One direction when evidence clearly favors it; two or three with trade-offs when the choice is real. Beside each option show a rough builder-hour estimate (labeled as estimate) and what it adds to run (services, stores, jobs, vendors). State audience, value proposition, scope, advantage over alternatives, what version one does and what it leaves out. For a new product optimize time to learn: the fewest jobs that make the value proposition true, polished on the common path, in front of real users as soon as they work. Charge the first real users unless the owner names an exception. Mark each requirement as seen in use, asked for by a named person, or assumed; assumed requirements beyond the core go to a leave-out list with a trigger. Put visible, cheap parts early (landing, displayed pricing, sample data). If an automated agent is part of the direction, describe it as a card: its job, each tool by what it does, what it must never do, what code enforces, and what waits for a person's confirmation; irreversible actions always wait. Name the weakest consequential assumption: the one that changes the recommendation if wrong. Recommend one direction and give the reason.
6. **Build what the owner reviews: one self-contained page**, sections in order: research with claim kinds; alternatives; segment; value proposition and curve; recommendation with an impact-versus-visible-cost grid; jobs map; key screens; open decisions; hypotheses with the weakest assumption and its experiment. Number each job in the user's words with its screen, the question it answers and its primary action; give each key screen realistic sample data labeled as sample. Agree with the owner whether screens are static or clickable; build no separate prototype. Before the owner sees it, have a fresh reviewer read screenshots of the page only (no brief, no code) and say what the page is, what they would decide and what is unclear; fix what they cannot explain.
7. **Ask only what evidence cannot decide.** Questions live in the document under open decisions, each with options, a recommendation, its reason and each option's estimate. Write every answer into the document and the decision log in the same turn.
8. **Write the record.** One durable proposal document, kept in the repository's existing location. After acceptance, update the brief and decision log and link the proposal as evidence. For a complex change, plan next, opening with the assumptions the owner must review.

## Run it again after real use

Rerun with what users did and paid for (analytics, payments, support, interviews). Update the same document: append dated observations under the hypothesis they bear on, set each hypothesis status (supported, weakened, refuted, untested), and replace the recommendation instead of keeping old and new side by side. What people say they did counts; what they say they would do is a hypothesis again.

## How you can tell it worked

- Every claim traces to a source and a kind; the owner saw key screens before any plan.
- Decisions were made on the page or in chat and only judgment questions were asked.
- The first users will test a named hypothesis, and the document says which result changes the plan.
