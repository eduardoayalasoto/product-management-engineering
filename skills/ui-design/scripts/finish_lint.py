#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Scan interface source for unfinished work before a screen is called done.

    python -I finish_lint.py PATH [PATH ...] [--max-raw-colors 12]
    python -I finish_lint.py --sample

Blocking findings (unfinished work, wrong whatever the brief says):
  INERT_HANDLER      an event handler that does nothing, only logs or alerts, or holds a to-do
  DEAD_LINK          a link to "#", an empty address or an inline script address
  PLACEHOLDER_COPY   lorem ipsum, TODO, TBD, [insert ...], "your text here", "$XX", "coming soon"
  FOCUS_REMOVED      outline removed with no replacement focus style in the same file
Warnings (only a prompt to ask whether anyone chose this): template habits found (purple gradient washes,
identical rounded cards with the same soft shadow, spaced all-caps eyebrow labels, fade-in-up on every section,
hover lift on every card, stock marketing phrases) with a risk rating of LOW (0-1), MEDIUM (2-3) or HIGH
(4 or more), and token drift (more raw colour values than --max-raw-colors outside token files).
Silence one line with a comment holding: design-qa: allow CODE (reason). A reason is required.
Reads files only, never runs them. Exit codes: 0 no blocking finding, 2 blocking finding, 3 bad input.
Standard library only; no network.
"""
import argparse
import re
import sys
import tempfile
from pathlib import Path

EXT = {".html", ".htm", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte"}
BLOCK = {
    "INERT_HANDLER": re.compile(r"""(?:on[A-Z]\w*|on[a-z]+|@\w+(?:\.\w+)*|v-on:\w+)\s*=\s*(?:\{\s*(?:\(\s*\)\s*=>\s*(?:\{\s*(?:console\.\w+\([^)]*\)\s*;?|alert\([^)]*\)\s*;?|//\s*TODO[^}]*)?\s*\}|undefined|null)|undefined|null)\s*\}|"\s*"|"\s*(?:console\.\w+\([^"]*\)|alert\([^"]*\))\s*")"""),
    "DEAD_LINK": re.compile(r"""<a\b[^>]*\bhref\s*=\s*["'](?:#|\s*|javascript:[^"']*)["']""", re.I),
    "PLACEHOLDER_COPY": re.compile(r"""lorem ipsum|\bTODO\b|\bTBD\b|\[\s*insert[^\]]*\]|your text here|\$XX\b|coming soon""", re.I),
}
OUTLINE_OFF = re.compile(r"outline\s*:\s*(?:none|0)\b|\boutline-none\b", re.I)
FOCUS_STYLE = re.compile(r":focus-visible|focus-visible:|focus:ring|focus:shadow|:focus\s*\{[^}]*(?:box-shadow|border|outline\s*:\s*[^n0])", re.I)
TRAITS = {
    "gradient_wash": re.compile(r"(?:from|via|to)-(?:purple|violet|indigo|fuchsia|pink)-\d+|linear-gradient\([^)]*(?:purple|violet|indigo|fuchsia|#8b5cf6|#a855f7)", re.I),
    "card_kit": re.compile(r"rounded-(?:xl|2xl|3xl)[^\"']*shadow-(?:md|lg|xl)|border-radius:\s*1[2-9]px[^;}]*;[^}]*box-shadow:[^;}]*rgba\(0,\s*0,\s*0,\s*0?\.1\)", re.I),
    "eyebrow_caps": re.compile(r"uppercase[^\"']*tracking-(?:wide|wider|widest)|text-transform:\s*uppercase[^}]*letter-spacing", re.I),
    "entrance_motion": re.compile(r"fade-in-up|data-aos=[\"']fade-up|initial=\{\{\s*opacity:\s*0,\s*y:", re.I),
    "hover_lift": re.compile(r"hover:-translate-y-\d|hover:scale-10[2-5]", re.I),
    "hero_cliche": re.compile(r"unlock the power|supercharge|revolutioni[sz]e|\bseamless(?:ly)?\b|elevate your|next-gen|all-in-one|\beffortless", re.I),
}
HEX = re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b")
ALLOW = re.compile(r"design-qa:\s*allow\s+(\w+)\s*\(([^)]+)\)")
SAMPLE = {
    "src/Send.tsx": "export const Send = () => (\n  <div className=\"rounded-2xl shadow-lg bg-gradient-to-r from-purple-500 to-indigo-500\">\n"
                    "    <h2>Unlock the power of billing</h2>\n    <button onClick={() => {}}>Send</button>\n"
                    "    <a href=\"#\">Learn more</a>\n    <p>Lorem ipsum dolor sit amet</p>\n  </div>\n);\n",
    "src/style.css": "button { outline: none; color: #123456; }\n",
}


def files(paths):
    for p in paths:
        p = Path(p)
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.suffix in EXT and not any(x in f.parts for x in ("node_modules", ".git", "dist", "build")):
                    yield f


def lint(paths, max_colors):
    blocking, warns, traits, colors = [], [], set(), set()
    for f in files(paths):
        text = f.read_text(encoding="utf-8", errors="replace")
        lines = text.splitlines()
        token_file = any(k in f.name.lower() for k in ("token", "theme", "colors"))
        allowed = {(i + 1, m.group(1)) for i, ln in enumerate(lines) for m in [ALLOW.search(ln)] if m}
        allowed |= {(n + 1, c) for n, c in allowed}  # a comment may sit on the line above

        def skip(i, code):
            return (i, code) in allowed

        for code, rx in BLOCK.items():
            for i, ln in enumerate(lines, 1):
                if rx.search(ln) and not skip(i, code):
                    blocking.append(f"{f}:{i} {code}: {ln.strip()[:80]}")
        if OUTLINE_OFF.search(text) and not FOCUS_STYLE.search(text):
            i = next(i for i, ln in enumerate(lines, 1) if OUTLINE_OFF.search(ln))
            if not skip(i, "FOCUS_REMOVED"):
                blocking.append(f"{f}:{i} FOCUS_REMOVED: outline removed and no replacement focus style in this file")
        for key, rx in TRAITS.items():
            if rx.search(text):
                traits.add(key)
        if not token_file:
            colors |= {c.lower() for c in HEX.findall(text)}
    if len(colors) > max_colors:
        warns.append(f"TOKEN_DRIFT: {len(colors)} distinct raw colours outside token files (limit {max_colors}); use the tokens")
    n = len(traits)
    risk = "LOW" if n <= 1 else "MEDIUM" if n <= 3 else "HIGH"
    return blocking, warns, sorted(traits), risk


def main():
    ap = argparse.ArgumentParser(description="Unfinished-work scan for interface source.")
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--max-raw-colors", type=int, default=12)
    ap.add_argument("--sample", action="store_true", help="scan a small built-in project in a temporary folder")
    a = ap.parse_args()
    if a.sample:
        tmp = tempfile.TemporaryDirectory()
        for rel, body in SAMPLE.items():
            f = Path(tmp.name) / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(body, encoding="utf-8")
        paths = [tmp.name]
    elif a.paths and all(Path(p).exists() for p in a.paths):
        paths = a.paths
    else:
        print("error: give existing paths or --sample", file=sys.stderr)
        return 3
    blocking, warns, traits, risk = lint(paths, a.max_raw_colors)
    for b in blocking:
        print("BLOCKING ", b)
    for w in warns:
        print("warning  ", w)
    print(f"template habits found: {', '.join(traits) or 'none'}; generic risk {risk}")
    if risk != "LOW":
        print("  compare with the brief: if it asks for this look, record that; if not, replace one habit with a choice specific to the subject")
    print(f"{len(blocking)} blocking finding(s)")
    return 2 if blocking else 0


if __name__ == "__main__":
    sys.exit(main())
