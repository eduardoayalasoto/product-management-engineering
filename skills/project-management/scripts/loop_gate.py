#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Accountability gate for delivery loops that agents take part in.

    python -I loop_gate.py --plan PLAN.json --mode plan|close [--output json|human]
    python -I loop_gate.py --sample > plan.json

Plan shape: {"goal", "budgets": {"max_attempts_per_task", "max_loop_iterations"}, "iteration",
"tasks": [{"id", "title", "owner", "executor": "human|agent", "reviewer",
"acceptance": {"cmd": "..."} or {"criterion": "..."}, "status": "todo|in_progress|done|blocked|waived",
"evidence", "attempts", "waive_reason"}]}

Rules: G1 every task names a human owner (agents contribute, they never own).
G2 an agent-executed task names a human reviewer who is not the agent.
G3 acceptance is checkable: a command, or a criterion that contains a number.
G4 done needs evidence; waived needs a reason.
G5 closing is refused while a task is neither done nor waived.
G6 closing is refused when the iteration budget is exceeded with open work: that is an
escalation, not a success. Attempts at the cap are reported as a warning.
Exit codes: 0 pass, 2 plan violations, 3 unreadable input, 4 close refused. Writes nothing.
Standard library only; no network.
"""
import argparse
import json
import re
import sys

SAMPLE = {
    "goal": "Deliver the review pack with every check at or above 70 percent",
    "budgets": {"max_attempts_per_task": 3, "max_loop_iterations": 12},
    "iteration": 4,
    "tasks": [
        {"id": "T1", "title": "Collect the status snapshot", "owner": "delivery lead", "executor": "agent",
         "reviewer": "delivery lead", "acceptance": {"cmd": "python -I flow_metrics.py items.json"},
         "status": "done", "evidence": "flow report saved, 14 items", "attempts": 1},
        {"id": "T2", "title": "Score project health", "owner": "delivery lead", "executor": "agent",
         "reviewer": "sponsor", "acceptance": {"criterion": "composite score of 70 or more"},
         "status": "in_progress", "evidence": "", "attempts": 1},
    ],
}


def check_plan(plan):
    bad, warn = [], []
    tasks = plan.get("tasks", [])
    if not tasks:
        bad.append({"rule": "G1", "task": "-", "problem": "plan has no tasks"})
    cap = plan.get("budgets", {}).get("max_attempts_per_task")
    for t in tasks:
        tid = t.get("id", "?")
        owner = str(t.get("owner", "")).strip()
        if not owner or owner.lower() in ("agent", "ai", "bot"):
            bad.append({"rule": "G1", "task": tid, "problem": "no named human owner"})
        rev = str(t.get("reviewer", "")).strip()
        if t.get("executor") == "agent" and (not rev or rev.lower() in ("agent", "ai", "bot")):
            bad.append({"rule": "G2", "task": tid, "problem": "agent-executed task has no human reviewer"})
        acc = t.get("acceptance") or {}
        if not str(acc.get("cmd", "")).strip() and not re.search(r"\d", str(acc.get("criterion", ""))):
            bad.append({"rule": "G3", "task": tid, "problem": "acceptance is not checkable (need a command or a numeric criterion)"})
        st = t.get("status", "todo")
        if st == "done" and not str(t.get("evidence", "")).strip():
            bad.append({"rule": "G4", "task": tid, "problem": "done without evidence"})
        if st == "waived" and not str(t.get("waive_reason", "")).strip():
            bad.append({"rule": "G4", "task": tid, "problem": "waived without a reason"})
        if cap and t.get("attempts", 0) >= cap and st not in ("done", "waived", "blocked"):
            warn.append({"rule": "G6", "task": tid, "note": f"attempts at the cap ({t.get('attempts')}/{cap}): escalate, do not retry"})
    return bad, warn


def check_close(plan):
    out = [{"rule": "G5", "task": t.get("id", "?"),
            "problem": f"status is '{t.get('status', 'todo')}': not done and not waived"}
           for t in plan.get("tasks", []) if t.get("status") not in ("done", "waived")]
    cap = plan.get("budgets", {}).get("max_loop_iterations")
    if cap and plan.get("iteration", 0) > cap and out:
        out.append({"rule": "G6", "task": "-", "problem": f"iteration {plan['iteration']} is over the cap {cap} with open work: escalate"})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--plan")
    ap.add_argument("--mode", choices=["plan", "close"], default="plan")
    ap.add_argument("--output", choices=["json", "human"], default="json")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    if a.sample:
        print(json.dumps(SAMPLE, indent=2))
        return 0
    if not a.plan:
        ap.error("--plan is required (or use --sample)")
    try:
        plan = json.load(sys.stdin if a.plan == "-" else open(a.plan, encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"cannot read plan: {exc}", file=sys.stderr)
        return 3
    bad, warn = check_plan(plan)
    res = {"mode": a.mode, "goal": plan.get("goal", ""), "violations": bad, "warnings": warn}
    if a.mode == "close":
        res["close_refusals"] = check_close(plan)
        refused = bool(bad or res["close_refusals"])
        res["verdict"] = "CLOSE-REFUSED" if refused else "CLOSE-OK"
        code = 4 if refused else 0
    else:
        res["verdict"] = "PLAN-BLOCKED" if bad else "PLAN-OK"
        code = 2 if bad else 0
    if a.output == "json":
        print(json.dumps(res, indent=2))
    else:
        print("Verdict:", res["verdict"])
        for v in bad + res.get("close_refusals", []):
            print(f"  [{v['rule']}] {v['task']}: {v['problem']}")
        for w in warn:
            print(f"  (warning {w['rule']}) {w['task']}: {w['note']}")
    return code


if __name__ == "__main__":
    sys.exit(main())
