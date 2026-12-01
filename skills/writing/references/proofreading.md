# Proofreading: grammar, logic and flow

Purpose: review a text for errors that confuse or mislead a reader and suggest targeted fixes, without rewriting it. It is a copyeditor's pass: the author keeps their voice.
Use it when: a draft (report, email, PRD, release note, interface text) must be checked before it goes out, or someone asks "is this clear and correct?". Run the AI-tells sweep (`references/tells.md`) separately: proofreading looks for mistakes, the sweep looks for machine-sounding patterns.

## Before reading

1. **Objective:** what the text must achieve (inform, persuade, request a decision, instruct). If it is not stated, ask once or write `[pending: confirm with <role>]`.
2. **Audience and register:** who reads it and how formal it should be. If `.pm/voice.md` exists, take the audience, language and register from the matching section (`/pm:writing`, voice and tone guide) and check the text against it.
3. **Language and variant:** proofread in the text's own language and variant (for example Latin-American Spanish, British English). Apply that language's rules, not English ones. If the text mixes languages on purpose (terms kept in another language), leave those terms alone.

## What to look for

| Category | Examples | Typical fix |
|---|---|---|
| **Grammar** | Spelling, punctuation, agreement between subject and verb or noun and adjective, tense that wobbles within a timeframe, articles, misplaced modifiers | The corrected form, with the rule in plain words |
| **Logic** | A claim with no support, a contradiction between two statements, a cause asserted without evidence, an unfinished thought, a figure or date that disagrees with another in the same text | Ask for the evidence, reconcile the statements, or mark the claim as unsupported |
| **Flow** | Abrupt jumps between topics, a string of very short or very long sentences, vague pronouns ("it" with two possible referents), repeated ideas, passive voice that hides who acts, tone that shifts mid-text | Name the problem and the smallest change that fixes it |

Logic findings are about the text's own consistency and support. Never settle a factual question by guessing: flag it for the owner of the fact.

## Report

For each issue give four things: **location** (section, paragraph and sentence), **issue** (quote the few words involved), **fix** (the corrected wording of that phrase only), **why** (clarity, rule or reader effect, in plain words; more explicit when the author writes in a second language).

Order and size:

1. **Summary:** word count and issues by category.
2. **Priority fixes:** the 3 to 5 changes that most improve the reader's understanding, first.
3. **Fixes by category:** grammar, logic, flow, each ordered by severity (critical: confuses or misleads; important: hurts readability or persuasion; minor: polish).
4. **Objective and tone check:** two or three sentences on whether the text achieves its objective and whether the tone fits the audience and the voice guide.

## Rules

- **Minimal changes.** Change only what is wrong. Correct and different are not the same: leave intentional style (short punchy lines, informal register where the voice guide allows it, rhetorical repetition).
- **Never change facts.** Numbers, dates, names, quotations, commitments and decisions stay as written. If one looks wrong, report it as a logic finding and leave it.
- **Do not rewrite paragraphs.** Offer the fix for the phrase. Apply the corrections to the whole text only when the user asks for the clean version, and then show what changed.
- **Be specific.** "Unclear" is not a finding. "The pronoun `it` could mean the API or the vendor; write `the API`" is.
- **Be encouraging and brief.** Say what already works when something does.
- **Respect the voice guide.** A correction that breaks the declared voice (for example formal "you" where the guide says informal) is a defect.

## Checklist

- Spelling, punctuation and agreement checked paragraph by paragraph.
- Tense consistent within each timeframe.
- Each pronoun has one possible referent.
- Every claim is either supported in the text or marked as unsupported.
- No two statements contradict each other, and figures and dates agree.
- Transitions connect the paragraphs; repeated ideas are merged.
- Tone matches the audience and the objective.

## After the report

Offer two next steps and wait for the answer: apply all fixes and return the clean text with a list of changes, or look more closely at one section. Nothing is sent or published by the review.

## How you can tell it worked

- Every issue has a location, a quoted fragment, a fix and a reason, and the priority list names at most five items.
- Facts, figures, dates and names are identical before and after any applied correction.
- The text was checked in its own language and against the declared voice guide, and the author's voice is still recognizable.
