# Scripts

Purpose: document the colour measurement helper. It is standard-library Python 3.9+, uses no network, writes nothing and runs with `python -I scripts/color.py --help`. Adapted from an MIT-licensed project; see NOTICE.md.

Use it when: you check contrast of a text, border or chart pair, check that a tint or dark-mode variant kept its base hue, or compare candidate palettes before taking one into the kit.

## color.py

```
python -I scripts/color.py "#1f2de6" "#eceefe" "#ffffff"
python -I scripts/color.py --pairs "#1f2de6/#eaf0ff" "#ffffff/#3d5cff" --min 4.5
python -I scripts/color.py --base "#1f2de6" "#eaf0ff" "#c7d0ff" --max-drift 8
```

- **Each color** prints OKLCH lightness, chroma and hue (hue shows as a dash below a chroma where it is invisible); **every pair** of listed colors prints its WCAG contrast ratio. `--pairs` measures foreground and background pairs on their own.
- **`--min RATIO`** makes the exit status 1 when any measured pair is below that ratio, so a kit test can call it: 4.5 for body text, 3 for large text, icons, control boundaries and focus rings.
- **`--base COLOR`** compares each listed color's hue with the base and flags drift beyond `--max-drift` degrees (default 8). The method asks for the hue of every wash, tint and dark-mode variant of the accent, not only the accent, because one more than about 8 degrees off its base reads as a different color.
- **Color-blind viewers:** before saturating a state color, compare the lightness values (L) of the pair; a pair separated only by hue loses its difference under red-green color blindness while lightness carries it.
- **Dark neutrals, palettes from catalogs and brand colors** are candidates until measured; record the chosen values and their measurements in the kit README.

## How you can tell it worked

- `python -I scripts/color.py --help` prints usage and exits 0.
- `python -I scripts/color.py --pairs "#777777/#ffffff" --min 4.5` exits 1 and prints 4.48:1; a black-on-white pair exits 0 with 21.00:1.
- A tint with the wrong hue is named by `--base` with its drift in degrees.
