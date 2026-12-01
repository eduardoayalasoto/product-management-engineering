# Cadence scripts

Purpose: describe the helper scripts bundled with `/pm:cadence`. They are standard-library Python 3.9+, make no network calls and never write files.

Use it when: you want counts from a transcript before writing the analysis in `references/meeting-analysis.md`.

## transcript_stats.py

Computes per-speaker statistics from one or more transcripts.

```
python -I skills/cadence/scripts/transcript_stats.py notes.txt --me Speaker1
python -I skills/cadence/scripts/transcript_stats.py a.vtt b.json --json
python -I skills/cadence/scripts/transcript_stats.py --help
```

| Input | Notes |
|---|---|
| Plain text or Markdown | `Name: text`, `Name: 00:01:02 text`, or a `Name 00:01:02` header line followed by text |
| Caption files | Cue timestamps and `<v Name>` voice tags |
| JSON | Array (or `segments`) of objects with `speaker`, `text` and optional `start` |

Output per speaker: words, share of total, turns, average and longest turn, interruptions (only with timestamps), filler rate per 100 words, hedge count, question types (open, closed, leading, clarifying, building). Flags appear for missing speaker labels, under 500 words, turns over 200 words, filler rate above 3 per 100, and dominating share when `--me` is given.

Limits: word lists are English; question typing and interruption detection are heuristics. Always read the quoted context before reporting a flag.

## How you can tell it worked

- Running the script with `--help` prints usage and exits with code 0.
- On a labeled sample, the shares sum to about 100%.
- Every flag you report in the analysis was checked against the transcript text.
