#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Mechanical sweep for the writing skill: count what eyes miss in a final read.

    python -I sweep_tells.py FILE          read a file
    python -I sweep_tells.py -             read standard input
    python -I sweep_tells.py FILE --json   machine-readable output

It counts long dashes, semicolons, stock AI vocabulary, filler transitions, pause-and-point
lines, restating closers, hedges, bold-label starts, exclamation marks, chat residue, and the
sentence-length band and opener share. It flags; it never rewrites. A single hit is weak
evidence and several in one passage are the tell. Leave a word alone inside a quotation, a
product name or a passage that discusses the word. Always exits 0 on a readable file.
Standard library only; no network.
"""
import argparse
import json
import re
import statistics
import sys

AI_WORDS = ("delve bolster illuminate elucidate transcend intertwine espouse exemplify "
            "underpin underscore tapestry synergy beacon interplay intricacies intricate "
            "symphony kaleidoscope myriad plethora advancements vibrant meticulous "
            "cutting-edge game-changing unparalleled commendable indelible poignant "
            "tireless unwavering unyielding timeless ever-evolving").split()
AI_PHRASES = ["shed light on", "grapple with", "important to note", "stands as a testament",
              "rich tapestry", "navigate the complexities", "key takeaway", "paving the way",
              "look no further", "that being said", "in today's fast-paced",
              "ever-changing landscape", "harness the power", "thrilled to announce",
              "excited to announce"]
MARKETING = ["empower", "unlock", "elevate", "seamless", "streamline", "revolutioniz",
             "supercharge", "next-level", "best-in-class", "world-class", "game-changer"]
TRANSITIONS = ["Additionally", "Furthermore", "Moreover", "However", "Importantly", "Critically",
               "Notably", "Ultimately", "Therefore", "In fact", "In conclusion", "Lastly",
               "That said", "Needless to say", "In other words"]
POINTING = [r"here'?s (the thing|what|why)", r"let me (be clear|explain)", r"let'?s (break|dive)",
            r"^[A-Z][^.:!?\n]{2,40}: [a-z]", r"notice how", r"as you can see", r"this means that",
            r"what do you think\?", r"\bthoughts\?\s*$", r"the bottom line", r"let that sink in",
            r"it'?s not (just )?(about )?[^.]{1,40}[,.;] it'?s", r"\bnot just\b[^.]{1,60}\bbut\b"]
HEDGES = ["arguably", "it's worth noting", "it is worth noting", "could potentially",
          "it's important to note", "it is important to note", "to some extent", "in many ways"]
ATTRIBUTION = ["posits", "contends", "asserts", "maintains that", "concedes"]
CHAT_RESIDUE = ["great question", "certainly!", "of course!", "absolutely!", "i hope this helps",
                "i hope this email finds you well", "let me know if you'd like", "feel free to reach out",
                "here's a revised version", "as an ai", "as of my last update", "happy to help"]
OPENER_WORDS = {"the", "it's", "that's", "this", "you", "it", "these"}


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [p.strip() for p in parts if len(p.strip().split()) >= 2]


def sweep(text):
    """Return a dict of findings; values are counts or lists of hits."""
    low = text.lower()
    found = {}

    def add(label, hits):
        if hits:
            found[label] = hits

    add("long dashes", text.count("—") + len(re.findall(r" – | -- ", text)))
    add("semicolons", text.count(";"))
    add("AI words", [w for w in AI_WORDS if re.search(r"\b" + re.escape(w), low)])
    add("AI phrases", [p for p in AI_PHRASES if p in low])
    add("marketing words", [w for w in MARKETING if w in low])
    add("filler transitions", [t for t in TRANSITIONS if re.search(r"(^|[.!?]\s+|\n)" + t + r"\b", text)])
    add("pause-and-point, closers, contrasts",
        [m.group(0)[:50] for p in POINTING for m in re.finditer(p, text, re.I | re.M)])
    add("filler hedges", [h for h in HEDGES if h in low])
    add("op-ed attribution verbs", [v for v in ATTRIBUTION if re.search(r"\b" + v + r"\b", low)])
    add("chat residue", [c for c in CHAT_RESIDUE if c in low])
    add("bold-label starts", len(re.findall(r"^\s*\*\*[^*]{1,60}(?:\*\*[.:]|[.:]\*\*)", text, re.M)))
    add("exclamation marks", text.count("!"))
    lens = [len(s.split()) for s in sentences(text)]
    if len(lens) >= 4:
        med = statistics.median(lens)
        band = sum(1 for x in lens if abs(x - med) <= 5) / len(lens)
        mean = statistics.mean(lens)
        found["sentences"] = {"count": len(lens), "mean_words": round(mean, 1), "share_within_5_of_median": round(band, 2),
                              "uniform": band >= 0.7, "advice": ("merge short ones" if mean < 11 else "vary length") if band >= 0.7 else ""}
        starts = [s.split()[0].lower().strip("\"'") for s in sentences(text)]
        share = sum(1 for s in starts if s in OPENER_WORDS) / len(starts)
        if share >= 0.4:
            found["openers"] = f"{share:.0%} of sentences start with The/It/This/That/You"
    found["words"] = len(text.split()) or 1
    return found


def render(found):
    out = []
    for k, v in found.items():
        if k == "sentences":
            note = f" (uniform: {v['advice']})" if v["uniform"] else ""
            out.append(f"sentences: {v['count']}, mean {v['mean_words']} words, "
                       f"{v['share_within_5_of_median']:.0%} within 5 words of the median{note}")
        else:
            out.append(f"{k}: {v}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("file", help="a text file, or - for standard input")
    ap.add_argument("--json", action="store_true", help="print findings as JSON")
    a = ap.parse_args()
    if a.file == "-":
        text = sys.stdin.read()
    else:
        with open(a.file, encoding="utf-8") as fh:
            text = fh.read()
    found = sweep(text)
    if a.json:
        print(json.dumps(found, indent=2, ensure_ascii=False))
    else:
        print("\n".join(render(found)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
