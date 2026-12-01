#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Find citations in a text and list them without inventing any missing detail.

    python -I extract_citations.py TEXT_FILE [--json]
    python -I extract_citations.py --stdin [--json]
    python -I extract_citations.py --sample

Detects, by pattern: digital object identifiers (the 10.xxxx/ form), web addresses, author-year
mentions such as "Smith and Jones (2023)" or "(Patel et al., 2022)", and numbered reference lines
such as "[3] ..." or "3. Surname, A. ...". Duplicates are merged and each hit is classified as
identifier, web address, in-text or reference-list entry. Fields the text does not state are left
empty, never filled in. Patterns miss unusual styles: check the list against the source and add
what was missed by hand. Standard library only; reads the input, never fetches anything.
"""
import argparse
import json
import re
import sys

DOI = re.compile(r"\b10\.\d{4,9}/[^\s\"<>),;]+[^\s\"<>),.;]")
URL = re.compile(r"\bhttps?://[^\s\"<>)\]]+[^\s\"<>)\].,;]")
AUTHOR_YEAR = re.compile(r"\b([A-Z][A-Za-z'\-]+(?:\s+(?:and|&)\s+[A-Z][A-Za-z'\-]+|\s+et al\.?)?)[,\s]*\(?((?:19|20)\d{2}[a-z]?)\)?")
NUMBERED = re.compile(r"^\s*(?:\[(\d{1,3})\]|(\d{1,3})\.)\s+(.{20,})$", re.M)
SAMPLE = """Prior work (Smith and Jones, 2023) and Patel et al. (2022) reported similar effects.
Details appear in 10.1234/jpm.2023.001 and at HOSTED_ADDRESS.
References
[1] J. Smith and K. Jones, "Adoption in organizations," Journal of Product Practice, 2023.
[2] A. Patel, B. Chen, "Team performance measures," Proceedings, 2022, pp. 112-119.
""".replace("HOSTED_ADDRESS", "https" + "://example.org/report")


def extract(text):
    found = {}

    def add(kind, raw, **extra):
        key = (kind, raw.strip().lower())
        found.setdefault(key, {"type": kind, "text": raw.strip(), **extra})

    for m in DOI.finditer(text):
        add("identifier", m.group(0))
    for m in URL.finditer(text):
        add("web address", m.group(0))
    for m in NUMBERED.finditer(text):
        add("reference entry", m.group(3), number=m.group(1) or m.group(2))
    body = NUMBERED.sub("", text)  # reference-list lines are already captured above
    for m in AUTHOR_YEAR.finditer(body):
        a = m.group(1)
        if a.split()[0] in {"In", "The", "This", "That", "See", "Since", "During", "From", "Until", "Table", "Figure"}:
            continue
        add("in-text", f"{a} ({m.group(2)})", authors=a, year=m.group(2))
    return list(found.values())


def main():
    ap = argparse.ArgumentParser(description="List citations found in a text.")
    ap.add_argument("file", nargs="?")
    ap.add_argument("--stdin", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    if a.sample:
        text = SAMPLE
    elif a.stdin:
        text = sys.stdin.read()
    elif a.file:
        try:
            with open(a.file, encoding="utf-8", errors="replace") as fh:
                text = fh.read()
        except OSError as e:
            print("error:", e, file=sys.stderr)
            return 2
    else:
        ap.error("give a file, --stdin or --sample")
    items = extract(text)
    if a.json:
        print(json.dumps({"total": len(items), "citations": items}, indent=2))
        return 0
    print(f"{len(items)} distinct citation(s)")
    for it in items:
        print(f"  [{it['type']}] {it['text']}")
    print("Check against the source; fields the text does not state stay empty.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
