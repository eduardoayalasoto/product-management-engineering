#!/usr/bin/env python3
"""Compute communication statistics from meeting transcripts.

Adapted from an MIT-licensed project; see NOTICE.md.

Reads one or more transcripts (.txt, .md, .vtt, .srt, .json) and reports, per
speaker: words, share, turns, average turn length, longest turn, interruptions
(when timestamps exist), filler rate per 100 words, hedging count and question
types. Standard library only, no network. Heuristics: use the output as a prompt
for judgment, never as a verdict.

Usage: python -I transcript_stats.py FILE [FILE ...] [--me SPEAKER] [--json]
"""
import argparse
import json
import re
import sys

FILLERS = ["um", "uh", "you know", "actually", "basically", "literally",
           "so yeah", "i mean"]
HEDGES = ["maybe", "kind of", "sort of", "i guess", "potentially", "arguably",
          "if that's okay", "up to you", "whatever you think", "i'm flexible",
          "i don't want to push back", "might be a dumb question"]
TS = r"(\d{1,2}:\d{2}(?::\d{2})?(?:[.,]\d+)?)"


def to_sec(s):
    secs = 0.0
    for p in s.replace(",", ".").split(":"):
        secs = secs * 60 + float(p)
    return secs


def parse_json(text):
    data = json.loads(text)
    items = data if isinstance(data, list) else data.get("segments", [])
    out = []
    for item in items:
        t = item.get("start", item.get("timestamp_sec"))
        out.append((str(item.get("speaker", "Unknown")),
                    None if t is None else float(t), str(item.get("text", ""))))
    return out


def parse_text(text):
    """Handle 'Name: text', 'Name: 00:01:02 text', '<v Name>' cues and header lines."""
    turns, speaker, ts = [], "Unknown", None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line == "WEBVTT" or re.fullmatch(r"\d+", line):
            continue
        cue = re.match(TS + r"\s*-->\s*" + TS, line)
        if cue:
            ts = to_sec(cue.group(1))
            continue
        v = re.match(r"<v ([^>]+)>(.*)", line)
        if v:
            body = re.sub(r"<[^>]+>", "", v.group(2)).strip()
            turns.append((v.group(1).strip(), ts, body))
            continue
        head = re.match(r"^\[?([A-Za-z][\w .'-]{0,40}?)\]?\s+" + TS + r"$", line)
        if head:
            speaker, ts = head.group(1).strip(), to_sec(head.group(2))
            continue
        lab = re.match(r"^\[?([A-Za-z][\w .'-]{0,30}?)\]?:\s*(.*)$", line)
        if lab:
            speaker, body = lab.group(1).strip(), lab.group(2)
            inline = re.match(r"^\[?" + TS + r"\]?\s*(.*)$", body)
            if inline:
                ts, body = to_sec(inline.group(1)), inline.group(2)
            turns.append((speaker, ts, body))
            continue
        turns.append((speaker, ts, line))
    return turns


def merge(turns):
    merged = []
    for sp, ts, tx in turns:
        if merged and merged[-1][0] == sp and ts is None:
            merged[-1] = (sp, merged[-1][1], merged[-1][2] + " " + tx)
        else:
            merged.append((sp, ts, tx))
    return merged


def count_phrase(text, phrase):
    return len(re.findall(r"\b" + re.escape(phrase) + r"\b", text))


def classify_question(q):
    low = q.lower().strip()
    if re.search(r"don't you|shouldn't we|wouldn't you|isn't it|right\?$", low):
        return "leading"
    if re.search(r"when you said|do you mean|so you're saying|what i'm hearing", low):
        return "clarifying"
    if re.search(r"what if we also|building on|and what about", low):
        return "building"
    if re.match(r"^(did|do|does|is|are|was|were|can|could|will|would|have|has)\b", low):
        return "closed"
    return "open"


def analyze(turns, me):
    stats, total_words = {}, 0
    for i, (sp, ts, tx) in enumerate(turns):
        words = len(tx.split())
        total_words += words
        s = stats.setdefault(sp, dict(words=0, turns=0, longest=0, interruptions=0,
                                      fillers=0, hedges=0, questions={}))
        s["words"] += words
        s["turns"] += 1
        s["longest"] = max(s["longest"], words)
        low = tx.lower()
        s["fillers"] += sum(count_phrase(low, f) for f in FILLERS)
        s["hedges"] += sum(count_phrase(low, h) for h in HEDGES)
        for q in re.findall(r"[^.?!]*\?", tx):
            kind = classify_question(q)
            s["questions"][kind] = s["questions"].get(kind, 0) + 1
        if i > 0 and ts is not None and turns[i - 1][1] is not None:
            prev_end = turns[i - 1][1] + len(turns[i - 1][2].split()) / 2.5
            if turns[i - 1][0] != sp and ts < prev_end:
                s["interruptions"] += 1  # started before the previous turn ended
    rows = []
    for sp, s in sorted(stats.items(), key=lambda kv: -kv[1]["words"]):
        w = s["words"]
        rows.append(dict(
            speaker=sp, words=w,
            share_pct=round(100 * w / total_words, 1) if total_words else 0,
            turns=s["turns"], avg_turn_words=round(w / s["turns"], 1),
            longest_turn_words=s["longest"], interruptions=s["interruptions"],
            fillers_per_100_words=round(100 * s["fillers"] / w, 2) if w else 0,
            hedges=s["hedges"], questions=s["questions"]))
    flags = []
    if len(rows) < 2 or all(r["speaker"] == "Unknown" for r in rows):
        flags.append("No speaker labels: per-speaker metrics are not meaningful.")
    if total_words < 500:
        flags.append("Under 500 words: treat patterns as anecdotes.")
    for r in rows:
        if r["longest_turn_words"] > 200:
            flags.append("%s has a turn over 200 words." % r["speaker"])
        if r["fillers_per_100_words"] > 3:
            flags.append("%s filler rate above 3 per 100 words." % r["speaker"])
        if me and r["speaker"] == me and r["share_pct"] > 60 and len(rows) > 2:
            flags.append("%s speaks over 60%% in a one-to-many meeting." % me)
    return dict(total_words=total_words, speakers=rows, flags=flags)


def main():
    ap = argparse.ArgumentParser(description="Communication statistics from meeting transcripts.",
                                 epilog="Heuristic output; review quotes before drawing conclusions.")
    ap.add_argument("files", nargs="+", help="transcript files (.txt .md .vtt .srt .json)")
    ap.add_argument("--me", help="speaker label of the person being analyzed")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = ap.parse_args()
    result = {}
    for path in args.files:
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        turns = parse_json(text) if path.lower().endswith(".json") else parse_text(text)
        result[path] = analyze(merge(turns), args.me)
    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    for path, res in result.items():
        print("== %s (%d words)" % (path, res["total_words"]))
        print("speaker | share% | turns | avg | longest | interrupts | filler/100 | hedges | questions")
        for r in res["speakers"]:
            print("%s | %s | %d | %s | %d | %d | %s | %d | %s" % (
                r["speaker"], r["share_pct"], r["turns"], r["avg_turn_words"],
                r["longest_turn_words"], r["interruptions"],
                r["fillers_per_100_words"], r["hedges"], r["questions"]))
        for f in res["flags"]:
            print("flag:", f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
