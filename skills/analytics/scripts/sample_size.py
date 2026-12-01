#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Sample size for comparing two conversion rates (a two-variant test).

    python -I sample_size.py --baseline 0.12 --mde 0.02 [--mde-type absolute|relative]
                             [--alpha 0.05] [--power 0.8] [--daily-traffic N] [--split 0.5]
    python -I sample_size.py --sample

baseline    current rate, between 0 and 1 (for example 0.12 for 12%)
mde         smallest change worth acting on: absolute points (0.02 = two points) or relative uplift
            (0.15 = 15% better), per --mde-type (default relative)
alpha       false-positive rate for a two-sided test (default 0.05)
power       chance of detecting a true effect of at least the MDE (default 0.8)
Uses the normal approximation for two proportions with a pooled variance. Prints the sample per
variant, the total, and, with --daily-traffic (eligible users per day, all variants together),
the days needed, rounded up to whole weeks for the planned run. It also shows how the sample
grows when the MDE is halved (about four times). The result assumes one primary metric, fixed
horizon analysis and no peeking; for other designs use a statistician. Standard library only.
"""
import argparse
import math
import sys
from statistics import NormalDist


def per_group(p1, p2, alpha, power):
    z = NormalDist().inv_cdf
    za, zb = z(1 - alpha / 2), z(power)
    pbar = (p1 + p2) / 2
    return math.ceil(2 * pbar * (1 - pbar) * (za + zb) ** 2 / (p1 - p2) ** 2)


def target(base, mde, kind):
    return base + mde if kind == "absolute" else base * (1 + mde)


def main():
    ap = argparse.ArgumentParser(description="Sample size for a two-variant rate test.")
    ap.add_argument("--baseline", type=float)
    ap.add_argument("--mde", type=float)
    ap.add_argument("--mde-type", choices=["absolute", "relative"], default="relative")
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--power", type=float, default=0.8)
    ap.add_argument("--daily-traffic", type=int, default=0)
    ap.add_argument("--sample", action="store_true", help="baseline 0.12, absolute MDE 0.02, 4000 users a day")
    a = ap.parse_args()
    if a.sample:
        a.baseline, a.mde, a.mde_type, a.daily_traffic = 0.12, 0.02, "absolute", 4000
    if a.baseline is None or a.mde is None:
        ap.error("give --baseline and --mde, or --sample")
    try:
        if not 0 < a.baseline < 1:
            raise ValueError("baseline must be between 0 and 1")
        if a.mde <= 0:
            raise ValueError("mde must be positive")
        if not (0 < a.alpha < 1 and 0 < a.power < 1):
            raise ValueError("alpha and power must be between 0 and 1")
        t = target(a.baseline, a.mde, a.mde_type)
        if not 0 < t < 1:
            raise ValueError("baseline plus the MDE falls outside 0-1")
        n = per_group(a.baseline, t, a.alpha, a.power)
        n_half = per_group(a.baseline, target(a.baseline, a.mde / 2, a.mde_type), a.alpha, a.power)
    except ValueError as e:
        print("error:", e, file=sys.stderr)
        return 2
    print(f"baseline {a.baseline:.4f}, target {t:.4f} ({a.mde_type} MDE {a.mde:g}), alpha {a.alpha}, power {a.power}")
    print(f"per variant: {n}")
    print(f"total (two variants): {2 * n}")
    print(f"if the MDE were halved: {n_half} per variant ({n_half / n:.1f} times as many)")
    if a.daily_traffic > 0:
        days = math.ceil(2 * n / a.daily_traffic)
        print(f"days at {a.daily_traffic} eligible users per day: {days}; plan {math.ceil(days / 7)} whole week(s) to cover weekday patterns")
    return 0


if __name__ == "__main__":
    sys.exit(main())
