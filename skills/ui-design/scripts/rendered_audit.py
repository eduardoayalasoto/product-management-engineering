#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Audit a measured snapshot of a rendered screen against accessibility minimums.

    python -I rendered_audit.py SNAPSHOT.json [--waivers WAIVERS.csv]
    python -I rendered_audit.py --sample

Snapshot (JSON you export from the browser's developer tools or a test script):
  {"viewport_width": 320, "page_scrolls_x": false,
   "elements": [{"id": "btn.save", "text": "Save", "fg": "#767676", "bg_layers": ["#ffffff", "rgba(0,0,0,0.06)"],
                 "opacity": 1, "font_px": 16, "bold": false, "w": 80, "h": 32, "x": 10, "y": 10,
                 "name": "Save", "disabled": false, "interactive": true, "inline_in_text": false,
                 "focus_indicator": true | false | null, "focus_hidden": false, "over_image": false}]}
Blocking checks (each tied to one rule): TEXT_CONTRAST (4.5:1, or 3:1 for text of 24 px or 18.66 px bold),
NO_FOCUS_INDICATOR, FOCUS_OBSCURED, REFLOW_SCROLL (horizontal scroll at 320 px or narrower),
NO_ACCESSIBLE_NAME, TARGET_TOO_SMALL (under 24 x 24 px, unless a 24 px circle around its centre touches no
other target, or the target sits in running text or is disabled). Not blocking: CONTRAST_UNVERIFIED (text over
an image), FOCUS_UNVERIFIED (focus_indicator null), PAGE_SCROLLS_X at wider widths.
Contrast composites translucent layers and opacity over white, so a token that passes on white but fails inside
a tinted card is caught. Waivers CSV: id,code,reason; a waiver without a reason is rejected. This does not
replace a screen-reader pass or a human check of meaning. Exit codes: 0 no blocker, 2 blocker, 3 bad input.
Standard library only; no network.
"""
import argparse
import csv
import json
import math
import re
import sys

SAMPLE = {"viewport_width": 320, "page_scrolls_x": True, "elements": [
    {"id": "p.caption", "text": "Updated today", "fg": "#8e8e93", "bg_layers": ["#ffffff"], "opacity": 1, "font_px": 13, "w": 90, "h": 16, "x": 10, "y": 200, "interactive": False},
    {"id": "p.in-card", "text": "Total", "fg": "#6b7280", "bg_layers": ["#f3f4f6", "rgba(17,24,39,0.06)"], "opacity": 1, "font_px": 16, "w": 60, "h": 20, "x": 10, "y": 240, "interactive": False},
    {"id": "btn.close", "text": "x", "fg": "#111827", "bg_layers": ["#ffffff"], "opacity": 1, "font_px": 16, "w": 20, "h": 20, "x": 280, "y": 10, "name": "", "interactive": True, "focus_indicator": False},
    {"id": "btn.more", "text": "...", "fg": "#111827", "bg_layers": ["#ffffff"], "opacity": 1, "font_px": 16, "w": 22, "h": 22, "x": 262, "y": 10, "name": "More", "interactive": True, "focus_indicator": None},
    {"id": "btn.save", "text": "Save", "fg": "#ffffff", "bg_layers": ["#0066cc"], "opacity": 1, "font_px": 16, "w": 120, "h": 44, "x": 10, "y": 300, "name": "Save", "interactive": True, "focus_indicator": True},
]}


def parse(c):
    c = c.strip().lower()
    m = re.match(r"rgba?\(\s*(\d+)\D+(\d+)\D+(\d+)(?:\D+([\d.]+))?\s*\)", c)
    if m:
        return tuple(int(m.group(i)) for i in (1, 2, 3)), float(m.group(4) or 1)
    h = c.lstrip("#")
    if len(h) == 3:
        h = "".join(x * 2 for x in h)
    if not re.fullmatch(r"[0-9a-f]{6}", h):
        raise ValueError(f"unreadable colour: {c}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)), 1.0


def over(fg, a, bg):
    return tuple(a * f + (1 - a) * b for f, b in zip(fg, bg))


def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (f(v) for v in c)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(el):
    bg = (255, 255, 255)
    for layer in el.get("bg_layers", []):
        rgb, a = parse(layer)
        bg = over(rgb, a, bg)
    fg, fa = parse(el["fg"])
    op = float(el.get("opacity", 1))
    fg = over(fg, fa * op, bg)
    hi, lo = sorted((lum(fg), lum(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def large(el):
    px = float(el.get("font_px", 16))
    return px >= 24 or (el.get("bold") and px >= 18.66)


def main():
    ap = argparse.ArgumentParser(description="Rendered-screen accessibility audit from a snapshot.")
    ap.add_argument("snapshot", nargs="?")
    ap.add_argument("--waivers")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    try:
        snap = SAMPLE if a.sample else json.load(open(a.snapshot, encoding="utf-8"))
        waive = {}
        if a.waivers:
            for r in csv.DictReader(open(a.waivers, encoding="utf-8", newline="")):
                if not (r.get("reason") or "").strip():
                    raise ValueError(f"waiver for {r.get('id')} / {r.get('code')} has no reason")
                waive[(r["id"], r["code"])] = r["reason"]
        els = snap["elements"]
        block, soft = [], []

        def add(lst, el, code, msg):
            if (el["id"], code) in waive:
                soft.append(f"waived {el['id']} {code}: {waive[(el['id'], code)]}")
            else:
                lst.append(f"{el['id']} {code}: {msg}")

        for el in els:
            if el.get("text", "").strip() and not el.get("disabled"):
                if el.get("over_image"):
                    add(soft, el, "CONTRAST_UNVERIFIED", "text over an image or gradient: check the lightest point by hand")
                else:
                    r, need = contrast(el), 3.0 if large(el) else 4.5
                    if r < need:
                        add(block, el, "TEXT_CONTRAST", f"{r:.2f}:1 on the composited background, needs {need:g}:1")
            if el.get("interactive"):
                if not (el.get("name") or "").strip():
                    add(block, el, "NO_ACCESSIBLE_NAME", "control has no name a screen reader can announce")
                fi = el.get("focus_indicator", None)
                if fi is False:
                    add(block, el, "NO_FOCUS_INDICATOR", "no visible change when focused")
                elif fi is None:
                    add(soft, el, "FOCUS_UNVERIFIED", "focus not measured with a real keyboard pass")
                if el.get("focus_hidden"):
                    add(block, el, "FOCUS_OBSCURED", "focused control entirely hidden by other content")
                if (el["w"] < 24 or el["h"] < 24) and not el.get("disabled") and not el.get("inline_in_text"):
                    cx, cy = el["x"] + el["w"] / 2, el["y"] + el["h"] / 2
                    near = [o for o in els if o is not el and o.get("interactive") and
                            math.hypot(o["x"] + o["w"] / 2 - cx, o["y"] + o["h"] / 2 - cy) < 24 + max(0, (max(o["w"], o["h"]) - 24) / 2)]
                    if near:
                        add(block, el, "TARGET_TOO_SMALL", f"{el['w']:g}x{el['h']:g} px and another target within 24 px")
                    else:
                        soft.append(f"{el['id']} TARGET_SMALL_OK: {el['w']:g}x{el['h']:g} px passes by spacing; consider a larger hit area")
        if snap.get("page_scrolls_x"):
            code = "REFLOW_SCROLL" if snap.get("viewport_width", 1280) <= 320 else "PAGE_SCROLLS_X"
            pseudo = {"id": "page"}
            add(block if code == "REFLOW_SCROLL" else soft, pseudo, code, f"horizontal scroll at {snap.get('viewport_width')} px")
    except (OSError, ValueError, KeyError, TypeError) as e:
        print("error:", repr(e), file=sys.stderr)
        return 3
    for b in block:
        print("BLOCKING ", b)
    for s in soft:
        print("note     ", s)
    print(f"{len(els)} elements, {len(block)} blocking finding(s)")
    return 2 if block else 0


if __name__ == "__main__":
    sys.exit(main())
