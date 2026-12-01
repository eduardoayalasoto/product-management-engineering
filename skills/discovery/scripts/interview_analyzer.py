#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Tag interview transcripts with simple keyword rules and report recurring patterns.

    python -I interview_analyzer.py TRANSCRIPT [TRANSCRIPT ...] [--competitors a,b] [--json]
    python -I interview_analyzer.py --sample

Per transcript it lists pain points (with severity), delights, requests (with priority),
job statements, key quotes, numbers mentioned and competitor mentions, and a sentiment
score from -1 to 1. With two or more transcripts it also reports the themes that recur
across participants; a theme is a pattern only when 3 or more participants raise it.
The rules are keyword matches: treat the output as a first pass to read against the
transcript, never as a finding. Standard library only; no network; writes nothing.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

PAIN = ["frustrat", "annoy", "difficult", "hard to", "confus", "slow", "problem", "issue", "struggl", "challeng",
        "pain", "waste", "manual", "repetitive", "tedious", "time-consuming", "complicated", "unclear", "workaround"]
DELIGHT = ["love", "great", "easy", "simple", "quick", "fast", "helpful", "useful", "saves", "efficient",
           "convenient", "intuitive", "clear"]
REQUEST = ["would be nice", "i wish", "i hope", "we need", "should have", "would love", "if only", "it would help",
           "what if", "have you considered", "i'd like", "i want"]
JOB = [r"when i\s+(.+?),\s*i want to\s+(.+?)(?:\s+so that\s+(.+))?$", r"i need to\s+(.+?)(?:\s+because\s+(.+))?$",
       r"my goal is to\s+(.+)", r"i(?:'m| am) trying to\s+(.+)", r"helps me\s+(.+)"]
HIGH = ["always", "every time", "never", "impossible", "hate", "unusable", "lose", "lost", "cost", "hours", "blocker"]
LOW = ["sometimes", "a bit", "slightly", "minor", "occasionally"]
STOP = set("""the a an and or but if then so to of in on for with is are was were be been it this that these those i we you
they he she my our your their at as by from not no yes do does did have has had can could would should will just very
really about into than too also more most some any one all there here what when where how why which who them me us""".split())
NUM = re.compile(r"(?:[$€£]\s?\d[\d,.]*\s?[kKmM]?|\b\d[\d,.]*\s?(?:%|percent|hours?|minutes?|days?|weeks?|months?|people|users|customers|x)\b)")

SAMPLE = {
    "p1": "I'm trying to close the month faster. Every time I export the report it is slow and I spend hours fixing it by "
          "hand, a manual workaround. I wish it would send me an alert. The new dashboard is easy and I love the summary. "
          "We lose about 4 hours a week. Tool Alpha does this better.",
    "p2": "When I prepare the weekly numbers, I want to see them in one place so that I can answer my manager. The export is "
          "slow and confusing. It would be nice to schedule the report. Sometimes the filters are a bit unclear.",
    "p3": "Honestly the export is the hardest part, always slow. I need to share results with finance. I hope you add "
          "scheduling. The summary is simple and useful. We tried Tool Alpha but it was complicated.",
}


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def severity(s):
    low = s.lower()
    n = sum(w in low for w in HIGH) - sum(w in low for w in LOW)
    return "high" if n >= 2 else ("medium" if n == 1 else "low")


def tag(s, words):
    low = s.lower()
    return next((w for w in words if w in low), None)


def themes(text):
    """Distinct content words found in pain or request sentences of one transcript."""
    found = set()
    for s in sentences(text):
        if tag(s, PAIN) or tag(s, REQUEST):
            found |= {w for w in re.findall(r"[a-z][a-z-]{3,}", s.lower()) if w not in STOP and w not in PAIN}
    return found


def analyze(text, competitors):
    sents = sentences(text)
    out = {"pain_points": [], "delights": [], "requests": [], "jobs": [], "quotes": [], "numbers": [], "competitors": []}
    pos = neg = 0
    for s in sents:
        low = s.lower()
        if tag(s, PAIN):
            out["pain_points"].append({"quote": s, "severity": severity(s)})
            neg += 1
        if tag(s, DELIGHT):
            out["delights"].append({"quote": s})
            pos += 1
        if tag(s, REQUEST):
            out["requests"].append({"quote": s, "priority": "high" if severity(s) != "low" else "normal"})
        for pat in JOB:
            m = re.search(pat, low)
            if m:
                out["jobs"].append(" | ".join(g for g in m.groups() if g))
                break
        if len(s) > 40 and (severity(s) != "low" or "?" in s or any(w in low for w in ("because", "instead", "but "))):
            out["quotes"].append(s)
    out["numbers"] = sorted({m.group(0).strip() for m in NUM.finditer(text)})
    out["competitors"] = sorted(c for c in competitors if c and c.lower() in text.lower())
    out["sentiment"] = round((pos - neg) / max(pos + neg, 1), 2)
    out["quotes"] = out["quotes"][:5]
    return out


def main():
    ap = argparse.ArgumentParser(description="Keyword-based first pass over interview transcripts.")
    ap.add_argument("files", nargs="*", help="plain-text transcripts, one per participant")
    ap.add_argument("--competitors", default="", help="comma-separated names to look for")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    ap.add_argument("--sample", action="store_true", help="run on three built-in transcripts")
    a = ap.parse_args()
    comps = [c.strip() for c in a.competitors.split(",")]
    if a.sample:
        texts, comps = SAMPLE, ["Tool Alpha"]
    elif a.files:
        texts = {Path(f).stem: Path(f).read_text(encoding="utf-8", errors="replace") for f in a.files}
    else:
        ap.error("give transcript files or --sample")
    results = {k: analyze(t, comps) for k, t in texts.items()}
    shared = Counter(w for t in texts.values() for w in themes(t))
    recurring = {w: n for w, n in shared.items() if n >= 3}
    if a.json:
        print(json.dumps({"participants": results, "themes_in_3_plus_participants": recurring}, indent=2))
        return 0
    for k, r in results.items():
        print(f"== {k}  sentiment {r['sentiment']:+}")
        for p in r["pain_points"]:
            print(f"  PAIN [{p['severity']}] {p['quote']}")
        for q in r["requests"]:
            print(f"  ASK  [{q['priority']}] {q['quote']}")
        for j in r["jobs"]:
            print(f"  JOB  {j}")
        if r["numbers"]:
            print("  NUMBERS", "; ".join(r["numbers"]))
        if r["competitors"]:
            print("  COMPETITORS", ", ".join(r["competitors"]))
    if recurring:
        print("\nThemes raised by 3+ participants (a pattern):")
        for w, n in sorted(recurring.items(), key=lambda x: -x[1])[:12]:
            print(f"  {w}: {n}/{len(texts)}")
    elif len(texts) < 3:
        print(f"\nOnly {len(texts)} transcript(s): no theme can count as a pattern yet (needs 3+ participants).")
    else:
        print("\nNo theme appears in pain or request sentences of 3 or more participants.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
