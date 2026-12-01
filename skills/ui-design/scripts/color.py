#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Measure colors instead of describing them: OKLCH lightness, chroma and hue for each color,
and the WCAG contrast of every pair. Hue tells you a tint that drifted (a blue whose wash reads
violet); contrast tells you a border, a text color or a chart pair that is too faint.

    python -I color.py "#1f2de6" "#eceefe" "#ffffff"
    python -I color.py --pairs "#1f2de6/#eaf0ff" "#ffffff/#3d5cff" --min 4.5
    python -I color.py --base "#1f2de6" "#eaf0ff" "#c7d0ff" --max-drift 8

Standard library only. Hex in, numbers out; nothing is fetched or written. With --min, the exit
status is 1 when any measured pair is below that contrast ratio. With --base, each color's hue
is compared with the base color's hue and flagged when it drifts by more than --max-drift degrees
(default 8).
"""
import argparse
import math
import sys


def _channel(c: float) -> float:
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _rgb(hex_: str):
    h = hex_.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    if len(h) != 6:
        raise ValueError(f"not a hex color: {hex_}")
    return tuple(_channel(int(h[i:i + 2], 16)) for i in (0, 2, 4))


def oklch(hex_: str):
    r, g, b = _rgb(hex_)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    lightness = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return lightness, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360


def contrast(fg: str, bg: str) -> float:
    def lum(x: str) -> float:
        r, g, b = _rgb(x)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    hi, lo = sorted((lum(fg), lum(bg)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def hue_gap(a: float, b: float) -> float:
    d = abs(a - b) % 360
    return min(d, 360 - d)


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("colors", nargs="*", help="hex colors: each gets OKLCH, and every pair gets a contrast")
    p.add_argument("--pairs", nargs="*", default=[], help="fg/bg pairs to measure on their own")
    p.add_argument("--min", type=float, help="fail (exit 1) when any pair is below this contrast ratio")
    p.add_argument("--base", help="a base color; flag any listed color whose hue drifts from it")
    p.add_argument("--max-drift", type=float, default=8.0, help="allowed hue drift in degrees (default 8)")
    a = p.parse_args()
    failed = False
    for c in a.colors:
        lightness, chroma, hue = oklch(c)
        shown = f"{hue:5.1f}" if chroma >= 0.008 else "  -  "  # below this chroma a hue is invisible
        print(f"{c:>9}  L {lightness:.3f}  C {chroma:.3f}  hue {shown}")
    if a.base:
        _, bc, bh = oklch(a.base)
        for c in a.colors:
            _, cc, ch = oklch(c)
            if cc >= 0.008 and bc >= 0.008 and hue_gap(ch, bh) > a.max_drift:
                print(f"{c}: hue {ch:.1f} drifts {hue_gap(ch, bh):.1f} degrees from {a.base} ({bh:.1f})")
                failed = True
    pairs = [(x, y) for i, x in enumerate(a.colors) for y in a.colors[i + 1:]]
    pairs += [tuple(s.split("/")) for s in a.pairs]
    for fg, bg in pairs:
        ratio = contrast(fg, bg)
        flag = ""
        if a.min is not None and ratio < a.min:
            flag = f"  below {a.min}:1"
            failed = True
        print(f"{fg} on {bg}: {ratio:.2f}:1{flag}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
