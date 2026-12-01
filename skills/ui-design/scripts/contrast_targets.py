#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Measure text contrast and touch or pointer target size against stated minimums.

    python -I contrast_targets.py contrast FG BG [--large]
    python -I contrast_targets.py target WIDTH HEIGHT [--min 24]
    python -I contrast_targets.py batch CHECKS.json
    python -I contrast_targets.py --sample

contrast  ratio of two hex colours; needs 4.5:1 for normal text, 3:1 for large text (at least 24 px, or
          18.66 px and bold) and 3:1 for the parts of controls and graphics that carry meaning
target    pass when both sides reach --min CSS pixels: 24 is the web accessibility minimum, 44 is the
          common comfortable touch size; pick 44 for touch-first screens
batch     JSON {"checks": [{"type": "contrast", "name": "...", "fg": "#...", "bg": "#...", "large": false},
          {"type": "target", "name": "...", "w": 32, "h": 32, "min": 44}]}; score starts at 100 and loses
          10 per failure (a convention: 90-100 ship, 70-80 fix first, under 70 rework)
Contrast is computed from the two colours alone: text over images, gradients or translucent layers needs
a manual check of the busiest area. Exit codes: 0 all pass, 2 a failure, 3 bad input.
Standard library only; no network.
"""
import argparse
import json
import sys

SAMPLE = {"checks": [
    {"type": "contrast", "name": "caption on card", "fg": "#8e8e93", "bg": "#ffffff"},
    {"type": "contrast", "name": "body on page", "fg": "#1c1c1e", "bg": "#ffffff"},
    {"type": "contrast", "name": "large heading", "fg": "#767676", "bg": "#ffffff", "large": True},
    {"type": "target", "name": "close button", "w": 32, "h": 32, "min": 44},
    {"type": "target", "name": "primary action", "w": 343, "h": 50, "min": 44}]}


def rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"not a hex colour: {h}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (f(v) for v in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg, bg):
    hi, lo = sorted((lum(rgb(fg)), lum(rgb(bg))), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def check_contrast(fg, bg, large=False):
    r = ratio(fg, bg)
    need = 3.0 if large else 4.5
    return r, need, r >= need


def check_target(w, h, mn):
    return w >= mn and h >= mn


def main():
    ap = argparse.ArgumentParser(description="Contrast and target size checks.")
    sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("contrast")
    c.add_argument("fg")
    c.add_argument("bg")
    c.add_argument("--large", action="store_true")
    t = sub.add_parser("target")
    t.add_argument("width", type=float)
    t.add_argument("height", type=float)
    t.add_argument("--min", type=float, default=24)
    b = sub.add_parser("batch")
    b.add_argument("file")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    try:
        if a.sample or a.cmd == "batch":
            data = SAMPLE if a.sample else json.load(open(a.file, encoding="utf-8"))
            score, bad = 100, []
            for ck in data["checks"]:
                nm = ck.get("name", "element")
                if ck["type"] == "contrast":
                    r, need, ok = check_contrast(ck["fg"], ck["bg"], ck.get("large", False))
                    print(f"{'pass' if ok else 'FAIL'}  contrast {r:.2f}:1 (needs {need:g}) {nm}")
                else:
                    ok = check_target(ck["w"], ck["h"], ck.get("min", 24))
                    print(f"{'pass' if ok else 'FAIL'}  target {ck['w']:g}x{ck['h']:g} (needs {ck.get('min', 24):g}) {nm}")
                if not ok:
                    score -= 10
                    bad.append(nm)
            print(f"score {max(score, 0)}/100" + (f"; fix: {', '.join(bad)}" if bad else ""))
            return 2 if bad else 0
        if a.cmd == "contrast":
            r, need, ok = check_contrast(a.fg, a.bg, a.large)
            print(f"contrast {r:.2f}:1, needs {need:g}:1 -> {'pass' if ok else 'FAIL'}")
            return 0 if ok else 2
        if a.cmd == "target":
            ok = check_target(a.width, a.height, a.min)
            print(f"target {a.width:g}x{a.height:g}, needs {a.min:g}x{a.min:g} -> {'pass' if ok else 'FAIL'}"
                  + ("" if ok else "; keep the glyph, enlarge the hit area with padding"))
            return 0 if ok else 2
        ap.error("choose contrast, target, batch or --sample")
    except (OSError, ValueError, KeyError) as e:
        print("error:", repr(e), file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
