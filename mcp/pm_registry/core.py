"""Core logic of the pm-registry MCP server and the pm CLI scripts.

Standard library only. Reads a product's living Markdown registers (risks,
dependencies, assumptions, changes), meeting notes, progress boards and the
deliverables matrix, and produces a diagnosis ("what is overdue, what is coming").
Header names are matched in English and Spanish, so registers in either
language work.

Writes are append-only or row-level and always preview first (confirm=False).
"""
from __future__ import annotations

import csv
import datetime as dt
import io
import json
import re
from pathlib import Path

# ----------------------------------------------------------------------------
# Field aliases: canonical field -> normalized header names accepted
# ----------------------------------------------------------------------------
ALIASES = {
    "risks": {
        "id": ["id"],
        "risk": ["risk (cause → event → effect)", "risk", "riesgo (causa → evento → efecto)", "riesgo"],
        "category": ["category", "categoría"],
        "p": ["p"],
        "i": ["i"],
        "score": ["score", "puntaje"],
        "early_signal": ["early signal", "señal temprana"],
        "triggers_on": ["triggers on", "se dispara el"],
        "mitigation": ["mitigation", "mitigación"],
        "plan_b": ["plan b"],
        "owner": ["owner", "dueño"],
        "next_review": ["next review", "próxima revisión"],
        "status": ["status", "estado"],
    },
    "dependencies": {
        "id": ["id"],
        "need": ["what is needed", "qué se necesita"],
        "from": ["from (team)", "from", "de quién"],
        "unblocks": ["what it unblocks", "qué destraba"],
        "critical": ["critical path", "ruta crítica"],
        "requested_on": ["requested on", "pedida el"],
        "committed_for": ["committed for", "comprometida para"],
        "original_date": ["original date", "fecha original"],
        "moves": ["moves", "movimientos"],
        "status": ["status", "estado"],
        "escalate_on": ["escalate on", "escalar el"],
        "plan": ["plan if it doesn't arrive", "plan si no llega"],
        "evidence": ["evidence", "evidencia"],
    },
    "assumptions": {
        "id": ["id"],
        "assumption": ["assumption", "supuesto"],
        "category": ["category", "categoría"],
        "if_false": ["if false", "si es falso"],
        "evidence": ["evidence today", "evidencia hoy"],
        "validate": ["how to validate", "cómo validar"],
        "owner": ["owner", "dueño"],
        "deadline": ["deadline", "fecha límite"],
        "status": ["status", "estado"],
    },
    "changes": {
        "id": ["id"],
        "change": ["change", "cambio"],
        "requested_by": ["requested by", "pidió"],
        "date": ["date", "fecha"],
        "effect": ["effect on schedule and capacity", "efecto en plazo y capacidad"],
        "decision": ["decision", "decisión"],
        "decided_by": ["decided by", "decidió"],
        "decision_date": ["decision date", "fecha de decisión"],
        "status": ["status", "estado"],
    },
}
ALIASES["budget"] = {
    "id": ["id"], "item": ["item", "partida"], "category": ["category", "categoría"], "phase": ["phase", "fase"],
    "planned": ["planned", "planeado"], "committed": ["committed", "comprometido"], "spent": ["spent", "gastado"],
    "forecast": ["forecast", "pronóstico"], "variance": ["variance", "variación"], "owner": ["owner", "dueño"],
    "status": ["status", "estado"], "notes": ["notes", "notas"],
}
ALIASES["sprints"] = {
    "id": ["sprint"], "goal": ["goal", "objetivo"], "start": ["start", "inicio"], "end": ["end", "fin"],
    "capacity": ["capacity", "capacidad"], "committed": ["committed", "comprometido"], "completed": ["completed", "completado"],
    "carried_over": ["carried over", "arrastrado"], "health": ["health", "salud"], "notes": ["notes", "notas"],
}
ALIASES["impediments"] = {
    "id": ["id"], "impediment": ["impediment", "impedimento"], "raised_on": ["raised on", "levantado el"],
    "raised_by": ["raised by", "levantado por"], "impact": ["impact", "impacto"], "owner": ["owner", "dueño"],
    "escalated_to": ["escalated to", "escalado a"], "escalated_on": ["escalated on", "escalado el"],
    "resolved_on": ["resolved on", "resuelto el"], "status": ["status", "estado"], "resolution": ["resolution", "resolución"],
}
ALIASES["queue"] = {
    "id": ["id"], "skill": ["skill", "habilidad"], "purpose": ["purpose", "propósito"], "depends_on": ["depends on", "depende de"],
    "inputs": ["inputs", "insumos"], "expected": ["expected output", "resultado esperado"],
    "evidence": ["closing evidence", "evidencia de cierre"], "status": ["status", "estado"],
    "queued_on": ["queued on", "en cola desde"], "started_on": ["started on", "iniciado el"],
    "closed_on": ["closed on", "cerrado el"], "owner": ["owner", "dueño"],
}
REQUIRED = {
    "risks": ["id", "score", "status"],
    "dependencies": ["id", "committed_for", "status"],
    "assumptions": ["id", "assumption", "status"],
    "changes": ["id", "change", "status"],
    "budget": ["id", "planned", "spent", "status"],
    "sprints": ["id", "committed", "completed"],
    "impediments": ["id", "impediment", "status"],
    "queue": ["id", "skill", "status"],
}
PREFIX = {"risks": "R", "dependencies": "D", "assumptions": "S", "changes": "C", "budget": "B", "impediments": "I", "queue": "Q"}
CLOSED = {
    "risks": {"closed", "cerrado", "accepted", "aceptado"},
    "dependencies": {"received", "recibida", "cancelled", "cancelada"},
    "assumptions": {"validated", "validado", "refuted", "refutado"},
    "changes": {"approved", "aprobado", "rejected", "rechazado", "applied", "aplicado", "deferred", "diferido"},
    "budget": {"cancelled", "cancelado", "cancelada"},
    "sprints": set(),
    "impediments": {"resolved", "resuelto", "dropped", "descartado"},
    "queue": {"closed", "cerrado", "skipped", "omitido"},
}
DONE_WORDS = {"done", "complete", "completed", "terminado", "terminada", "hecho", "listo", "closed", "cerrado", "✅", "validated", "validado"}
YES = {"yes", "sí", "si", "y"}

MSG = {
    "en": {
        "overdue": "Overdue or act today", "escalate": "Dependencies that must be escalated",
        "coming": "Coming up", "critical": "Open critical risks", "recurring": "Recurring dependencies (date moved 2+ times)",
        "milestones": "Milestones", "calendar": "Calendar", "ceremonies": "Ceremonies", "defects": "Incomplete or inconsistent rows",
        "notices": "Notices", "nothing": "Nothing to report.", "title": "Anticipator", "stage": "Stage declared in the profile",
        "verify": "to verify with evidence", "read": "Risks read", "read_d": "Dependencies read",
        "risk_review_overdue": "Risk {id} ({lvl}): review overdue since {d} ({n} d) · {t}",
        "risk_trigger_past": "Risk {id} ({lvl}): trigger date {d} has passed and it is still Open: did it materialize? · {t}",
        "risk_materialized": "Risk {id}: materialized; it must become an issue and be closed as a risk · {t}",
        "risk_coming": "Risk {id} ({lvl}) triggers on {d} (in {n} d) · {t}",
        "risk_score": "{id}: score says {a} and P×I is {b}", "no_field": "{id}: no {f}", "no_planb": "{id}: {lvl} risk without Plan B",
        "no_review": "{id}: no next review date",
        "dep_overdue": "Dependency {id}{m}: was due {d} ({n} d ago) · {t} · from {f}",
        "dep_due": "Dependency {id}{m}: due {d} (in {n} d) · {t} · from {f}",
        "dep_crit": "Dependency {id}{m}: committed for {d} · {t} · from {f}",
        "dep_escalate": "Dependency {id}{m}: escalation date ({d}) has arrived · {t} · from {f}",
        "dep_moves": "Dependency {id}: date moved {n} times · {t} · from {f}",
        "dep_nodate": "{id}: no committed date (status {s}){m}", "dep_noesc": "{id}: no commitment and no escalation date",
        "dep_noplan": "{id}: critical path without a plan if it doesn't arrive", "dep_noev": "{id}: no evidence of the request or commitment",
        "no_planning": "The planning for the week of {d} is missing: the latest is {l}",
        "no_review_week": "The review for the week of {d} is missing",
        "index_missing": "Index {i} does not mention the current planning {p}",
        "no_planning_found": "No planning files match the profile pattern", "no_index": "Index {i} does not exist",
        "last_planning": "Latest planning: {n} ({d})", "last_review": "Latest review: {n} ({d})",
        "holiday": "Holiday on {d} (in {n} d)", "break_now": "Break in progress until {e}: {n}", "break_soon": "Break from {s} to {e} in {n} d: {nm}",
        "ms_soon": "Milestone «{n}» on {d} (in {k} d); confirmed by: {c}", "ms_past": "Milestone «{n}» from {d} has passed and is not marked done in the profile: verify",
        "raci_noa": "RACI row «{r}»: {n} accountable roles (needs exactly one)", "raci_nor": "RACI row «{r}»: no responsible role",
        "raci_idle": "RACI role «{r}» has no R, A, C or I in any row", "raci_heavy": "RACI role «{r}» is accountable for {n} rows (overloaded?)",
        "q_stale": "Queue {id} ({s}): Running since {d} ({n} d)", "q_noev": "Queue {id} ({s}): Closed without closing evidence",
        "q_dep": "Queue {id} ({s}): Closed while {dep} is not closed", "q_skip": "Queue {id} ({s}): Skipped without a reason",
        "q_block": "Queue {id} ({s}): Blocked with no blocker named (use Depends on or the evidence field)",
        "q_wip": "{n} items are Running at once (limit {k})", "q_unknown": "Queue {id}: skill «{s}» does not exist in the plugin",
        "q_dates": "Queue {id} ({s}): {what} date is missing", "q_stage": "Stage «{st}» normally needs /pm:{s}: it is not in the queue",
        "q_next": "Next runnable: {id} ({s})",
        "no_register": "Register not found: {p}", "budget": "Budget", "queue": "Run queue", "delivery": "Delivery and blockers",
        "bud_over": "Forecast {f} exceeds the planned budget {p} by {d} ({pc}%)",
        "bud_ahead": "Spending is ahead of the schedule: {s}% of the budget spent with {e}% of the time elapsed",
        "bud_cpi": "Cost performance index (CPI) is {v}: each unit spent delivers {v} units of planned value",
        "bud_spi": "Schedule performance index (SPI) is {v}: progress is behind the plan",
        "sp_over": "{id}: committed {c} points above capacity {k}", "sp_acc": "{id}: delivered {a}% of the commitment ({d} of {c})",
        "sp_trend": "Velocity trend: {v} (last {l}, average {a})",
        "imp_escalate": "Impediment {id}: open for {n} d without escalation · {t}",
        "imp_stuck": "Impediment {id}: escalated {n} d ago and still unresolved · {t}",
        "imp_noresolved": "{id}: marked Resolved with no resolved-on date", "imp_noowner": "{id}: impediment without owner",
    },
    "es": {
        "overdue": "Vencido o por actuar hoy", "escalate": "Dependencias que ya deben escalarse",
        "coming": "Se acerca", "critical": "Riesgos críticos abiertos", "recurring": "Dependencias recurrentes (fecha movida 2 o más veces)",
        "milestones": "Hitos", "calendar": "Calendario", "ceremonies": "Ceremonias", "defects": "Filas incompletas o inconsistentes",
        "notices": "Avisos", "nothing": "Nada que reportar.", "title": "Anticipador", "stage": "Etapa declarada en el perfil",
        "verify": "a verificar con evidencia", "read": "Riesgos leídos", "read_d": "Dependencias leídas",
        "risk_review_overdue": "Riesgo {id} ({lvl}): revisión vencida desde {d} ({n} d) · {t}",
        "risk_trigger_past": "Riesgo {id} ({lvl}): la fecha de disparo {d} ya pasó y sigue «Abierto»: ¿se materializó? · {t}",
        "risk_materialized": "Riesgo {id}: materializado; debe pasar a problema y cerrarse como riesgo · {t}",
        "risk_coming": "Riesgo {id} ({lvl}) se dispara el {d} (en {n} d) · {t}",
        "risk_score": "{id}: el puntaje dice {a} y P×I da {b}", "no_field": "{id}: sin {f}", "no_planb": "{id}: riesgo {lvl} sin plan B",
        "no_review": "{id}: sin fecha de próxima revisión",
        "dep_overdue": "Dependencia {id}{m}: venció el {d} (hace {n} d) · {t} · de {f}",
        "dep_due": "Dependencia {id}{m}: vence el {d} (en {n} d) · {t} · de {f}",
        "dep_crit": "Dependencia {id}{m}: comprometida para {d} · {t} · de {f}",
        "dep_escalate": "Dependencia {id}{m}: la fecha de escalamiento ({d}) llegó · {t} · de {f}",
        "dep_moves": "Dependencia {id}: movió su fecha {n} veces · {t} · de {f}",
        "dep_nodate": "{id}: sin fecha comprometida (estado {s}){m}", "dep_noesc": "{id}: sin compromiso y sin fecha de escalamiento",
        "dep_noplan": "{id}: ruta crítica sin plan si no llega", "dep_noev": "{id}: sin evidencia de la solicitud o el compromiso",
        "no_planning": "Falta el planning de la semana del {d}: el último es del {l}",
        "no_review_week": "Falta el review de la semana del {d}",
        "index_missing": "El índice {i} no menciona el planning vigente {p}",
        "no_planning_found": "No se encontraron plannings con el patrón del perfil", "no_index": "No existe el índice {i}",
        "last_planning": "Último planning: {n} ({d})", "last_review": "Último review: {n} ({d})",
        "holiday": "Feriado el {d} (en {n} d)", "break_now": "Receso en curso hasta el {e}: {n}", "break_soon": "Receso del {s} al {e} en {n} d: {nm}",
        "ms_soon": "Hito «{n}» el {d} (en {k} d); lo confirma: {c}", "ms_past": "Hito «{n}» del {d} ya pasó y no está marcado cumplido en el perfil: verificar",
        "raci_noa": "Fila RACI «{r}»: {n} roles con A (debe haber exactamente uno)", "raci_nor": "Fila RACI «{r}»: sin rol responsable (R)",
        "raci_idle": "El rol RACI «{r}» no tiene R, A, C ni I en ninguna fila", "raci_heavy": "El rol RACI «{r}» es responsable final (A) de {n} filas (¿sobrecargado?)",
        "q_stale": "Cola {id} ({s}): En ejecución desde {d} ({n} d)", "q_noev": "Cola {id} ({s}): Cerrado sin evidencia de cierre",
        "q_dep": "Cola {id} ({s}): Cerrado mientras {dep} no está cerrado", "q_skip": "Cola {id} ({s}): Omitido sin motivo",
        "q_block": "Cola {id} ({s}): Bloqueado sin bloqueo nombrado (usa Depende de o el campo de evidencia)",
        "q_wip": "{n} elementos en ejecución a la vez (límite {k})", "q_unknown": "Cola {id}: la skill «{s}» no existe en el plugin",
        "q_dates": "Cola {id} ({s}): falta la fecha de {what}", "q_stage": "La etapa «{st}» normalmente necesita /pm:{s}: no está en la cola",
        "q_next": "Siguiente ejecutable: {id} ({s})",
        "no_register": "No existe el registro: {p}", "budget": "Presupuesto", "queue": "Fila de ejecución", "delivery": "Entrega e impedimentos",
        "bud_over": "El pronóstico {f} supera el presupuesto planeado {p} por {d} ({pc}%)",
        "bud_ahead": "El gasto va por delante del calendario: {s}% del presupuesto gastado con {e}% del tiempo transcurrido",
        "bud_cpi": "El índice de desempeño de costo (CPI) es {v}: cada unidad gastada entrega {v} de valor planeado",
        "bud_spi": "El índice de desempeño de calendario (SPI) es {v}: el avance va detrás del plan",
        "sp_over": "{id}: comprometió {c} puntos por encima de la capacidad {k}", "sp_acc": "{id}: entregó {a}% de lo comprometido ({d} de {c})",
        "sp_trend": "Tendencia de velocidad: {v} (último {l}, promedio {a})",
        "imp_escalate": "Impedimento {id}: abierto hace {n} d sin escalar · {t}",
        "imp_stuck": "Impedimento {id}: escalado hace {n} d y sin resolver · {t}",
        "imp_noresolved": "{id}: marcado Resuelto sin fecha de resolución", "imp_noowner": "{id}: impedimento sin dueño",
    },
}


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def parse_date(text):
    m = re.search(r"\d{4}-\d{2}-\d{2}", text or "")
    if not m:
        return None
    try:
        return dt.date.fromisoformat(m.group(0))
    except ValueError:
        return None


def is_empty(v):
    v = (v or "").strip()
    return norm(v) in ("", "—", "-", "n/a", "tbd") or v.startswith("[")


def clean_cell(v):
    return re.sub(r"\s+", " ", str(v).replace("|", "/")).strip()


def safe_path(root: Path, rel: str) -> Path:
    p = (root / rel).resolve()
    if root.resolve() not in p.parents and p != root.resolve():
        raise ValueError(f"Path escapes the project root: {rel}")
    return p


# ----------------------------------------------------------------------------
# Profile
# ----------------------------------------------------------------------------
def load_profile(root: Path) -> dict:
    pj = root / ".pm" / "profile.json"
    if not pj.exists():
        raise FileNotFoundError(f"No profile at {pj}. Run /pm:profile-setup first.")
    return json.loads(pj.read_text(encoding="utf-8"))


def lang_of(profile: dict) -> str:
    """Locale code of the profile: exact match (pt-BR), else its base language (pt), else English."""
    lang = str(profile.get("language", "en"))
    if lang in MSG:
        return lang
    base = lang.split("-")[0]
    return base if base in MSG else "en"


# ----------------------------------------------------------------------------
# Markdown tables
# ----------------------------------------------------------------------------
class Table:
    def __init__(self, header_idx, cols, sep_idx, row_idx):
        self.header_idx, self.cols, self.sep_idx, self.row_idx = header_idx, cols, sep_idx, row_idx

    def colmap(self, kind):
        out = {}
        for field, names in ALIASES[kind].items():
            for n in names:
                if n in self.cols:
                    out[field] = self.cols.index(n)
                    break
        return out


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def scan_tables(lines):
    tables, cur = [], None
    for idx, line in enumerate(lines):
        s = line.strip()
        if s.startswith("|") and s.endswith("|") and len(s) > 1:
            cells = split_row(s)
            if cur is None:
                cur = Table(idx, [norm(c) for c in cells], None, [])
                tables.append(cur)
            elif cur.sep_idx is None and all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c):
                cur.sep_idx = idx
            else:
                cur.row_idx.append(idx)
        else:
            cur = None
    return [t for t in tables if t.sep_idx is not None]


def find_table(lines, kind):
    for t in scan_tables(lines):
        cm = t.colmap(kind)
        if all(f in cm for f in REQUIRED[kind]):
            return t, cm
    return None, None


def read_rows(path: Path, kind: str):
    if not path.exists():
        return None
    lines = path.read_text(encoding="utf-8").splitlines()
    t, cm = find_table(lines, kind)
    if t is None:
        return []
    rows = []
    for ridx in t.row_idx:
        cells = split_row(lines[ridx])
        cells += [""] * (len(t.cols) - len(cells))
        row = {f: cells[i] for f, i in cm.items()}
        row["_line"] = ridx + 1
        rows.append(row)
    return rows


def generic_tables(path: Path):
    """All tables of a Markdown or CSV file as lists of dicts keyed by the raw header."""
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() == ".csv":
        return [list(csv.DictReader(io.StringIO(text)))]
    lines = text.splitlines()
    out = []
    for t in scan_tables(lines):
        raw = split_row(lines[t.header_idx])
        rows = []
        for ridx in t.row_idx:
            cells = split_row(lines[ridx])
            cells += [""] * (len(raw) - len(cells))
            rows.append(dict(zip(raw, cells)))
        out.append(rows)
    return out


# ----------------------------------------------------------------------------
# Registers: list / add / update
# ----------------------------------------------------------------------------
def register_path(root, profile, kind):
    rel = (profile.get("paths") or {}).get(kind)
    if not rel:
        raise KeyError(f"The profile has no paths.{kind}")
    return safe_path(root, rel)


LEVEL_TXT = {"en": {"critical": "critical", "high": "high", "medium": "medium", "low": "low", "?": "?"},
             "es": {"critical": "crítico", "high": "alto", "medium": "medio", "low": "bajo", "?": "?"}}
CRIT_TAG = {"en": " [CRITICAL PATH]", "es": " [RUTA CRÍTICA]"}


def level(score):
    return None if score is None else "critical" if score >= 15 else "high" if score >= 8 else "medium" if score >= 4 else "low"


def registry_list(root, profile, kind, status=None, open_only=False, owner=None, critical_only=False):
    rows = read_rows(register_path(root, profile, kind), kind)
    if rows is None:
        return {"error": "register not found"}
    out = []
    for r in rows:
        st = norm(r.get("status"))
        if open_only and st in CLOSED[kind]:
            continue
        if status and st != norm(status):
            continue
        if owner and norm(owner) not in norm(r.get("owner")):
            continue
        if critical_only and kind == "dependencies" and norm(r.get("critical")) not in YES:
            continue
        out.append({k: v for k, v in r.items()})
    return {"kind": kind, "count": len(out), "rows": out}


def next_id(kind, rows):
    if kind == "sprints":
        nums = [int(m.group(1)) for r in rows if (m := re.fullmatch(r"Sprint (\d+)", r.get("id", "").strip()))]
        return f"Sprint {(max(nums) + 1) if nums else 1}"
    pre = PREFIX[kind]
    nums = [int(m.group(1)) for r in rows if (m := re.fullmatch(rf"{pre}-(\d+)", r.get("id", "").strip()))]
    return f"{pre}-{(max(nums) + 1) if nums else 1:03d}"


def _warnings_for(kind, row):
    w = []
    need = {"risks": ["risk", "owner", "mitigation", "early_signal", "triggers_on", "next_review"],
            "dependencies": ["need", "from", "unblocks", "status", "escalate_on", "evidence"]}.get(kind, [])
    for f in need:
        if is_empty(row.get(f)):
            w.append(f"missing {f}")
    if kind == "risks":
        try:
            p, i = int(row.get("p")), int(row.get("i"))
            if p * i >= 8 and is_empty(row.get("plan_b")):
                w.append("high/critical risk without plan_b")
        except (TypeError, ValueError):
            w.append("p and i must be integers 1-5")
    if kind == "dependencies" and is_empty(row.get("committed_for")) and is_empty(row.get("escalate_on")):
        w.append("no commitment and no escalation date")
    return w


def registry_add(root, profile, kind, fields, confirm=False):
    path = register_path(root, profile, kind)
    if not path.exists():
        return {"error": f"register not found: {path}"}
    lines = path.read_text(encoding="utf-8").splitlines()
    t, cm = find_table(lines, kind)
    if t is None:
        return {"error": "no matching table in the register"}
    existing = read_rows(path, kind)
    row = {k: clean_cell(v) for k, v in fields.items()}
    row.setdefault("id", next_id(kind, existing))
    if kind == "risks":
        try:
            row["score"] = str(int(row["p"]) * int(row["i"]))
        except (KeyError, ValueError):
            pass
    cells = [""] * len(t.cols)
    for f, i in cm.items():
        cells[i] = row.get(f, "") or "—"
    new_line = "| " + " | ".join(cells) + " |"
    res = {"id": row["id"], "line": new_line, "warnings": _warnings_for(kind, row), "applied": False, "register": str(path)}
    if confirm:
        at = (t.row_idx[-1] if t.row_idx else t.sep_idx) + 1
        lines.insert(at, new_line)
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        res["applied"] = True
    return res


def registry_update(root, profile, kind, row_id, fields, confirm=False):
    path = register_path(root, profile, kind)
    if not path.exists():
        return {"error": f"register not found: {path}"}
    lines = path.read_text(encoding="utf-8").splitlines()
    t, cm = find_table(lines, kind)
    if t is None:
        return {"error": "no matching table in the register"}
    target = None
    for ridx in t.row_idx:
        cells = split_row(lines[ridx])
        if cells and cells[cm["id"]] == row_id:
            target = (ridx, cells + [""] * (len(t.cols) - len(cells)))
    if target is None:
        return {"error": f"{row_id} not found in the open table"}
    ridx, cells = target
    before = {f: cells[i] for f, i in cm.items()}
    changes = {k: clean_cell(v) for k, v in fields.items() if k in cm and k != "id"}
    unknown = [k for k in fields if k not in cm and k != "id"]
    if kind == "dependencies" and "committed_for" in changes:
        old = before.get("committed_for", "")
        if not is_empty(old) and parse_date(old) != parse_date(changes["committed_for"]):
            if "moves" in cm and "moves" not in changes:
                try:
                    changes["moves"] = str(int(before.get("moves") or 0) + 1)
                except ValueError:
                    changes["moves"] = "1"
            if "original_date" in cm and is_empty(before.get("original_date")):
                changes["original_date"] = old
        elif (is_empty(old) and "original_date" in cm and is_empty(before.get("original_date"))
              and norm(changes.get("status") or before.get("status")) not in CLOSED["dependencies"]):
            changes["original_date"] = changes["committed_for"]
    merged = {**before, **changes}
    if kind == "risks" and ("p" in changes or "i" in changes):
        try:
            changes["score"] = merged["score"] = str(int(merged["p"]) * int(merged["i"]))
        except ValueError:
            pass
    for f, v in changes.items():
        cells[cm[f]] = v or "—"
    new_line = "| " + " | ".join(cells) + " |"
    res = {"id": row_id, "before": before, "changes": changes, "line": new_line, "unknown_fields": unknown,
           "warnings": _warnings_for(kind, merged), "applied": False}
    if confirm:
        lines[ridx] = new_line
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        res["applied"] = True
    return res


def log_append(root, profile, target, entry, today=None, confirm=False):
    """Append-only: adds a dated entry at the end of the decision log or the SSOT session log."""
    path = register_path(root, profile, target)
    if not path.exists():
        return {"error": f"file not found: {path}"}
    day = (today or dt.date.today()).isoformat()
    block = f"\n\n### {day}\n\n{entry.strip()}\n"
    res = {"file": str(path), "block": block, "applied": False}
    if confirm:
        with path.open("a", encoding="utf-8") as fh:
            fh.write(block)
        res["applied"] = True
    return res


# ----------------------------------------------------------------------------
# Diagnose (the anticipator)
# ----------------------------------------------------------------------------
def diagnose(root: Path, profile: dict, today: dt.date | None = None) -> dict:
    today = today or dt.date.today()
    L = MSG[lang_of(profile)]
    horizon = int(profile.get("anticipation_horizon_days", 14))
    out = {k: [] for k in ("overdue", "escalate", "coming", "critical", "recurring", "milestones", "calendar", "ceremonies", "defects", "notices", "budget", "delivery", "queue")}
    out["counts"] = {"risks": 0, "dependencies": 0}
    paths = profile.get("paths") or {}

    if paths.get("risks"):
        rows = read_rows(safe_path(root, paths["risks"]), "risks")
        if rows is None:
            out["notices"].append(L["no_register"].format(p=paths["risks"]))
        else:
            out["counts"]["risks"] = len(rows)
            for r in rows:
                rid, st = r.get("id", "?"), norm(r.get("status"))
                if st in CLOSED["risks"] or not rid:
                    continue
                t = (r.get("risk") or "")[:90]
                try:
                    p, i = int(r.get("p", "")), int(r.get("i", ""))
                    score = p * i
                except ValueError:
                    score = None
                if score is not None and str(score) != (r.get("score") or "").strip():
                    out["defects"].append(L["risk_score"].format(id=rid, a=r.get("score"), b=score))
                lvl = level(score) or "?"
                lvl_txt = LEVEL_TXT[lang_of(profile)][lvl]
                for f, label in (("owner", "owner"), ("mitigation", "mitigation"), ("early_signal", "early signal")):
                    if is_empty(r.get(f)):
                        out["defects"].append(L["no_field"].format(id=rid, f=label))
                if lvl in ("critical", "high") and is_empty(r.get("plan_b")):
                    out["defects"].append(L["no_planb"].format(id=rid, lvl=lvl_txt))
                rev = parse_date(r.get("next_review"))
                if rev is None:
                    out["defects"].append(L["no_review"].format(id=rid))
                elif rev < today:
                    out["overdue"].append(L["risk_review_overdue"].format(id=rid, lvl=lvl_txt, d=rev, n=(today - rev).days, t=t))
                trig = parse_date(r.get("triggers_on"))
                if trig and today <= trig <= today + dt.timedelta(days=horizon):
                    out["coming"].append(L["risk_coming"].format(id=rid, lvl=lvl_txt, d=trig, n=(trig - today).days, t=t))
                elif trig and trig < today and st in ("open", "abierto"):
                    out["overdue"].append(L["risk_trigger_past"].format(id=rid, lvl=lvl_txt, d=trig, t=t))
                if st in ("materialized", "materializado"):
                    out["overdue"].append(L["risk_materialized"].format(id=rid, t=t))
                if score is not None and score >= 15:
                    out["critical"].append(f"{rid} ({score}): {t}")

    if paths.get("dependencies"):
        rows = read_rows(safe_path(root, paths["dependencies"]), "dependencies")
        if rows is None:
            out["notices"].append(L["no_register"].format(p=paths["dependencies"]))
        else:
            out["counts"]["dependencies"] = len(rows)
            for r in rows:
                did, st = r.get("id", "?"), norm(r.get("status"))
                if st in CLOSED["dependencies"] or not did:
                    continue
                crit = norm(r.get("critical")) in YES
                m = CRIT_TAG[lang_of(profile)] if crit else ""
                t, f = (r.get("need") or "")[:80], r.get("from", "")
                comm, esc = parse_date(r.get("committed_for")), parse_date(r.get("escalate_on"))
                try:
                    moves = int(r.get("moves") or 0)
                except ValueError:
                    moves = 0
                if comm is None:
                    out["defects"].append(L["dep_nodate"].format(id=did, s=r.get("status"), m=m))
                    if esc is None:
                        out["defects"].append(L["dep_noesc"].format(id=did))
                elif comm < today:
                    out["overdue"].append(L["dep_overdue"].format(id=did, m=m, d=comm, n=(today - comm).days, t=t, f=f))
                elif comm <= today + dt.timedelta(days=3):
                    out["coming"].append(L["dep_due"].format(id=did, m=m, d=comm, n=(comm - today).days, t=t, f=f))
                elif comm <= today + dt.timedelta(days=horizon) and crit:
                    out["coming"].append(L["dep_crit"].format(id=did, m=m, d=comm, t=t, f=f))
                if esc and esc <= today:
                    out["escalate"].append(L["dep_escalate"].format(id=did, m=m, d=esc, t=t, f=f))
                if moves >= 2:
                    out["recurring"].append(L["dep_moves"].format(id=did, n=moves, t=t, f=f))
                if crit and is_empty(r.get("plan")):
                    out["defects"].append(L["dep_noplan"].format(id=did))
                if is_empty(r.get("evidence")):
                    out["defects"].append(L["dep_noev"].format(id=did))

    _queue_flags(root, profile, today, L, out)
    _raci_flags(root, profile, L, out)
    _impediments(root, profile, today, L, out)
    _budget_flags(root, profile, today, L, out)
    _sprint_flags(root, profile, L, out)
    _ceremonies(root, profile, today, L, out)
    _calendar(profile, today, horizon, L, out)
    return out


def _ceremonies(root, profile, today, L, out):
    c = profile.get("ceremonies") or {}

    def latest(folder, pattern):
        if not folder or not pattern:
            return None
        p = safe_path(root, folder)
        if not p.exists():
            return None
        found = []
        for f in p.iterdir():
            m = re.search(pattern, f.name)
            d = parse_date(m.group(1)) if m and m.groups() else None
            if d:
                found.append((d, f.name))
        return sorted(found)

    plans = latest(c.get("planning_dir"), c.get("planning_pattern"))
    revs = latest(c.get("review_dir"), c.get("review_pattern"))
    monday = today - dt.timedelta(days=today.weekday())
    start = parse_date(((profile.get("timeline") or {}).get("start")) or "")
    start_monday = start - dt.timedelta(days=start.weekday()) if start else None
    sprint_weeks = max(1, int(c.get("sprint_weeks", 1) or 1))

    def week_index(m):
        return None if start_monday is None else (m - start_monday).days // 7

    def planning_expected(m):
        i = week_index(m)
        return True if i is None else (i >= 0 and i % sprint_weeks == 0)

    def review_expected(m):
        i = week_index(m)
        return True if i is None else (i >= 0 and i % sprint_weeks == sprint_weeks - 1)

    if plans:
        out["ceremonies"].append(L["last_planning"].format(n=plans[-1][1], d=plans[-1][0]))
        if planning_expected(monday) and today >= monday + dt.timedelta(days=c.get("planning_day", 0)) and plans[-1][0] < monday:
            out["overdue"].append(L["no_planning"].format(d=monday, l=plans[-1][0]))
    elif plans is not None:
        out["notices"].append(L["no_planning_found"])
    if revs:
        out["ceremonies"].append(L["last_review"].format(n=revs[-1][1], d=revs[-1][0]))
    if revs is not None:
        prev = monday - dt.timedelta(days=7)
        if review_expected(prev) and today > prev + dt.timedelta(days=c.get("review_day", 4)) and not any(prev <= d <= prev + dt.timedelta(days=6) for d, _ in revs):
            out["overdue"].append(L["no_review_week"].format(d=prev))
    if plans:
        for idx in [c.get("index")] + list(c.get("extra_indexes") or []):
            if not idx:
                continue
            ip = safe_path(root, idx)
            if not ip.exists():
                out["notices"].append(L["no_index"].format(i=idx))
            elif plans[-1][1] not in ip.read_text(encoding="utf-8"):
                out["defects"].append(L["index_missing"].format(i=idx, p=plans[-1][1]))


def _calendar(profile, today, horizon, L, out):
    cal = profile.get("calendar") or {}
    for h in cal.get("holidays", []):
        d = parse_date(h)
        if d and today <= d <= today + dt.timedelta(days=horizon):
            out["calendar"].append(L["holiday"].format(d=d, n=(d - today).days))
    for b in cal.get("breaks", []):
        s, e = parse_date(b.get("start", "")), parse_date(b.get("end", ""))
        if s and e:
            if s <= today <= e:
                out["calendar"].append(L["break_now"].format(e=e, n=b.get("name", "")))
            elif today < s <= today + dt.timedelta(days=horizon * 2):
                out["calendar"].append(L["break_soon"].format(s=s, e=e, n=(s - today).days, nm=b.get("name", "")))
    for m in profile.get("milestones", []):
        d = parse_date(m.get("date", ""))
        if d and today <= d <= today + dt.timedelta(days=horizon * 2):
            out["milestones"].append(L["ms_soon"].format(n=m.get("name"), d=d, k=(d - today).days, c=m.get("confirms", "?")))
        elif d and d < today and not m.get("done"):
            out["milestones"].append(L["ms_past"].format(n=m.get("name"), d=d))


def render_diagnosis(out, profile, today):
    L = MSG[lang_of(profile)]
    lines = [f"# {L['title']} · {profile.get('product', profile.get('name', ''))} · {today}", "",
             f"{L['stage']}: **{profile.get('current_stage', '?')}** ({L['verify']}).",
             f"{L['read']}: {out['counts']['risks']} · {L['read_d']}: {out['counts']['dependencies']}"]
    for key, title in (("overdue", "overdue"), ("escalate", "escalate"), ("coming", "coming"), ("critical", "critical"),
                       ("recurring", "recurring"), ("milestones", "milestones"), ("calendar", "calendar"),
                       ("ceremonies", "ceremonies"), ("budget", "budget"), ("delivery", "delivery"), ("queue", "queue"),
                       ("defects", "defects"), ("notices", "notices")):
        items = out[key]
        lines += ["", f"## {L[title]} ({len(items)})"] + ([f"- {x}" for x in items] if items else [f"- {L['nothing']}"])
    return "\n".join(lines)


# ----------------------------------------------------------------------------
# Orchestration: skill criteria, run queue, audit
# ----------------------------------------------------------------------------
STAGE_SKILLS = {
    "discover": ["discovery", "market-research"],
    "define": ["definition", "strategy", "project-management", "stakeholders"],
    "plan": ["project-management", "risks", "dependencies", "budget", "capacity-changes", "work-system-setup"],
    "build": ["cadence", "scrum", "risks", "dependencies", "quality-launch"],
    "validate": ["quality-launch", "stakeholders", "records"],
    "launch": ["quality-launch", "go-to-market", "app-lifecycle", "risks"],
    "operate": ["measure-operate", "analytics"],
}
STAGE_ALIASES = {"descubrir": "discover", "definir": "define", "planear": "plan", "construir": "build",
                 "validar": "validate", "lanzar": "launch", "operar": "operate"}
CLOSING_HEADINGS = ("how you can tell it worked", "cómo saber que funcionó")


def plugin_root():
    return Path(__file__).resolve().parents[2]


def skills_dir():
    return plugin_root() / "skills"


def known_skills():
    d = skills_dir()
    return sorted(p.name for p in d.iterdir() if (p / "SKILL.md").exists()) if d.exists() else []


def skill_criteria(skill, locale=None):
    """The closing criteria of a skill: the bullets under its final 'How you can tell it worked' section."""
    if not re.fullmatch(r"[a-z0-9-]+", skill or ""):
        return {"error": "invalid skill name"}
    candidates = []
    if locale:
        candidates += [plugin_root() / "locales" / locale / "skills" / skill / "SKILL.md",
                       plugin_root() / locale / "skills" / skill / "SKILL.md"]
    candidates.append(skills_dir() / skill / "SKILL.md")
    path = next((c for c in candidates if c.exists()), None)
    if path is None:
        return {"error": f"skill not found: {skill}", "known": known_skills()}
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("## ") and norm(l[3:]) in CLOSING_HEADINGS), None)
    if start is None:
        return {"skill": skill, "criteria": [], "note": "no closing section", "path": str(path)}
    crit = []
    for l in lines[start + 1:]:
        if l.startswith("## "):
            break
        s = l.strip()
        if s.startswith(("- ", "* ")):
            crit.append(s[2:].strip())
        elif crit and s and not s.startswith(("-", "*")) and l.startswith("  "):
            crit[-1] += " " + s
    return {"skill": skill, "criteria": crit, "path": str(path)}


def _queue_rows(root, profile):
    rows = _optional_rows(root, profile, "queue")
    return rows


def _wip_limit(profile):
    return int((profile.get("orchestration") or {}).get("wip_limit", 3))


def queue_next(root, profile):
    rows = _queue_rows(root, profile)
    if rows is None:
        return {"error": "the profile has no paths.queue or the file is missing"}
    status = {r["id"]: norm(r.get("status")) for r in rows}
    running = [r for r in rows if norm(r.get("status")) in ("running", "en ejecución")]
    limit = _wip_limit(profile)
    out = {"running": [r["id"] for r in running], "wip_limit": limit}
    if len(running) >= limit:
        out["next"], out["reason"] = None, f"WIP limit reached ({len(running)}/{limit}); close something first"
        return out
    for r in rows:
        if norm(r.get("status")) not in ("queued", "en cola"):
            continue
        deps = [d.strip() for d in re.split(r"[,; ]+", r.get("depends_on") or "") if re.fullmatch(r"Q-\d+", d.strip())]
        open_deps = [d for d in deps if status.get(d) not in ("closed", "cerrado", "skipped", "omitido")]
        if open_deps:
            continue
        out["next"] = {k: v for k, v in r.items() if k != "_line"}
        out["criteria"] = skill_criteria((r.get("skill") or "").strip().lstrip("/").replace("pm:", ""))
        out["reason"] = "first Queued item whose dependencies are closed"
        return out
    out["next"], out["reason"] = None, "no Queued item is runnable (empty queue or open dependencies)"
    return out


def audit_queue(root, profile, today=None):
    today = today or dt.date.today()
    rows = _queue_rows(root, profile)
    if rows is None:
        return {"error": "the profile has no paths.queue or the file is missing"}
    lang = lang_of(profile)
    L = MSG[lang]
    findings = []
    known = set(known_skills())
    ids = {r["id"]: r for r in rows}
    stale_days = int((profile.get("orchestration") or {}).get("stale_days", 3))

    def add(sev, key, **kw):
        findings.append({"severity": sev, "text": L[key].format(**kw)})

    running = 0
    for r in rows:
        rid, sk = r.get("id", "?"), (r.get("skill") or "").strip().lstrip("/").replace("pm:", "")
        st = norm(r.get("status"))
        if sk and known and sk not in known:
            add("high", "q_unknown", id=rid, s=sk)
        if st in ("running", "en ejecución"):
            running += 1
            started = parse_date(r.get("started_on"))
            if started is None:
                add("medium", "q_dates", id=rid, s=sk, what="started")
            elif (today - started).days > stale_days:
                add("medium", "q_stale", id=rid, s=sk, d=started, n=(today - started).days)
        if st in ("closed", "cerrado"):
            if is_empty(r.get("evidence")):
                add("high", "q_noev", id=rid, s=sk)
            if parse_date(r.get("closed_on")) is None:
                add("medium", "q_dates", id=rid, s=sk, what="closed")
            for d in re.findall(r"Q-\d+", r.get("depends_on") or ""):
                dep = ids.get(d)
                if dep is not None and norm(dep.get("status")) not in ("closed", "cerrado", "skipped", "omitido"):
                    add("high", "q_dep", id=rid, s=sk, dep=d)
        if st in ("skipped", "omitido") and is_empty(r.get("evidence")):
            add("medium", "q_skip", id=rid, s=sk)
        if st in ("blocked", "bloqueado") and is_empty(r.get("depends_on")) and is_empty(r.get("evidence")):
            add("medium", "q_block", id=rid, s=sk)
    limit = _wip_limit(profile)
    if running > limit:
        add("medium", "q_wip", n=running, k=limit)
    stage = norm(profile.get("current_stage"))
    stage = STAGE_ALIASES.get(stage, stage)
    present = {(r.get("skill") or "").strip().lstrip("/").replace("pm:", "") for r in rows}
    for need in STAGE_SKILLS.get(stage, []):
        if need not in present:
            add("low", "q_stage", st=stage, s=need)
    order = {"high": 0, "medium": 1, "low": 2}
    findings.sort(key=lambda f: order[f["severity"]])
    counts = {s: sum(1 for f in findings if f["severity"] == s) for s in order}
    return {"findings": findings, "counts": counts, "items": len(rows), "ok": not findings}


def _queue_flags(root, profile, today, L, out):
    if not (profile.get("paths") or {}).get("queue"):
        return
    a = audit_queue(root, profile, today)
    if "error" in a:
        out["notices"].append(L["no_register"].format(p=(profile.get("paths") or {}).get("queue")))
        return
    out["queue"].extend(f["text"] for f in a["findings"])
    n = queue_next(root, profile)
    if n.get("next"):
        out["queue"].append(L["q_next"].format(id=n["next"]["id"], s=n["next"].get("skill")))


# ----------------------------------------------------------------------------
# RACI matrix
# ----------------------------------------------------------------------------
_RACI_CELL = re.compile(r"^[RACI/,&\s\-—]*$")


def _raci_parse(root, profile):
    rel = (profile.get("paths") or {}).get("raci")
    if not rel:
        return None, "the profile has no paths.raci"
    path = safe_path(root, rel)
    if not path.exists():
        return None, f"file not found: {rel}"
    for rows in generic_tables(path):
        if not rows:
            continue
        cols = list(rows[0].keys())
        if len(cols) < 3:
            continue
        cells = [(r.get(c) or "").strip().upper() for r in rows for c in cols[1:]]
        if cells and sum(1 for c in cells if _RACI_CELL.match(c)) / len(cells) >= 0.8:
            return {"item_col": cols[0], "roles": cols[1:], "rows": rows}, None
    return None, "no RACI table found (first column = deliverable or decision, other columns = roles, cells = R, A, C, I)"


def _letters(cell):
    return {ch for ch in (cell or "").upper() if ch in "RACI"}


def raci_check(root, profile):
    tab, err = _raci_parse(root, profile)
    if err:
        return {"error": err}
    issues, per_role = [], {r: {"R": 0, "A": 0, "C": 0, "I": 0} for r in tab["roles"]}
    for row in tab["rows"]:
        name = (row.get(tab["item_col"]) or "?").strip()
        a_roles = []
        r_count = 0
        for role in tab["roles"]:
            ls = _letters(row.get(role))
            for ch in ls:
                per_role[role][ch] += 1
            if "A" in ls:
                a_roles.append(role)
            if "R" in ls:
                r_count += 1
        if len(a_roles) != 1:
            issues.append({"row": name, "problem": "accountable", "count": len(a_roles), "roles": a_roles})
        if r_count == 0 and not any("A" in _letters(row.get(r)) and "R" in _letters(row.get(r)) for r in tab["roles"]):
            issues.append({"row": name, "problem": "no_responsible"})
    for role, c in per_role.items():
        if not any(c.values()):
            issues.append({"role": role, "problem": "idle"})
        if c["A"] > max(5, 0.6 * len(tab["rows"])):
            issues.append({"role": role, "problem": "overloaded", "accountable_rows": c["A"]})
    return {"rows": len(tab["rows"]), "roles": tab["roles"], "per_role": per_role, "issues": issues, "ok": not issues}


def raci_who(root, profile, query):
    tab, err = _raci_parse(root, profile)
    if err:
        return {"error": err}
    q = norm(query)
    out = []
    for row in tab["rows"]:
        name = (row.get(tab["item_col"]) or "").strip()
        if q and q not in norm(name):
            continue
        by = {"accountable": [], "responsible": [], "consulted": [], "informed": []}
        for role in tab["roles"]:
            ls = _letters(row.get(role))
            for ch, key in (("A", "accountable"), ("R", "responsible"), ("C", "consulted"), ("I", "informed")):
                if ch in ls:
                    by[key].append(role)
        out.append({"item": name, **by, "address_first": (by["accountable"] or by["responsible"] or ["?"])[0]})
    return {"query": query, "matches": out}


def _raci_flags(root, profile, L, out):
    if not (profile.get("paths") or {}).get("raci"):
        return
    r = raci_check(root, profile)
    if "error" in r:
        out["notices"].append(r["error"])
        return
    for i in r["issues"]:
        if i["problem"] == "accountable":
            out["defects"].append(L["raci_noa"].format(r=i["row"], n=i["count"]))
        elif i["problem"] == "no_responsible":
            out["defects"].append(L["raci_nor"].format(r=i["row"]))
        elif i["problem"] == "idle":
            out["defects"].append(L["raci_idle"].format(r=i["role"]))
        elif i["problem"] == "overloaded":
            out["defects"].append(L["raci_heavy"].format(r=i["role"], n=i["accountable_rows"]))


# ----------------------------------------------------------------------------
# Budget, sprints, impediments
# ----------------------------------------------------------------------------
def num(v):
    s = re.sub(r"[^0-9.\-]", "", (v or "").replace(",", ""))
    try:
        return float(s) if s not in ("", "-", ".") else 0.0
    except ValueError:
        return 0.0


def numopt(v):
    """Like num, but an empty cell, a dash or a placeholder is None (unknown), not zero."""
    s = (v or "").strip()
    if norm(s) in ("", "—", "-", "n/a", "tbd") or s.startswith("["):
        return None
    return num(s)


def _optional_rows(root, profile, kind):
    rel = (profile.get("paths") or {}).get(kind)
    if not rel:
        return None
    return read_rows(safe_path(root, rel), kind)


def budget_summary(root, profile, today=None, percent_complete=None):
    """Planned / committed / spent / forecast by phase, spend vs elapsed time, and a simple earned-value view."""
    today = today or dt.date.today()
    rows = _optional_rows(root, profile, "budget")
    if rows is None:
        return {"error": "the profile has no paths.budget or the file is missing"}
    rows = [r for r in rows if norm(r.get("status")) not in CLOSED["budget"]]
    tot = {k: sum(num(r.get(k)) for r in rows) for k in ("planned", "committed", "spent", "forecast")}
    if tot["forecast"] == 0:
        tot["forecast"] = max(tot["planned"], tot["committed"], tot["spent"])
    phases = {}
    for r in rows:
        ph = (r.get("phase") or "—").strip() or "—"
        d = phases.setdefault(ph, {"planned": 0.0, "committed": 0.0, "spent": 0.0, "forecast": 0.0})
        for k in d:
            d[k] += num(r.get(k))
    tl = profile.get("timeline") or {}
    start, end = parse_date(tl.get("start", "")), parse_date(tl.get("end", ""))
    elapsed = None
    if start and end and end > start:
        elapsed = max(0.0, min(1.0, (today - start).days / (end - start).days))
    spent_pct = round(100 * tot["spent"] / tot["planned"], 1) if tot["planned"] else None
    out = {"currency": tl.get("currency"), "totals": tot, "variance": round(tot["planned"] - tot["forecast"], 2),
           "spent_percent": spent_pct, "elapsed_percent": None if elapsed is None else round(100 * elapsed, 1), "by_phase": phases}
    if percent_complete is None:
        try:
            boards = progress_read(root, profile)["boards"]
            vals = [b["percent_done"] for b in boards if b.get("percent_done") is not None]
            percent_complete = sum(vals) / len(vals) if vals else None
        except Exception:  # noqa: BLE001
            percent_complete = None
    out["percent_complete"] = percent_complete
    if percent_complete is not None and tot["planned"]:
        ev = tot["planned"] * percent_complete / 100
        out["earned_value"] = round(ev, 2)
        if tot["spent"]:
            out["cpi"] = round(ev / tot["spent"], 2)
        if elapsed:
            out["spi"] = round(ev / (tot["planned"] * elapsed), 2)
    return out


def _budget_flags(root, profile, today, L, out):
    if not (profile.get("paths") or {}).get("budget"):
        return
    s = budget_summary(root, profile, today)
    if "error" in s:
        out["notices"].append(L["no_register"].format(p=(profile.get("paths") or {}).get("budget")))
        return
    t = s["totals"]
    if t["planned"] and t["forecast"] > t["planned"]:
        d = round(t["forecast"] - t["planned"], 2)
        out["budget"].append(L["bud_over"].format(f=t["forecast"], p=t["planned"], d=d, pc=round(100 * d / t["planned"], 1)))
    if s["spent_percent"] is not None and s["elapsed_percent"] is not None and s["spent_percent"] - s["elapsed_percent"] > 10:
        out["budget"].append(L["bud_ahead"].format(s=s["spent_percent"], e=s["elapsed_percent"]))
    if s.get("cpi") is not None and s["cpi"] < 0.9:
        out["budget"].append(L["bud_cpi"].format(v=s["cpi"]))
    if s.get("spi") is not None and s["spi"] < 0.9:
        out["budget"].append(L["bud_spi"].format(v=s["spi"]))


def sprint_metrics(root, profile):
    rows = _optional_rows(root, profile, "sprints")
    if rows is None:
        return {"error": "the profile has no paths.sprints or the file is missing"}
    items, vel = [], []
    for r in rows:
        cap, com, done = num(r.get("capacity")), num(r.get("committed")), numopt(r.get("completed"))
        items.append({"sprint": r.get("id"), "capacity": cap, "committed": com, "completed": done, "in_progress": done is None,
                      "over_capacity": bool(cap and com > cap),
                      "commitment_accuracy": round(100 * done / com, 1) if (com and done is not None) else None,
                      "carried_over": num(r.get("carried_over")), "health": r.get("health")})
        if done is not None:
            vel.append(done)
    out = {"sprints": items, "velocity": vel}
    if vel:
        avg = round(sum(vel) / len(vel), 1)
        out["average_velocity"] = avg
        out["trend"] = "up" if len(vel) > 1 and vel[-1] > avg else "down" if len(vel) > 1 and vel[-1] < avg else "flat"
    return out


def _sprint_flags(root, profile, L, out):
    if not (profile.get("paths") or {}).get("sprints"):
        return
    m = sprint_metrics(root, profile)
    if "error" in m:
        out["notices"].append(L["no_register"].format(p=(profile.get("paths") or {}).get("sprints")))
        return
    for s in m["sprints"]:
        if s["over_capacity"]:
            out["delivery"].append(L["sp_over"].format(id=s["sprint"], c=s["committed"], k=s["capacity"]))
        if s["commitment_accuracy"] is not None and s["commitment_accuracy"] < 80 and s["completed"] is not None:
            out["delivery"].append(L["sp_acc"].format(id=s["sprint"], a=s["commitment_accuracy"], d=s["completed"], c=s["committed"]))
    if m.get("trend") in ("up", "down"):
        out["delivery"].append(L["sp_trend"].format(v=m["trend"], l=m["velocity"][-1], a=m["average_velocity"]))


def _impediments(root, profile, today, L, out):
    if not (profile.get("paths") or {}).get("impediments"):
        return
    rows = _optional_rows(root, profile, "impediments")
    if rows is None:
        out["notices"].append(L["no_register"].format(p=(profile.get("paths") or {}).get("impediments")))
        return
    for r in rows:
        iid, st = r.get("id", "?"), norm(r.get("status"))
        t = (r.get("impediment") or "")[:80]
        if st in ("resolved", "resuelto") and is_empty(r.get("resolved_on")):
            out["defects"].append(L["imp_noresolved"].format(id=iid))
        if st in CLOSED["impediments"] or not iid:
            continue
        if is_empty(r.get("owner")):
            out["defects"].append(L["imp_noowner"].format(id=iid))
        raised, esc = parse_date(r.get("raised_on")), parse_date(r.get("escalated_on"))
        if st in ("open", "abierto") and raised and not esc and (today - raised).days >= 1:
            out["delivery"].append(L["imp_escalate"].format(id=iid, n=(today - raised).days, t=t))
        if st in ("escalated", "escalado") and esc and (today - esc).days >= 2:
            out["delivery"].append(L["imp_stuck"].format(id=iid, n=(today - esc).days, t=t))


# ----------------------------------------------------------------------------
# Meetings
# ----------------------------------------------------------------------------
def _ledger_path(root):
    return root / ".pm" / "meetings_ledger.json"


def _load_ledger(root):
    p = _ledger_path(root)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def meetings_scan(root, profile, since_days=14, today=None):
    today = today or dt.date.today()
    root = root.resolve()
    rel = (profile.get("paths") or {}).get("meetings_dir")
    if not rel:
        return {"error": "the profile has no paths.meetings_dir"}
    folder = safe_path(root, rel)
    if not folder.exists():
        return {"error": f"folder not found: {folder}"}
    ledger, out = _load_ledger(root), []
    for f in sorted(folder.rglob("*")):
        if f.suffix.lower() not in (".md", ".txt", ".markdown") or not f.is_file():
            continue
        d = parse_date(f.name) or dt.date.fromtimestamp(f.stat().st_mtime)
        if (today - d).days > since_days:
            continue
        rel_f = str(f.relative_to(root)).replace("\\", "/")
        out.append({"path": rel_f, "date": d.isoformat(), "bytes": f.stat().st_size, "processed": rel_f in ledger,
                    "processed_on": (ledger.get(rel_f) or {}).get("on")})
    out.sort(key=lambda x: x["date"])
    return {"count": len(out), "unprocessed": sum(1 for x in out if not x["processed"]), "meetings": out}


def meetings_read(root, rel, max_chars=60000):
    p = safe_path(root, rel)
    if not p.exists():
        return {"error": f"file not found: {rel}"}
    text = p.read_text(encoding="utf-8", errors="replace")
    return {"path": rel, "truncated": len(text) > max_chars, "text": text[:max_chars],
            "guide": ("Extract with a citation (quote + location): decisions (what, who decided, date), actions "
                      "(owner, date), new risks, new dependencies, assumptions and scope changes. Never invent owners "
                      "or dates: what was not said becomes an open question. Then use registry_add / log_append "
                      "(preview first) and finish with meetings_log.")}


def meetings_log(root, rel, summary, counts=None, today=None, confirm=False):
    p = safe_path(root, rel)
    if not p.exists():
        return {"error": f"file not found: {rel}"}
    ledger = _load_ledger(root)
    entry = {"on": (today or dt.date.today()).isoformat(), "summary": clean_cell(summary)[:500], "counts": counts or {}}
    res = {"path": rel, "entry": entry, "applied": False}
    if confirm:
        lp = _ledger_path(root)
        lp.parent.mkdir(parents=True, exist_ok=True)
        ledger[rel] = entry
        lp.write_text(json.dumps(ledger, ensure_ascii=False, indent=2), encoding="utf-8")
        res["applied"] = True
    return res


# ----------------------------------------------------------------------------
# Progress boards and deliverables matrix
# ----------------------------------------------------------------------------
def _status_col(rows):
    if not rows:
        return None
    for k in rows[0]:
        if norm(k) in ("status", "estado", "state", "estatus"):
            return k
    return None


def _summarize(rows):
    col = _status_col(rows)
    if col is None:
        return {"rows": len(rows), "status_column": None}
    counts = {}
    for r in rows:
        counts[(r.get(col) or "—").strip()] = counts.get((r.get(col) or "—").strip(), 0) + 1
    done = sum(n for s, n in counts.items() if any(w in norm(s) for w in DONE_WORDS))
    return {"rows": len(rows), "status_column": col, "by_status": counts, "done": done,
            "percent_done": round(100 * done / len(rows), 1) if rows else None}


def progress_read(root, profile):
    boards = (profile.get("paths") or {}).get("progress_boards") or []
    out = []
    for rel in boards:
        p = safe_path(root, rel)
        if not p.exists():
            out.append({"board": rel, "error": "not found"})
            continue
        tabs = generic_tables(p)
        rows = [r for t in tabs for r in t]
        out.append({"board": rel, **_summarize(rows)})
    return {"boards": out}


def matrix_read(root, profile, limit=200):
    rel = (profile.get("paths") or {}).get("deliverables_matrix")
    if not rel:
        return {"error": "the profile has no paths.deliverables_matrix"}
    p = safe_path(root, rel)
    if not p.exists():
        return {"error": f"file not found: {rel}"}
    rows = [r for t in generic_tables(p) for r in t]
    return {"matrix": rel, **_summarize(rows), "returned": min(limit, len(rows)), "rows": rows[:limit]}


# ----------------------------------------------------------------------------
# Weekly bundle
# ----------------------------------------------------------------------------
def weekly_data(root, profile, today=None):
    today = today or dt.date.today()
    monday = today - dt.timedelta(days=today.weekday())
    diag = diagnose(root, profile, today)
    data = {"week": {"monday": monday.isoformat(), "friday": (monday + dt.timedelta(days=4)).isoformat()},
            "counts": diag["counts"], "overdue": diag["overdue"], "escalate": diag["escalate"], "coming": diag["coming"],
            "critical_risks": diag["critical"], "recurring_dependencies": diag["recurring"], "milestones": diag["milestones"],
            "calendar": diag["calendar"], "defects": diag["defects"]}
    try:
        data["progress"] = progress_read(root, profile)["boards"]
    except Exception as e:  # noqa: BLE001
        data["progress"] = [{"error": str(e)}]
    data["budget_flags"], data["delivery_flags"], data["queue_flags"] = diag["budget"], diag["delivery"], diag["queue"]
    for key, fn in (("budget_summary", lambda: budget_summary(root, profile, today)), ("sprint_metrics", lambda: sprint_metrics(root, profile))):
        try:
            data[key] = fn()
        except Exception as e:  # noqa: BLE001
            data[key] = {"error": str(e)}
    try:
        data["open_impediments"] = registry_list(root, profile, "impediments", open_only=True)["rows"]
    except Exception as e:  # noqa: BLE001
        data["open_impediments"] = {"error": str(e)}
    try:
        m = meetings_scan(root, profile, since_days=7, today=today)
        data["meetings_last_7_days"] = m.get("meetings", []) if "error" not in m else m
    except Exception as e:  # noqa: BLE001
        data["meetings_last_7_days"] = {"error": str(e)}
    data["note"] = ("Raw facts for the weekly report. Compose it with /pm:stakeholders (structure and voice) and /pm:cadence "
                    "(traffic-light criteria). The traffic light is proposed by you and decided by the user. Draft only.")
    return data


# ----------------------------------------------------------------------------
# Locales: a language is a folder locales/<code>/ with a runtime.json (no code change needed)
# ----------------------------------------------------------------------------
def load_locales(base):
    """Merge every <base>/<code>/runtime.json into the message catalogs and the header aliases.

    runtime.json keys: messages, aliases{kind{field:[names]}}, level_names, critical_tag,
    closed_statuses{kind:[...]}, yes_words, done_words. Missing keys fall back to English.
    Returns the list of language codes loaded.
    """
    loaded = []
    base = Path(base)
    if not base.exists():
        return loaded
    for rt in sorted(base.glob("*/runtime.json")):
        lang = rt.parent.name
        try:
            data = json.loads(rt.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        cat = dict(MSG.get(lang) or MSG["en"])
        cat.update({k: v for k, v in (data.get("messages") or {}).items() if k in MSG["en"] and isinstance(v, str) and v})
        MSG[lang] = cat
        for kind, fields in (data.get("aliases") or {}).items():
            if kind not in ALIASES:
                continue
            for field, names in fields.items():
                lst = ALIASES[kind].setdefault(field, [])
                for n in names:
                    n = norm(n)
                    if n and n not in lst:
                        lst.append(n)
        if data.get("level_names"):
            LEVEL_TXT[lang] = {**LEVEL_TXT["en"], **data["level_names"]}
        if data.get("critical_tag"):
            CRIT_TAG[lang] = data["critical_tag"]
        for kind, names in (data.get("closed_statuses") or {}).items():
            if kind in CLOSED:
                CLOSED[kind] |= {norm(n) for n in names}
        YES.update(norm(w) for w in data.get("yes_words") or [])
        DONE_WORDS.update(norm(w) for w in data.get("done_words") or [])
        loaded.append(lang)
    return loaded


def _default_locales():
    import os
    for d in (plugin_root() / "locales", os.environ.get("PM_LOCALES_DIR")):
        if d:
            load_locales(d)


_default_locales()
