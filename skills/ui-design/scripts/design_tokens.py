#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Generate a starter set of design tokens from one brand colour.

    python -I design_tokens.py BRAND_HEX [--style modern|classic|playful] [--format json|css|scss|summary]
    python -I design_tokens.py --sample

Produces: a ten-step ramp for the brand colour (50 to 900, step 500 is the brand colour), a neutral
ramp tinted with the brand hue, four status colours with an accessible text colour, a type scale
(base 16 px, ratio 1.25), a spacing scale on a 4 px half-step and 8 px grid, radii and shadows per
style, motion durations, breakpoints and layers. Every colour step also reports the better of white
or near-black text and its contrast ratio, with a flag when neither reaches 4.5:1. Names follow
category-property-variant. These are a starting point to review with a designer, not a finished
system: check the ramp by eye and on real screens. Standard library only; no network.
"""
import argparse
import colorsys
import json
import sys

STEPS = {50: 0.92, 100: 0.82, 200: 0.64, 300: 0.46, 400: 0.24, 500: 0.0, 600: -0.14, 700: -0.30, 800: -0.46, 900: -0.62}
STYLE = {
    "modern": {"radius": {"none": 0, "sm": 4, "md": 8, "lg": 12, "xl": 16, "full": 9999}, "shadow_alpha": 0.10, "font": "system-ui, sans-serif"},
    "classic": {"radius": {"none": 0, "sm": 2, "md": 4, "lg": 6, "xl": 8, "full": 9999}, "shadow_alpha": 0.14, "font": "Georgia, serif"},
    "playful": {"radius": {"none": 0, "sm": 8, "md": 12, "lg": 20, "xl": 28, "full": 9999}, "shadow_alpha": 0.12, "font": "system-ui, sans-serif"},
}
STATUS = {"success": "#16a34a", "warning": "#d97706", "danger": "#dc2626", "info": "#2563eb"}


def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"not a colour: {h}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in rgb)


def mix(rgb, amount):
    """Positive amount mixes toward white, negative toward black."""
    t = (255, 255, 255) if amount >= 0 else (0, 0, 0)
    a = abs(amount)
    return tuple(c + (x - c) * a for c, x in zip(rgb, t))


def lum(rgb):
    def f(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (f(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def text_on(rgb):
    white, dark = (255, 255, 255), (17, 24, 39)
    rw, rd = ratio(rgb, white), ratio(rgb, dark)
    best, r = ("#ffffff", rw) if rw >= rd else ("#111827", rd)
    return {"text": best, "contrast": round(r, 2), "passes_aa": r >= 4.5}


def ramp(base):
    return {str(k): {"value": to_hex(mix(base, v)), **text_on(mix(base, v))} for k, v in STEPS.items()}


def build(brand, style):
    base = hex_to_rgb(brand)
    h, _, _ = colorsys.rgb_to_hls(*(c / 255 for c in base))
    neutral = {str(k): to_hex(tuple(c * 255 for c in colorsys.hls_to_rgb(h, l, 0.06)))
               for k, l in zip(STEPS, (0.97, 0.94, 0.88, 0.78, 0.62, 0.48, 0.38, 0.28, 0.18, 0.10))}
    st = STYLE[style]
    scale = {n: round(16 * 1.25 ** e) for n, e in zip(("xs", "sm", "base", "lg", "xl", "2xl", "3xl", "4xl", "5xl"), range(-2, 7))}
    sp = {str(i): i * 4 for i in (0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 40, 48, 64)}
    a = st["shadow_alpha"]
    return {
        "meta": {"version": "0.1.0", "style": style, "brand": brand},
        "color": {"brand": ramp(base), "neutral": neutral, "status": {k: {"value": v, **text_on(hex_to_rgb(v))} for k, v in STATUS.items()}},
        "type": {"family": st["font"], "size_px": scale, "weight": {"regular": 400, "medium": 500, "bold": 700}, "line_height": {"tight": 1.2, "normal": 1.5, "relaxed": 1.7}},
        "space_px": sp,
        "radius_px": st["radius"],
        "shadow": {"sm": f"0 1px 2px rgba(0,0,0,{a})", "md": f"0 4px 8px rgba(0,0,0,{a})", "lg": f"0 12px 24px rgba(0,0,0,{a + 0.04:.2f})"},
        "motion": {"fast_ms": 120, "base_ms": 200, "slow_ms": 320, "ease": "cubic-bezier(0.2, 0, 0, 1)"},
        "breakpoint_px": {"sm": 480, "md": 768, "lg": 1024, "xl": 1280},
        "layer": {"base": 0, "sticky": 100, "overlay": 200, "modal": 300, "toast": 400},
    }


def flat(d, prefix=""):
    for k, v in d.items():
        key = f"{prefix}-{k}" if prefix else str(k)
        if isinstance(v, dict) and "value" not in v:
            yield from flat(v, key)
        elif isinstance(v, dict):
            yield key, v["value"]
        else:
            yield key, v


def main():
    ap = argparse.ArgumentParser(description="Starter design tokens from a brand colour.")
    ap.add_argument("brand", nargs="?", help="brand colour as hex, for example #0066cc")
    ap.add_argument("--style", choices=list(STYLE), default="modern")
    ap.add_argument("--format", choices=["json", "css", "scss", "summary"], default="summary")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    if a.sample:
        a.brand = "#0066cc"
    if not a.brand:
        ap.error("give a brand colour or --sample")
    try:
        t = build(a.brand, a.style)
    except ValueError as e:
        print("error:", e, file=sys.stderr)
        return 2
    if a.format == "json":
        print(json.dumps(t, indent=2))
    elif a.format in ("css", "scss"):
        pre = "--" if a.format == "css" else "$"
        body = "\n".join(f"  {pre}{k.replace('_', '-')}: {v}{'px' if k.split('-')[0] in ('space_px', 'radius_px', 'breakpoint_px') or '-size_px' in k else ''};" if a.format == "css"
                         else f"{pre}{k.replace('_', '-')}: {v};" for k, v in flat(t))
        print(":root {\n" + body + "\n}" if a.format == "css" else body)
    else:
        print(f"style {a.style}, brand {a.brand}")
        print("brand ramp (step: value, text on it, contrast):")
        for k, v in t["color"]["brand"].items():
            print(f"  {k}: {v['value']} text {v['text']} {v['contrast']}:1 {'ok' if v['passes_aa'] else 'BELOW 4.5:1'}")
        print("status:", ", ".join(f"{k} {v['value']} ({v['contrast']}:1)" for k, v in t["color"]["status"].items()))
        print("type sizes (px):", ", ".join(f"{k} {v}" for k, v in t["type"]["size_px"].items()))
        print("radius (px):", ", ".join(f"{k} {v}" for k, v in t["radius_px"].items()))
        print("Use --format css, scss or json for the full set.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
