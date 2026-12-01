#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Check that every screen element has the states its kind requires, with evidence.

    python -I state_matrix_check.py MATRIX.csv [--evidence-root DIR] [--require kind:state ...]
    python -I state_matrix_check.py --sample

CSV columns: surface, kind, state, status, evidence, note
  kind    data_view, form, action, control, media or page
  status  DONE, PARTIAL, MISSING or NA
  evidence  a file path, a story or test name, or a snapshot name; with --evidence-root a path-like value
            must exist under that folder
Required states by kind (blocking states marked *):
  data_view: loading*, empty*, error*, populated, long_content
  form:      default, focus_visible*, validation_error*, submitting*, success, server_error*
  action:    default, hover, focus_visible*, disabled, busy*, failure*
  control:   default, hover, focus_visible*, active, disabled
  media:     loading, error*, populated
  page:      narrow_320*, wide_1440, long_content
A state that is not listed counts as missing. DONE with no evidence is reported. NA needs a reason in
the note. Exit codes: 0 no blocking gap, 2 blocking gap or reporting issue, 3 bad input.
Standard library only; no network.
"""
import argparse
import csv
import sys
from pathlib import Path

REQ = {
    "data_view": {"loading": 1, "empty": 1, "error": 1, "populated": 0, "long_content": 0},
    "form": {"default": 0, "focus_visible": 1, "validation_error": 1, "submitting": 1, "success": 0, "server_error": 1},
    "action": {"default": 0, "hover": 0, "focus_visible": 1, "disabled": 0, "busy": 1, "failure": 1},
    "control": {"default": 0, "hover": 0, "focus_visible": 1, "active": 0, "disabled": 0},
    "media": {"loading": 0, "error": 1, "populated": 0},
    "page": {"narrow_320": 1, "wide_1440": 0, "long_content": 0},
}
SAMPLE = """surface,kind,state,status,evidence,note
Invoices list,data_view,loading,DONE,shots/list-loading.png,
Invoices list,data_view,empty,MISSING,,
Invoices list,data_view,error,PARTIAL,,notice only; table stays blank
Invoices list,data_view,populated,DONE,shots/list.png,
Send invoice,action,default,DONE,story:Send/Default,
Send invoice,action,hover,DONE,story:Send/Hover,
Send invoice,action,focus_visible,DONE,,
Send invoice,action,disabled,NA,,
Send invoice,action,busy,DONE,story:Send/Sending,
Invoices page,page,narrow_320,DONE,shots/page-320.png,
"""


def main():
    ap = argparse.ArgumentParser(description="Interaction-state coverage check.")
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--evidence-root")
    ap.add_argument("--require", action="append", default=[], metavar="kind:state", help="add a blocking state for a kind")
    ap.add_argument("--sample", action="store_true")
    a = ap.parse_args()
    try:
        if a.sample:
            rows = list(csv.DictReader(SAMPLE.splitlines()))
        elif a.csv:
            with open(a.csv, encoding="utf-8", newline="") as fh:
                rows = list(csv.DictReader(fh))
        else:
            ap.error("give a CSV or --sample")
        for r in rows:
            if r["kind"] not in REQ or r["status"].upper() not in ("DONE", "PARTIAL", "MISSING", "NA"):
                raise ValueError(f"bad kind or status in row: {r}")
        req = {k: dict(v) for k, v in REQ.items()}
        for item in a.require:
            kind, state = item.split(":")
            req.setdefault(kind, {})[state] = 1
    except (OSError, ValueError, KeyError) as e:
        print("error:", repr(e), file=sys.stderr)
        return 3
    have = {(r["surface"], r["kind"], r["state"]): r for r in rows}
    surfaces = {(r["surface"], r["kind"]) for r in rows}
    block, warn, done_n, total = [], [], 0, 0
    for surf, kind in sorted(surfaces):
        for state, blocking in req[kind].items():
            total += 1
            r = have.get((surf, kind, state))
            st = r["status"].upper() if r else "MISSING"
            if st == "DONE":
                done_n += 1
                ev = (r.get("evidence") or "").strip()
                if not ev:
                    warn.append(f"{surf} / {state}: DONE with no evidence")
                elif a.evidence_root and "/" in ev and ":" not in ev and not (Path(a.evidence_root) / ev).exists():
                    warn.append(f"{surf} / {state}: evidence file not found: {ev}")
            elif st == "NA":
                done_n += 1
                if not (r.get("note") or "").strip():
                    warn.append(f"{surf} / {state}: NA needs a reason in the note")
            else:
                (block if blocking else warn).append(f"{surf} / {state}: {st}" + (" (not listed)" if r is None else ""))
    print(f"coverage {done_n}/{total} states ({round(100 * done_n / max(total, 1))}%)")
    for b in block:
        print("BLOCKING  ", b)
    for w in warn:
        print("note      ", w)
    return 2 if block or any("NA needs" in w or "no evidence" in w or "not found" in w for w in warn) else 0


if __name__ == "__main__":
    sys.exit(main())
