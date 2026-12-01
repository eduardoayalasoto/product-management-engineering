#!/usr/bin/env python3
"""Velocity analysis and probabilistic forecast for a Scrum team.

Adapted from an MIT-licensed project; see NOTICE.md.

Reads sprint history (JSON), then reports rolling averages, volatility
(coefficient of variation), linear trend, outliers, commitment accuracy and a
Monte Carlo forecast over the next N sprints. Confidence "X%" means X% of the
simulated futures deliver at least that many points. With --target it also
returns the probability of reaching a given total.

Standard library only, no network. A fixed seed keeps runs repeatable.

Usage:
  python -I velocity_analyzer.py sprint_data.json [--format text|json]
         [--sprints-ahead 6] [--target 100] [--method normal|bootstrap]
         [--iterations 10000] [--seed 7]
Input: {"sprints": [{"sprint_number": 1, "planned_points": 23,
        "completed_points": 18, "added_points": 3, "removed_points": 2}, ...]}
"""
import argparse
import json
import math
import random
import statistics
import sys

CONFIDENCE_LEVELS = (0.50, 0.70, 0.85, 0.95)
MIN_SPRINTS = 3
LOOKBACK = 8


def pearson(xs, ys):
    """Correlation without statistics.correlation (needs Python 3.10)."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs))
    sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    if sx == 0 or sy == 0:
        return 0.0
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy)


def load_sprints(data):
    rows = []
    for r in data.get("sprints", []):
        planned = r.get("planned_points", 0) or 0
        done = r.get("completed_points", 0) or 0
        rows.append({
            "n": r.get("sprint_number", len(rows) + 1),
            "planned": planned,
            "done": done,
            "scope_change": (abs(r.get("added_points", 0) or 0)
                             + abs(r.get("removed_points", 0) or 0)),
        })
    rows.sort(key=lambda r: r["n"])
    return rows


def rolling(vel, window):
    out = []
    for i in range(len(vel)):
        w = vel[max(0, i - window + 1): i + 1]
        out.append(round(sum(w) / len(w), 2) if len(w) >= min(3, window) else None)
    return out


def volatility(vel):
    mean = statistics.mean(vel)
    sd = statistics.stdev(vel) if len(vel) > 1 else 0.0
    cv = sd / mean if mean else 0.0
    level = ("low" if cv <= 0.15 else "moderate" if cv <= 0.25
             else "high" if cv <= 0.40 else "very_high")
    return {"mean": round(mean, 2), "std_dev": round(sd, 2),
            "cv": round(cv, 3), "level": level}


def trend(vel):
    recent = vel[-6:]
    n = len(recent)
    xs = list(range(n))
    mx, my = sum(xs) / n, sum(recent) / n
    den = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, recent)) / den if den else 0.0
    rel = slope / my if my else 0.0
    if rel > 0.15:
        label = "strong_improvement"
    elif rel > 0.08:
        label = "improvement"
    elif rel > -0.05:
        label = "stable"
    elif rel > -0.08:
        label = "slight_decline"
    elif rel > -0.15:
        label = "decline"
    else:
        label = "strong_decline"
    return {"trend": label, "slope_per_sprint": round(slope, 2),
            "relative_slope": round(rel, 3),
            "confidence": round(abs(pearson(xs, recent)), 2), "sprints_used": n}


def outliers(rows):
    vel = [r["done"] for r in rows]
    mean, sd = statistics.mean(vel), statistics.stdev(vel)
    found = []
    if sd == 0:
        return found
    for r in rows:
        z = abs(r["done"] - mean) / sd
        if z >= 2.0:
            found.append({"sprint": r["n"], "velocity": r["done"],
                          "z_score": round(z, 2),
                          "kind": "extreme_outlier" if z >= 3.0 else "outlier",
                          "deviation_pct": round((r["done"] - mean) / mean * 100, 1)})
    return found


def forecast(vel, ahead, iterations, method, target, seed):
    rng = random.Random(seed)
    recent = vel[-LOOKBACK:]
    mean = statistics.mean(recent)
    sd = statistics.stdev(recent) if len(recent) > 1 else 0.0
    totals = []
    for _ in range(iterations):
        if method == "bootstrap":
            total = sum(rng.choice(recent) for _ in range(ahead))
        else:
            total = sum(max(0.0, rng.gauss(mean, sd)) for _ in range(ahead))
        totals.append(total)
    totals.sort()
    bands = {}
    for c in CONFIDENCE_LEVELS:
        idx = min(int(round((1 - c) * iterations)), iterations - 1)
        bands["%d%%" % int(c * 100)] = round(totals[idx], 1)
    result = {"method": method, "sprints_ahead": ahead, "sprints_used": len(recent),
              "mean_per_sprint": round(mean, 2), "expected_total": round(mean * ahead, 1),
              "at_least": bands, "iterations": iterations, "seed": seed}
    if target is not None:
        hit = sum(1 for t in totals if t >= target) / iterations
        risk = ("low" if hit > 0.85 else "moderate" if hit >= 0.70
                else "high" if hit >= 0.50 else "very_high")
        result["target"] = {"points": target, "probability": round(hit, 3), "risk": risk}
    return result


def analyze(data, ahead, iterations, method, target, seed):
    rows = load_sprints(data)
    if len(rows) < MIN_SPRINTS:
        raise ValueError("Velocity analysis needs at least %d sprints; got %d. "
                         "Provide more sprint data." % (MIN_SPRINTS, len(rows)))
    vel = [r["done"] for r in rows]
    ratios = [r["done"] / r["planned"] for r in rows if r["planned"]]
    scope = [r["scope_change"] / r["planned"] for r in rows if r["planned"]]
    out = {
        "sprints": len(rows),
        "velocity": {"mean": round(statistics.mean(vel), 2),
                     "median": statistics.median(vel), "min": min(vel),
                     "max": max(vel), "total": sum(vel)},
        "rolling_average": {"3": rolling(vel, 3), "5": rolling(vel, 5)},
        "volatility": volatility(vel),
        "trend": trend(vel),
        "commitment": {"avg_accuracy": round(statistics.mean(ratios), 3) if ratios else None,
                       "below_100": sum(1 for x in ratios if x < 1.0),
                       "above_100": sum(1 for x in ratios if x > 1.0)},
        "scope_change_avg": round(statistics.mean(scope), 3) if scope else None,
        "outliers": outliers(rows),
        "forecast": forecast(vel, ahead, iterations, method, target, seed),
        "notes": [],
    }
    if len(rows) < 6:
        out["notes"].append("Fewer than 6 sprints: read the bands as wide, not exact.")
    v = out["volatility"]["level"]
    if v in ("high", "very_high"):
        out["notes"].append("Volatility is %s: give stakeholders ranges, review sizing "
                            "and the definition of done." % v)
    if out["trend"]["trend"] in ("decline", "strong_decline"):
        out["notes"].append("Velocity is declining: check impediments, capacity and item size.")
    acc = out["commitment"]["avg_accuracy"]
    if acc is not None and acc < 0.8:
        out["notes"].append("Average commitment accuracy is under 80 percent: plan smaller.")
    if acc is not None and acc > 1.2:
        out["notes"].append("Completed exceeds planned by 20 percent or more: sizing is loose.")
    out["notes"].append("Use the 70% band, not the best sprint, as the commitment ceiling "
                        "when planning several sprints ahead.")
    return out


def text_report(a):
    L = ["VELOCITY ANALYSIS", "=" * 40]
    v = a["velocity"]
    L.append("Sprints analysed: %d" % a["sprints"])
    L.append("Velocity: mean %.1f, median %s, range %s-%s" % (v["mean"], v["median"], v["min"], v["max"]))
    vo = a["volatility"]
    L.append("Volatility: %s (CV %.1f%%, sd %.1f)" % (vo["level"], vo["cv"] * 100, vo["std_dev"]))
    t = a["trend"]
    L.append("Trend: %s (%+.1f points/sprint, confidence %.2f)" % (t["trend"], t["slope_per_sprint"], t["confidence"]))
    c = a["commitment"]
    if c["avg_accuracy"] is not None:
        L.append("Commitment accuracy: %.1f%% avg (%d sprints under, %d over)" % (
            c["avg_accuracy"] * 100, c["below_100"], c["above_100"]))
    f = a["forecast"]
    L.append("")
    L.append("FORECAST, next %d sprints (%s, %d sprints of history)" % (f["sprints_ahead"], f["method"], f["sprints_used"]))
    L.append("Expected total: %.0f points" % f["expected_total"])
    for k, val in f["at_least"].items():
        L.append("  %s confident of at least %.0f points" % (k, val))
    if "target" in f:
        tg = f["target"]
        L.append("Probability of reaching %s points: %.0f%% (%s risk)" % (tg["points"], tg["probability"] * 100, tg["risk"]))
    if a["outliers"]:
        L.append("")
        L.append("OUTLIERS")
        for o in a["outliers"]:
            L.append("  Sprint %s: %s points (%+.1f%%, %s)" % (o["sprint"], o["velocity"], o["deviation_pct"], o["kind"]))
    L.append("")
    L.append("NOTES")
    for n in a["notes"]:
        L.append("  - " + n)
    return "\n".join(L)


def main():
    p = argparse.ArgumentParser(description="Velocity trend, volatility and Monte Carlo forecast.")
    p.add_argument("data_file", help="JSON file with a 'sprints' list")
    p.add_argument("--format", choices=["text", "json"], default="text")
    p.add_argument("--sprints-ahead", type=int, default=6)
    p.add_argument("--target", type=float, default=None, help="total points to test against")
    p.add_argument("--method", choices=["normal", "bootstrap"], default="normal")
    p.add_argument("--iterations", type=int, default=10000)
    p.add_argument("--seed", type=int, default=7)
    args = p.parse_args()
    try:
        with open(args.data_file, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        res = analyze(data, args.sprints_ahead, args.iterations, args.method, args.target, args.seed)
    except (OSError, ValueError) as e:
        print("Error: %s" % e, file=sys.stderr)
        return 1
    print(json.dumps(res, indent=2) if args.format == "json" else text_report(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
