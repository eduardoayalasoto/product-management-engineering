# Analyze meetings: transcripts into evidence-backed feedback

Purpose: turn one or many meeting transcripts into measured, quoted feedback on how meetings run and how a person communicates in them, so habits can change.

Use it when: someone asks "how do I come across in meetings?", you review meeting effectiveness across a period, or a facilitator wants feedback. For minutes, decisions and action items of a single meeting use `references/summarize-meeting.md` instead; this file is about patterns, not outcomes.

## Step 1: Inventory and confirm scope

Collect every transcript (plain text, notes, caption files, exported JSON, document exports). For each one record: file, date (from the name or the content), duration (from timestamps), participant count, word count. Print the inventory as a table and let the user confirm scope before heavy analysis.

Identify the person being analyzed. If unclear, ask; do not guess. Use roles in the output unless the user needs names.

## Step 2: Normalize

Convert every format to one structure: `speaker`, `timestamp (seconds or empty)`, `text`.

| Format | Handling |
|---|---|
| Caption files | Cue times plus text; the speaker may be inline or a prefix |
| Plain text or Markdown | Strip formatting; read `Name:` or `[Name]` prefixes |
| Document exports | Extract text, then treat as plain text |
| JSON | Array of objects with speaker and text fields |

Missing timestamps: skip timing metrics (pace, pauses, interruptions) and keep text metrics. Missing speaker labels: say so up front, run only whole-transcript text metrics and suggest re-exporting with speaker identification. `scripts/transcript_stats.py` does the parsing and the counts (see `references/scripts.md`).

## Step 3: Run the modules that apply

Modules are independent. Skip those the data cannot support. The signals, thresholds and benchmarks per module are in `references/meeting-quality-signals.md`.

1. **Speaking dynamics:** share, turns, turn length, longest monologue, interruptions.
2. **Directness and conflict:** hedging, avoidance patterns, with severity and a more direct rewrite.
3. **Verbal habits:** filler words per 100 words, with situational spikes.
4. **Questions and listening:** question mix and listening indicators.
5. **Facilitation and decisions:** only when the person organized the meeting.
6. **Energy and sentiment:** the arc of the person's language across the meeting.
7. **Meeting effectiveness:** purpose stated, decisions explicit, owners and dates assigned, time on topic.

## Step 4: Weigh by context before judging

- Role matters. A facilitator should talk less than a presenter. Equal speaking time is not the goal.
- Meeting type matters. Hedges are weak in decision meetings and fine in brainstorming.
- Length matters. Skip filler and conflict analysis under about 20 minutes; caveat anything under 5 minutes or 500 words.
- Language matters. Word lists are language-specific; for another language rely on structural metrics (shares, turns, question counts) and say so.
- One meeting is a snapshot. Require three or more meetings before coaching on trends; with one, report findings for that meeting only.

## Step 5: Write the report

Omit any section without enough data.

```
# Meeting insights report
Period · meetings analyzed · total words · the person's average speaking share

## Top 3 findings
Ranked by impact: 2-3 sentences each plus one quote with its timestamp.

## Detailed analysis
Speaking dynamics · Directness and conflict · Verbal habits (only if above
threshold) · Questions and listening · Facilitation (if applicable) · Energy

## Strengths
Three specific things done well, each with evidence.

## Growth opportunities
Three, ranked: what to change, why it matters, one "try this next time" action.

## Comparison with the previous period
Only if an earlier analysis exists: change on each key metric.
```

Rules: every claim carries a quote or a number; raw counts always come with a benchmark ("47 fillers" alone is demoralizing and meaningless); strengths come before growth areas.

## Step 6: Offer follow-ups, do not do them unprompted

- Deep dive into one meeting or pattern.
- A one-page cheat sheet with the three habits to change.
- Save current metrics as a baseline for the next period.
- Export as Markdown or JSON for a review conversation.

Feedback about people is sensitive: share it only with the person it concerns unless they say otherwise.

## Anti-patterns

| Anti-pattern | Why it fails | Instead |
|---|---|---|
| Analyzing without speaker labels | Per-person metrics are impossible | Ask for a re-export |
| Every module on a five-minute standup | Overkill, noisy | Auto-skip modules by length |
| Counts without context | Demoralizing, not actionable | Benchmark and trajectory |
| One meeting as a verdict | Snapshot, not pattern | Three or more meetings |
| Flagging every hedge | "I think" is fine in ideation | Split by meeting type |

## How you can tell it worked

- Every finding has a quote or number, with a timestamp when available.
- No metric appears without its benchmark or caveat.
- Trend claims rest on three or more meetings.
- The report names role and meeting type before judging speaking share or hedging.
