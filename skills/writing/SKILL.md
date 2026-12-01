---
name: writing
description: "Use when writing or editing work text so it reads like a specific person wrote it for a specific reader: weekly reports, PRDs, update emails, chat messages, release notes, policies. Removes AI-sounding patterns (staged emphasis, inflated claims, filler transitions, chat residue) without changing a single fact, certainty or commitment, and switches to interview mode when the text is missing what only the writer knows. Also runs the voice and tone interview for the internal team, the product and stakeholders, and proofreads a text for grammar, logic and flow with targeted fixes."
---

# Writing

Make the text read like a specific person wrote it for a specific reader. Keep every fact. Invent nothing.

Three observations shape the rules:

1. **Readers notice texture.** Emphasis with no information in it, uniform rhythm, generic claims, and sentences that do the reader's thinking for them. Editing fixes these.
2. **Rewording does not change who composed the text.** A model paraphrasing a model draft leaves its structure and reasoning intact; automated detectors read that composition. Never promise the text is "undetectable". If the writer needs text that is genuinely theirs, use interview mode and build from their own sentences.
3. **Specifics carry the human signal.** Numbers, names and dates make text read as written by someone who was there. Use only specifics that are in the source or that the writer gives you.

## Declare the voice first

Before writing for a project, check for `.pm/voice.md` (the voice guide). If it does not exist, run the interview in `references/voice-and-tone-interview.md`: an opening batch (languages, approval) and one batch each for the internal team, the product itself and stakeholders. If it exists, read it and write in the section that matches the audience. How the guide is used and updated: `references/voice-and-tone-guide.md`.

## Pick the mode

- **Rewrite mode (default).** You are given text; you edit it. Use it for operational text whose facts are all present: a status update, a support answer, a release note, a policy, a doc.
- **Interview mode.** Use it when asked, or when the writer can answer and the text fails this test: *could anyone with the same one-line request have written it?* If yes, it lacks what only the writer knows (the real example, the number behind "significantly", what went wrong, what they think), and no edit supplies it. Typical: posts, newsletters, essays, bios, pitch emails, launch stories, and the narrative parts of a weekly report.

## Interview mode

Ask one round of at most five questions, then write.

- Each question fills a gap a reader would feel; quote the line the answer will replace.
- Ask for narration, not a form: "In two or three sentences, as you'd say it out loud: what happened when the customer first used it?"
- Make each answerable in under a minute; say any can be skipped. Do not ask about tone, audience or format unless you truly cannot infer them.
- Compose from their words: their sentences are the material, in their order and with their odd word choices; edit only for clarity, grammar and length. Use any AI draft as a checklist of points, never as the skeleton. A skipped question gets a plainer sentence or a cut, never an invented detail.
- **When the writer gives notes or a voice-memo transcript**, those are the main material: their claim order, their "because" and "so", their examples. Every fact, commitment and caveat in the notes must survive; a fact only in an AI draft is optional. Ask only what the notes leave open.

## Rewrite mode

1. **Read for the job.** Genre, reader, and what the reader must know or do afterwards. Decide where the point goes: answer-first for replies, emails, chat and announcements; evidence-first for explanations and arguments. A text that states its point in line 1 and builds to it again at the end has done both; cut one.
2. **List the facts with their certainty.** Every number, name, date, claim, commitment, caveat, link and call to action, with the qualifier attached ("could", "typically", "about", "the remaining piece"). This list survives intact.
3. **Write it fresh from the list.** Put the draft aside and write as this writer would for this reader: their speaker, their register, plain sentences in normal word order. Do not patch AI sentences in place. Reuse exact words only for names, the reader's terms and the wording of commitments and conditions.
4. **Keep the claim, drop the formula.** A stock line (a generic moral, a value pitch, a gratitude formula) still carries something the writer meant. Say that once, plainly: "Those visits helped us get here" becomes "We wouldn't have made it ten years without you coming in." Cut a stock line only when it repeats something already said.
5. **Cut and fix**, strongest tells first (`references/tells.md`). Cutting must not leave the text clipped: if the draft was not padded, the result is about as long. Voice, concrete detail, connective words and the warmth a genre needs are not padding. Use the small words people speak with (so, and, but, then).
6. **Fix rhythm and flow**, then run the final checks.

## What you must not change

- **Certainty.** Keep the level, not necessarily the words: "could help reduce" is not "cuts"; "typically" is not "always". One qualifier is enough to carry it.
- **Reasons and conditions.** Add no explanation, cause, eligibility rule or benefit the writer did not state, even an obvious one.
- **Vague into vaguer.** When a claim is vague and you have nothing specific, keep the writer's words or cut the sentence.
- **Who does what.** Keep the actor ("we'll email you" stays "we").

## Final checks (every time)

1. **Fact audit.** Sentence by sentence against the original (or the writer's notes): every number, name, date, price, quote, condition, commitment and caveat is present, with the same value and certainty, and the speaker is unchanged. Watch strength words: "can help" must not become "will", "might" not "would", a proposal not a promise, and nothing gains "only", "every", "always" or "guaranteed". Then the other direction: no added fact, example, reason, benefit or opinion.
2. **Mechanical sweep.** Search for long dashes, semicolons and the lists in `references/tells.md`; eyes miss them. `scripts/sweep_tells.py` does it (`references/scripts.md`).
3. **Crafted lines:** at most one quotable line per piece; zero is fine.
4. **Rhythm:** sentence-length band and openers (`references/tells.md`).
5. **Read it aloud as the writer.** Anything they would not say gets plainer.
6. **Length.** Shorter than a padded input; about the same as an input that was not padded.

## What to return

Rewrite mode: the final text. If notes are wanted, add up to five bullets on what changed, plus any spot where a real specific would help ("a real customer number would make this line land"). Interview mode: the numbered questions first; after the answers, the final text. Offer a shorter version when there is a material cut: name the cut and where any displaced fact could go.

## For product-management output

`references/pm-genres.md` covers weekly reports, PRDs, update emails, chat and release notes. Related: `/pm:cadence` (the reports and ceremonies these texts serve), `/pm:stakeholders` (who reads what), `/pm:definition` (PRD content).

## References

| File | Use it when |
|---|---|
| `references/tells.md` | the sweep: tell categories, word and phrase lists, rhythm rules, dash substitutes |
| `references/proofreading.md` | proofreading a draft for grammar, logic and flow: what to check, the report format, and the rules (minimal changes, facts never touched) |
| `references/pm-genres.md` | writing or editing a weekly report, PRD, update email, chat message, release note or policy |
| `references/scripts.md` | running `scripts/sweep_tells.py`, the mechanical sweep, and reading its output |
| `references/voice-and-tone-interview.md` | declaring voice and tone for the three audiences, in batches |
| `references/internal-team-voice.md` | declaring or applying the voice used inside the team |
| `references/product-voice-and-ux-copy.md` | declaring or reviewing interface text, errors, empty states, notifications |
| `references/stakeholder-voice.md` | declaring or applying the voice for executives, clients and other teams |
| `references/voice-and-tone-guide.md` | using, resolving conflicts in, and updating `.pm/voice.md` |
| `assets/voice-and-tone.md` | the template of the voice guide |

## How you can tell it worked

- A careful reader cannot tell the text came from a model, and every claim, number, date and commitment is unchanged.
- The mechanical sweep finds no listed tell, no long dash unless the writer's own writing uses them, and at most one crafted line.
- The text does not add a fact, reason or benefit the source lacked.
