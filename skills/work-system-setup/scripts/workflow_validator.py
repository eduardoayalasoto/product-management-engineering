#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Lint a workflow design (states and transitions) for common anti-patterns.

Input: a JSON file {"states": [...], "transitions": [{"name","from","to"}],
"initial_state": optional, "terminal_states": optional}.
Checks: state count, dead ends, unreachable states, missing terminal state,
duplicate transition names, undefined references, states that cannot reach a
terminal state, self transitions.

Usage:
  python -I workflow_validator.py workflow.json [--format json]
  python -I workflow_validator.py --sample > workflow.json
Exit code: 1 when any error-level finding exists, else 0. No network.
"""
import argparse
import json
import sys
from typing import Any, Dict, List, Optional, Set

MAX_RECOMMENDED_STATES = 10
HARD_MAX_STATES = 15
DEFAULT_TERMINALS = {"done", "closed", "resolved", "completed", "released", "cancelled"}
WEIGHTS = {"error": 20, "warning": 10, "info": 3}

SAMPLE = {
    "initial_state": "Backlog",
    "states": ["Backlog", "Ready", "In progress", "In review", "In test", "Done", "Parked"],
    "transitions": [
        {"name": "Refine", "from": "Backlog", "to": "Ready"},
        {"name": "Start work", "from": "Ready", "to": "In progress"},
        {"name": "Submit for review", "from": "In progress", "to": "In review"},
        {"name": "Reject", "from": "In review", "to": "In progress"},
        {"name": "Approve", "from": "In review", "to": "In test"},
        {"name": "Fail test", "from": "In test", "to": "In progress"},
        {"name": "Accept", "from": "In test", "to": "Done"},
        {"name": "Reopen", "from": "Done", "to": "Backlog"},
        {"name": "Park", "from": "Backlog", "to": "Parked"},
        {"name": "Unpark", "from": "Parked", "to": "Backlog"},
    ],
}


def _f(rule: str, severity: str, message: str) -> Dict[str, str]:
    return {"rule": rule, "severity": severity, "message": message}


def validate(data: Dict[str, Any]) -> Dict[str, Any]:
    states: List[str] = data.get("states", [])
    transitions: List[Dict[str, str]] = data.get("transitions", [])
    if not states:
        return {"health_score": 0, "grade": "invalid", "summary": {"error": 1, "warning": 0, "info": 0},
                "findings": [_f("no_states", "error", "No states defined.")]}
    low = {s.lower() for s in states}
    initial = (data.get("initial_state") or states[0]).lower()
    terminals: Set[str] = (low & DEFAULT_TERMINALS) | {t.lower() for t in data.get("terminal_states", [])}
    out: List[Dict[str, str]] = []

    n = len(states)
    if n < 2:
        out.append(_f("state_count", "error", "Only %d state; at least 2 are needed." % n))
    elif n > HARD_MAX_STATES:
        out.append(_f("state_count", "error", "%d states (hard limit %d). Merge states that wait for the same action." % (n, HARD_MAX_STATES)))
    elif n > MAX_RECOMMENDED_STATES:
        out.append(_f("state_count", "warning", "%d states (recommended maximum %d)." % (n, MAX_RECOMMENDED_STATES)))

    if not terminals:
        out.append(_f("missing_terminal_state", "error",
                      "No terminal state. Name one of: %s, or pass terminal_states." % ", ".join(sorted(DEFAULT_TERMINALS))))

    outgoing = {t.get("from", "").lower() for t in transitions}
    incoming = {t.get("to", "").lower() for t in transitions}
    for s in states:
        sl = s.lower()
        if sl not in outgoing and sl not in terminals:
            out.append(_f("dead_end_state", "error", "State '%s' has no outgoing transition and is not terminal; items get stuck." % s))
        if sl not in incoming and sl != initial:
            out.append(_f("orphan_state", "warning", "State '%s' has no incoming transition and is not the initial state; unreachable." % s))

    seen = set()
    for t in transitions:
        key = (t.get("from", "").lower(), t.get("name", "").lower())
        if key in seen:
            out.append(_f("duplicate_transition", "warning", "Duplicate transition '%s' from '%s'." % (t.get("name", ""), t.get("from", ""))))
        seen.add(key)
        for end in ("from", "to"):
            v = t.get(end, "")
            if v and v.lower() not in low:
                out.append(_f("undefined_state_reference", "error", "Transition '%s' uses undefined %s state '%s'." % (t.get("name", ""), end, v)))
        if t.get("from", "").lower() == t.get("to", "").lower():
            out.append(_f("self_transition", "info", "Self transition '%s' on '%s'; confirm it is intentional." % (t.get("name", ""), t.get("from", ""))))

    adj: Dict[str, Set[str]] = {s.lower(): set() for s in states}
    for t in transitions:
        a = t.get("from", "").lower()
        if a in adj:
            adj[a].add(t.get("to", "").lower())

    def reaches_terminal(start: str) -> bool:
        seen_n: Set[str] = set()
        stack = [start]
        while stack:
            node = stack.pop()
            if node in terminals:
                return True
            if node in seen_n:
                continue
            seen_n.add(node)
            stack.extend(adj.get(node, ()))
        return False

    if terminals:
        for s in states:
            sl = s.lower()
            if sl not in terminals and not reaches_terminal(sl):
                out.append(_f("no_path_to_done", "error", "State '%s' cannot reach any terminal state." % s))

    # reachability from the initial state
    reach: Set[str] = set()
    stack = [initial]
    while stack:
        node = stack.pop()
        if node in reach:
            continue
        reach.add(node)
        stack.extend(adj.get(node, ()))
    for s in states:
        if s.lower() not in reach and s.lower() in incoming:
            out.append(_f("unreachable_from_start", "warning", "State '%s' cannot be reached from the initial state '%s'." % (s, data.get("initial_state") or states[0])))

    summary = {"error": 0, "warning": 0, "info": 0}
    penalty = 0
    for f in out:
        summary[f["severity"]] += 1
        penalty += WEIGHTS[f["severity"]]
    score = max(0, 100 - penalty)
    grade = "excellent" if score >= 90 else "good" if score >= 75 else "fair" if score >= 55 else "poor"
    return {"health_score": score, "grade": grade, "summary": summary, "findings": out,
            "info": {"states": n, "transitions": len(transitions), "initial": data.get("initial_state") or states[0],
                     "terminal": sorted(terminals)}}


def render(res: Dict[str, Any]) -> str:
    lines = ["WORKFLOW CHECK", "=" * 40,
             "Score: %s/100 (%s)" % (res["health_score"], res["grade"]),
             "Errors: %d  Warnings: %d  Info: %d" % (res["summary"]["error"], res["summary"]["warning"], res["summary"]["info"])]
    info = res.get("info")
    if info:
        lines.append("States: %d  Transitions: %d  Initial: %s  Terminal: %s" % (
            info["states"], info["transitions"], info["initial"], ", ".join(info["terminal"]) or "none"))
    lines.append("")
    if not res["findings"]:
        lines.append("No findings.")
    for i, f in enumerate(res["findings"], 1):
        lines.append("%d. [%s] %s (%s)" % (i, f["severity"].upper(), f["message"], f["rule"]))
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Lint a workflow design (states and transitions).")
    ap.add_argument("workflow_file", nargs="?", help="JSON file with states and transitions")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--sample", action="store_true", help="print a sample input file and exit")
    args = ap.parse_args()
    if args.sample:
        print(json.dumps(SAMPLE, indent=2))
        return 0
    if not args.workflow_file:
        ap.error("workflow_file is required (or use --sample)")
    try:
        with open(args.workflow_file, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError) as exc:
        print("Cannot read input: %s" % exc, file=sys.stderr)
        return 2
    res = validate(data)
    print(json.dumps(res, indent=2) if args.format == "json" else render(res))
    return 1 if res["summary"]["error"] else 0


if __name__ == "__main__":
    sys.exit(main())
