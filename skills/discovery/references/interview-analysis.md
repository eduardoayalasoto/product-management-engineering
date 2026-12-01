# Interview analysis: coding, severity and recurrence

Purpose: turn a pile of interview transcripts into coded, comparable evidence and decide which findings are patterns and which are single stories.
Use it when: you hold three or more transcripts or notes, or one transcript is long enough that you need a fixed way to read it. Script preparation and per-interview summaries live in `references/interviews.md`.

## 1. Interview shape that makes analysis easy

A 35-minute semi-structured session fits four blocks: context (5 min, role and typical week), problem exploration (15 min), solution reaction (10 min, only if a rough concept exists), wrap-up (5 min, referrals and permission to follow up).

| Block | Questions that produce usable evidence |
|---|---|
| Context | What do you do in a normal week? Which tools do you use for this task? |
| Problem | What is the hardest part? Tell me about the last time it went wrong. What did you do? How often? What does it cost you in time, money or stress? What have you tried, and why did it not work? |
| Solution reaction | What is your first reaction? How does it compare with today? What would stop you from using it? Who else would have to agree? |
| Switching (jobs lens) | When did you first realize you needed something like this? What did you use before and why did you leave it? What almost stopped you? What would send you back? |
| Wrap-up | What should I have asked? Who else should I talk to? May I follow up? |

Rules: never ask "would you use this"; ask for the last time. Count to seven in silence before filling a gap. Take minimal notes live and record with permission. Ask "why" up to five times on the same story to reach the cause.

## 2. Coding scheme

Tag every statement once, in the participant's words:

| Tag | Meaning | Strength signal |
|---|---|---|
| PAIN | Something that blocks, slows or frustrates | Frequency, cost, workaround, emotion |
| DELIGHT | Something that works well and should be protected | Spontaneous mention, repeated use |
| ASK | A feature or change they propose | Treat as a clue to a need, never as the requirement |
| JOB | What they are trying to get done, with situation and expected outcome | "When I..., I want to..., so I can..." |
| BEHAVIOR | What they actually did | Outranks anything they say they would do |
| CONTEXT | Where, when, with whom, with which tools | |
| NUMBER | Time, money, volume, frequency | Needed to size the problem |
| RIVAL | A competitor or workaround mentioned | Feeds `/pm:market-research` |

**Pain severity** (high, medium, low): raise it for words of absolutes or loss ("always", "every time", "never", "lost", "hours"), for a stated cost, and for an existing workaround; lower it for "sometimes" and "a bit". **Ask priority**: high when it is attached to a high-severity pain, otherwise normal.

## 3. Aggregating across interviews

1. Code each transcript on its own, then build one table: theme by participant.
2. Merge wording variants of the same theme (export, exporting, download of the report) before counting.
3. A **pattern needs three or more independent participants**. One or two mentions stay "signal to watch"; do not size or build on them.
4. For each pattern record: statement, participants (count and ids), strongest quote, typical severity, workaround seen, number if any, and which segment raised it.
5. Rank patterns by frequency x severity x strategic fit x solvability (score each 1-5). The top ones become opportunities in the tree (`references/opportunity-solution-tree.md`) and the untested beliefs behind them go to the register (`references/assumptions.md`).
6. Keep a "contradictions" list: where what a participant said conflicts with what they did or with another participant. Do not average them away; each is a question for the next conversation.

A keyword tagger (`scripts/interview_analyzer.py`, see `references/scripts.md`) can do the first pass of steps 1-3. It matches words only, so read each flagged sentence in context before trusting it.

## 4. Sample sizes and when to stop

| Goal | Rough number |
|---|---|
| Hear the main problems of one segment | 5-8 interviews per segment |
| Cover power users and people who left | Mix both; do not interview only fans |
| Stop | New interviews add no new theme for two sessions in a row |
| Confirm a pattern by another method | Pair it with usage data or a survey (`/pm:market-research`, `/pm:analytics`) |

## 5. Reporting

One page: the question and decision the research serves; who was interviewed (segment, count, how found); the three to five patterns with counts and a quote each; what was surprising; what stays unknown; the next test. Anonymize participants in shared outputs and follow the project's consent and retention rules (`/pm:legal-privacy`).

## How you can tell it worked

- Every pattern in the report shows how many independent participants raised it, and no pattern rests on fewer than three.
- Statements about behavior are kept apart from statements about intent, and contradictions are listed.
- Each pattern ends in an opportunity or a named assumption with a test, not in a feature request.
