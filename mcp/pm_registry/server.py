#!/usr/bin/env python3
"""pm-registry: a stdio MCP server (JSON-RPC 2.0, newline-delimited) with no dependencies.

Tools read a product's living Markdown registers, meeting notes, progress boards and
deliverables matrix, and run the anticipator. Writing tools preview by default and only
write when called with confirm=true. Project root: the `root` argument, else the
PM_PROJECT_ROOT environment variable, else the current directory. The project profile is
<root>/.pm/profile.json (create it with /pm:profile-setup).
"""
import datetime as dt
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import core  # noqa: E402

SERVER = {"name": "pm-registry", "version": "0.1.0"}
KINDS = ["risks", "dependencies", "assumptions", "changes", "budget", "sprints", "impediments", "queue"]
FIELDS = {k: sorted(core.ALIASES[k]) for k in KINDS}
ROOT_PROP = {"type": "string", "description": "Project root. Defaults to PM_PROJECT_ROOT or the current directory."}
CONFIRM_PROP = {"type": "boolean", "description": "false (default) = preview only; true = write the change."}


def obj(props, required=()):
    return {"type": "object", "properties": {"root": ROOT_PROP, **props}, "required": list(required)}


TOOLS = [
    {"name": "pm_diagnose", "description": "Anticipator: overdue, coming up, escalations, critical risks, recurring dependencies, milestones, calendar, ceremonies and incomplete register rows. Read-only.",
     "inputSchema": obj({"today": {"type": "string", "description": "YYYY-MM-DD, default today"}, "format": {"type": "string", "enum": ["markdown", "json"]}})},
    {"name": "registry_list", "description": "List rows of a register (risks, dependencies, assumptions, changes). Read-only.",
     "inputSchema": obj({"kind": {"type": "string", "enum": KINDS}, "status": {"type": "string"}, "open_only": {"type": "boolean"},
                         "owner": {"type": "string"}, "critical_only": {"type": "boolean", "description": "dependencies on the critical path only"}}, ["kind"])},
    {"name": "registry_add", "description": "Add a row to a register. Preview by default. Canonical fields — " + "; ".join(f"{k}: {', '.join(v)}" for k, v in FIELDS.items()) + ". The id is generated; for risks the score is P×I.",
     "inputSchema": obj({"kind": {"type": "string", "enum": KINDS}, "fields": {"type": "object"}, "confirm": CONFIRM_PROP}, ["kind", "fields"])},
    {"name": "registry_update", "description": "Update fields of one row by id. Preview by default. On dependencies, changing committed_for increments moves and keeps original_date; on risks, changing p or i recomputes score.",
     "inputSchema": obj({"kind": {"type": "string", "enum": KINDS}, "id": {"type": "string"}, "fields": {"type": "object"}, "confirm": CONFIRM_PROP}, ["kind", "id", "fields"])},
    {"name": "log_append", "description": "Append a dated entry to the decision log or the SSOT (append-only; earlier entries are never edited). Preview by default.",
     "inputSchema": obj({"target": {"type": "string", "enum": ["decisions", "ssot"]}, "entry": {"type": "string"}, "today": {"type": "string"}, "confirm": CONFIRM_PROP}, ["target", "entry"])},
    {"name": "meetings_scan", "description": "List recent meeting notes from the profile's meetings_dir and whether each was already processed. Read-only.",
     "inputSchema": obj({"since_days": {"type": "integer", "description": "default 14"}})},
    {"name": "meetings_read", "description": "Read one meeting note (path relative to the root) with the extraction guide: decisions, actions, risks, dependencies, assumptions and scope changes, each with a citation. Read-only.",
     "inputSchema": obj({"path": {"type": "string"}}, ["path"])},
    {"name": "meetings_log", "description": "Mark a meeting note as processed in .pm/meetings_ledger.json with a short summary. Preview by default.",
     "inputSchema": obj({"path": {"type": "string"}, "summary": {"type": "string"}, "counts": {"type": "object"}, "confirm": CONFIRM_PROP}, ["path", "summary"])},
    {"name": "budget_summary", "description": "Budget totals (planned, committed, spent, forecast) by phase, variance, spend vs elapsed time (profile timeline.start/end) and a simple earned-value view (CPI, SPI) using progress boards or percent_complete. Read-only.",
     "inputSchema": obj({"today": {"type": "string"}, "percent_complete": {"type": "number", "description": "0-100, overrides the progress boards"}})},
    {"name": "sprint_metrics", "description": "Velocity, average and trend, commitment accuracy, over-capacity commitments and carry-over from the sprint register. Read-only.",
     "inputSchema": obj({})},
    {"name": "raci_check", "description": "Validate the RACI matrix (profile paths.raci): exactly one Accountable per row, at least one Responsible, idle or overloaded roles. Read-only.",
     "inputSchema": obj({})},
    {"name": "raci_who", "description": "Who to address for a deliverable or decision: accountable, responsible, consulted and informed roles for rows matching the query. Read-only.",
     "inputSchema": obj({"query": {"type": "string", "description": "text contained in the deliverable or decision name"}}, ["query"])},
    {"name": "skill_criteria", "description": "The closing criteria of a skill: the bullets of its final 'How you can tell it worked' section. Use them to decide whether a run-queue item can be closed. Read-only.",
     "inputSchema": obj({"skill": {"type": "string", "description": "skill folder name, for example risks"}, "locale": {"type": "string", "description": "optional locale folder, for example es"}}, ["skill"])},
    {"name": "queue_next", "description": "The next runnable item of the run queue (profile paths.queue): the first Queued item whose dependencies are closed, unless the WIP limit is reached; returns the skill's closing criteria. Read-only.",
     "inputSchema": obj({})},
    {"name": "audit_queue", "description": "Mechanical compliance audit of the run queue: stale Running items, Closed without evidence, Closed with open dependencies, Skipped without reason, Blocked without a named blocker, WIP breach, unknown skills, and skills the declared stage normally needs that are not queued. Read-only.",
     "inputSchema": obj({"today": {"type": "string"}})},
    {"name": "progress_read", "description": "Summarize each progress board listed in the profile (Markdown or CSV tables with a status column): rows, by status, percent done. Read-only.",
     "inputSchema": obj({})},
    {"name": "matrix_read", "description": "Read the deliverables matrix (Markdown or CSV) with a status summary. Read-only.",
     "inputSchema": obj({"limit": {"type": "integer"}})},
    {"name": "weekly_data", "description": "Bundle of raw facts for the weekly report: diagnosis, progress, meetings of the last 7 days, milestones. Read-only.",
     "inputSchema": obj({"today": {"type": "string"}})},
]


def _root(args):
    return Path(args.get("root") or os.environ.get("PM_PROJECT_ROOT") or os.getcwd()).resolve()


def _day(args):
    return dt.date.fromisoformat(args["today"]) if args.get("today") else dt.date.today()


def call(name, a):
    root = _root(a)
    prof = core.load_profile(root)
    if name == "pm_diagnose":
        d = _day(a)
        out = core.diagnose(root, prof, d)
        return out if a.get("format") == "json" else core.render_diagnosis(out, prof, d)
    if name == "registry_list":
        return core.registry_list(root, prof, a["kind"], a.get("status"), a.get("open_only", False), a.get("owner"), a.get("critical_only", False))
    if name == "registry_add":
        return core.registry_add(root, prof, a["kind"], a["fields"], a.get("confirm", False))
    if name == "registry_update":
        return core.registry_update(root, prof, a["kind"], a["id"], a["fields"], a.get("confirm", False))
    if name == "log_append":
        return core.log_append(root, prof, a["target"], a["entry"], _day(a), a.get("confirm", False))
    if name == "meetings_scan":
        return core.meetings_scan(root, prof, a.get("since_days", 14))
    if name == "meetings_read":
        return core.meetings_read(root, a["path"])
    if name == "meetings_log":
        return core.meetings_log(root, a["path"], a["summary"], a.get("counts"), confirm=a.get("confirm", False))
    if name == "budget_summary":
        return core.budget_summary(root, prof, _day(a), a.get("percent_complete"))
    if name == "sprint_metrics":
        return core.sprint_metrics(root, prof)
    if name == "raci_check":
        return core.raci_check(root, prof)
    if name == "raci_who":
        return core.raci_who(root, prof, a["query"])
    if name == "skill_criteria":
        return core.skill_criteria(a["skill"], a.get("locale"))
    if name == "queue_next":
        return core.queue_next(root, prof)
    if name == "audit_queue":
        return core.audit_queue(root, prof, _day(a))
    if name == "progress_read":
        return core.progress_read(root, prof)
    if name == "matrix_read":
        return core.matrix_read(root, prof, a.get("limit", 200))
    if name == "weekly_data":
        return core.weekly_data(root, prof, _day(a))
    raise ValueError(f"unknown tool: {name}")


def reply(msg_id, result=None, error=None):
    m = {"jsonrpc": "2.0", "id": msg_id}
    m.update({"error": error} if error else {"result": result})
    sys.stdout.write(json.dumps(m, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def handle(msg):
    method, mid = msg.get("method"), msg.get("id")
    if method == "initialize":
        ver = (msg.get("params") or {}).get("protocolVersion", "2024-11-05")
        return reply(mid, {"protocolVersion": ver, "capabilities": {"tools": {}}, "serverInfo": SERVER})
    if method in ("notifications/initialized", "notifications/cancelled") or (mid is None and method):
        return None
    if method == "ping":
        return reply(mid, {})
    if method == "tools/list":
        return reply(mid, {"tools": TOOLS})
    if method == "tools/call":
        p = msg.get("params") or {}
        try:
            res = call(p.get("name"), p.get("arguments") or {})
            text = res if isinstance(res, str) else json.dumps(res, ensure_ascii=False, indent=2, default=str)
            return reply(mid, {"content": [{"type": "text", "text": text}], "isError": isinstance(res, dict) and "error" in res})
        except Exception as e:  # noqa: BLE001
            return reply(mid, {"content": [{"type": "text", "text": f"{type(e).__name__}: {e}"}], "isError": True})
    return reply(mid, error={"code": -32601, "message": f"method not found: {method}"})


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stdin.reconfigure(encoding="utf-8")
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            handle(json.loads(line))
        except json.JSONDecodeError:
            reply(None, error={"code": -32700, "message": "parse error"})


if __name__ == "__main__":
    main()
