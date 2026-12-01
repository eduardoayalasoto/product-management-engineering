# Meeting quality signals

Purpose: the detailed signals, thresholds and wording lists behind each analysis module in `references/meeting-analysis.md`, plus a pattern view across several meetings.

Use it when: you are scoring a transcript, deciding whether something is a real flag, or comparing meetings over a period.

## Speaking dynamics

Per speaker: words and share of total, turns, average words per turn, longest monologue (flag above 60 seconds or 200 words), interruptions (a turn that starts within about 2 seconds of the previous speaker's last timestamp, or breaks a sentence).

Flags:
- The person speaks over 60% in a one-to-many meeting (dominating).
- The person speaks under 15% in a meeting they facilitate (disengaged or over-delegating).
- A participant never speaks (excluded voice).
- Interruption ratio above 2:1 (interrupts others twice as often as interrupted).

## Directness and conflict

Hedging, counted per instance and totaled per meeting:
- Qualifiers: maybe, kind of, sort of, I guess, potentially, arguably.
- Permission seeking: "if that's okay", "I don't know if this is right but".
- Deflection: "whatever you think", "up to you", "I'm flexible".
- Softeners before disagreement: "I don't want to push back but", "this might be a dumb question".

Avoidance patterns (need context; give a confidence level):
- Topic change right after tension (a problem is raised, the reply pivots to logistics).
- Agreement without commitment: "totally" with no action afterward.
- Shrinking others' concerns: "it's probably not a big deal".
- No feedback in a one-to-one where performance topics would be expected.

For each flag keep: the quote with two turns before and after; severity (low: one hedge word; medium: hedging pattern in one exchange; high: a necessary conversation clearly avoided); a more direct rewrite.

## Verbal habits

Count: um, uh, like (non-comparative), you know, actually, basically, literally, tag question "right?", "so yeah", "I mean". Report total, rate per 100 words, breakdown by type and situational spikes (answering a senior person, giving negative feedback, cold questions). Flag only above about 3 per 100 words; below that it is normal speech.

## Questions and listening

| Type | Example |
|---|---|
| Closed | "Did you finish the report?" |
| Leading | "Don't you think we should ship sooner?" |
| Open | "What is blocking you on this?" |
| Clarifying | "When you said X, did you mean Y?" |
| Building | "What if we also did Z?" |

Good listening: clarifying and building questions, paraphrasing ("what I am hearing is..."), referring back to an earlier point, inviting quiet participants. Poor listening: asking what was already answered, restating one's own point without acknowledging the reply, answering with an unrelated topic. Report the ratio of open, clarifying and building to closed and leading.

## Facilitation and decisions (organizers only)

Agenda adherence and drift; time per topic against plan; inclusion of quiet participants; decisions stated explicitly with owner and date; action items with owner and deadline versus vague; parking-lot discipline (deferred or derailed).

## Energy and sentiment

Positive markers: agreement, encouragement, humor, praise. Negative: frustration, dismissiveness, sarcasm, curt replies. Flat: monosyllables. Flag energy drops (shorter, less substantive turns); they often track discomfort, boredom or avoidance.

## Effectiveness score per meeting

Answer yes or no for each, then count:
1. Purpose stated in the first minutes.
2. Every attendee had a reason to be there.
3. Decisions were explicit.
4. Each action has an owner and a date.
5. The meeting ended on time.
6. Discussion stayed on the agenda, or deviations were parked.

Five or six: healthy. Three or four: fixable with an agenda and a closing recap. Two or fewer: question whether the meeting should exist.

## Across meetings

Keep one row per meeting: date, type, duration, the person's share, hedges, filler rate, effectiveness score. Look at the direction over time, not single values, and note what changed in between (a new facilitation habit, a different audience).

## How you can tell it worked

- Each flag used the threshold here or states why it deviated.
- Facilitation signals were applied only to meetings the person organized.
- The cross-meeting table shows at least three rows before any trend is claimed.
