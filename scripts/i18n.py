#!/usr/bin/env python3
"""i18n.py - localization framework for the pm skills (standard library only, no network).

English under skills/ is the source. A locale lives in locales/<lang>/ and holds:
  skills/        the translated files, same relative paths as skills/
  runtime.json   texts and register headers the MCP server and scripts use (see `init`)
  glossary.json  term -> translation, given to translators
  meta.json      name, closing heading text, status
  manifest.json  hash of each English source file at the moment it was translated (`stamp`)

Commands
  list                        locales found
  init <lang> [--name NAME] [--closing "..."]   create the locale skeleton (runtime.json filled with English to translate)
  status <lang>               translated / missing / stale (source changed since `stamp`) / extra
  tasks <lang> [--batch-kb N] translation work packages (missing + stale files, with rules and glossary), as JSON;
                              --include-unstamped also plans files never stamped
  check <lang>                structure checks of translated files (closing section, commands, paths, placeholders, headers)
  stamp <lang>                mark every translated file as up to date with the current English
  install <lang> --dest DIR   build a localized skills folder: English with translated files laid over it

Exit code 1 when `check` finds problems, or `status --strict` finds missing or stale files.
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SRC = REPO / "skills"
sys.path.insert(0, str(REPO / "mcp" / "pm_registry"))
import core  # noqa: E402

TEXT_EXT = {".md", ".json"}
CLOSING_DEFAULT = {"en": "How you can tell it worked", "es": "Cómo saber que funcionó"}
RULES = [
    "Natural, professional prose in the target language; keep structure, tables, lists, formulas, numbers and examples; do not summarize, drop or add content.",
    "Keep unchanged: skill names and /pm: commands, file names and paths, JSON keys, profile keys, MCP tool names, script names, code and command lines, frontmatter keys, the `name:` value, identifiers (R-001, Q-001), evidence levels E0-E3.",
    "Frontmatter: keep ---/name:/description:/---; translate only the description (<= 1024 characters, double quotes).",
    "The final section heading of every SKILL.md and reference must be the locale's closing heading (see meta.json).",
    "Keep {{PROJECT_NAME}}, {{DATE}} and every other {{placeholder}} exactly.",
    "Register templates: translate table headers exactly as listed in runtime.json aliases, because software parses them.",
    "No URLs, no vendor, person or company names.",
]


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def locale_dir(lang: str) -> Path:
    for c in (REPO / "locales" / lang, REPO / lang):
        if (c / "skills").exists():
            return c
    return REPO / "locales" / lang


def source_files():
    """Text files to translate. Anything under a scripts/ folder (code and its sample data) is never translated."""
    return sorted(p for p in SRC.rglob("*") if p.is_file() and p.suffix in TEXT_EXT and "scripts" not in p.relative_to(SRC).parts)


def rel(p: Path) -> str:
    return p.relative_to(SRC).as_posix()


def load_json(p: Path, default):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def state(lang: str):
    loc = locale_dir(lang)
    man = load_json(loc / "manifest.json", {}).get("source_hashes", {})
    rows = {"translated": [], "missing": [], "stale": [], "unstamped": [], "extra": []}
    tdir = loc / "skills"
    for s in source_files():
        r = rel(s)
        t = tdir / r
        if not t.exists():
            rows["missing"].append(r)
        elif r not in man:
            rows["unstamped"].append(r)
        elif man[r] != sha(s):
            rows["stale"].append(r)
        else:
            rows["translated"].append(r)
    if tdir.exists():
        src = {rel(s) for s in source_files()}
        for t in tdir.rglob("*"):
            if t.is_file() and t.suffix in TEXT_EXT and t.relative_to(tdir).as_posix() not in src:
                rows["extra"].append(t.relative_to(tdir).as_posix())
    return loc, rows


def cmd_list(_):
    base = REPO / "locales"
    found = sorted(p.name for p in base.iterdir() if p.is_dir() and not p.name.startswith("_")) if base.exists() else []
    legacy = [p.name for p in REPO.iterdir() if p.is_dir() and (p / "skills").exists() and p.name not in ("skills", "locales")]
    print("locales:", ", ".join(found + legacy) or "none")


def cmd_init(a):
    loc = REPO / "locales" / a.lang
    if loc.exists():
        sys.exit(f"{loc} already exists")
    (loc / "skills").mkdir(parents=True)
    en = core.MSG["en"]
    runtime = {
        "_help": "Translate the values. Keys stay. `aliases` lists the column header names accepted per register field (lowercase); keep the English ones and add yours.",
        "messages": en,
        "aliases": {kind: {field: list(names) for field, names in fields.items()} for kind, fields in core.ALIASES.items()},
        "level_names": {"critical": "critical", "high": "high", "medium": "medium", "low": "low", "?": "?"},
        "critical_tag": " [CRITICAL PATH]",
        "closed_statuses": {k: sorted(v) for k, v in core.CLOSED.items()},
        "yes_words": sorted(core.YES),
        "done_words": sorted(core.DONE_WORDS),
    }
    (loc / "runtime.json").write_text(json.dumps(runtime, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (loc / "glossary.json").write_text(json.dumps({"risk": "", "dependency": "", "stakeholder": "", "sprint": "", "backlog": "", "milestone": ""}, indent=2) + "\n", encoding="utf-8")
    (loc / "meta.json").write_text(json.dumps({"locale": a.lang, "name": a.name or a.lang, "closing_heading": a.closing or "", "status": "skeleton"}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (loc / "manifest.json").write_text(json.dumps({"source_hashes": {}}, indent=2) + "\n", encoding="utf-8")
    print(f"Created {loc}. Next: translate runtime.json, fill meta.json closing_heading, then `tasks {a.lang}`.")


def cmd_status(a):
    loc, rows = state(a.lang)
    total = len(source_files())
    print(f"locale {a.lang} ({loc})")
    for k in ("translated", "stale", "unstamped", "missing", "extra"):
        print(f"  {k:<11} {len(rows[k]):>4}")
    print(f"  source files {total}; coverage {100 * (len(rows['translated']) + len(rows['stale']) + len(rows['unstamped'])) // max(total, 1)}%")
    if a.verbose:
        for k in ("stale", "missing", "extra"):
            for r in rows[k]:
                print(f"    {k}: {r}")
    if a.strict and (rows["missing"] or rows["stale"]):
        sys.exit(1)


def cmd_tasks(a):
    loc, rows = state(a.lang)
    todo = rows["missing"] + rows["stale"] + (rows["unstamped"] if a.include_unstamped else [])
    meta = load_json(loc / "meta.json", {})
    batches, cur, size = [], [], 0
    for r in todo:
        k = (SRC / r).stat().st_size
        if cur and size + k > a.batch_kb * 1024:
            batches.append({"files": cur, "kb": size // 1024})
            cur, size = [], 0
        cur.append({"source": f"skills/{r}", "target": f"{loc.relative_to(REPO).as_posix()}/skills/{r}", "reason": "missing" if r in rows["missing"] else "stale"})
        size += k
    if cur:
        batches.append({"files": cur, "kb": size // 1024})
    for i, b in enumerate(batches, 1):
        b["id"] = i
    print(json.dumps({"locale": a.lang, "closing_heading": meta.get("closing_heading") or CLOSING_DEFAULT.get(a.lang, ""),
                      "glossary": load_json(loc / "glossary.json", {}), "rules": RULES, "batches": batches, "files": len(todo)}, ensure_ascii=False, indent=2))


def frontmatter(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    return m.group(1) if m else None


def sets(text):
    return {
        "commands": set(re.findall(r"/pm:[a-z-]+", text)),
        "paths": set(re.findall(r"`((?:references|assets|scripts)/[\w./-]+)`", text)),
        "placeholders": set(re.findall(r"\{\{[A-Za-z_]+\}\}", text)),
    }


def register_kind(text):
    lines = [l for l in text.splitlines() if l.strip().startswith("|")]
    if len(lines) < 2:
        return None
    header = [core.norm(c) for c in lines[0].strip().strip("|").split("|")]
    for kind, fields in core.ALIASES.items():
        cols = {f for f, names in fields.items() if any(n in header for n in names)}
        if all(f in cols for f in core.REQUIRED[kind]):
            return kind
    return None


def cmd_check(a):
    loc, rows = state(a.lang)
    tdir = loc / "skills"
    meta = load_json(loc / "meta.json", {})
    closing = (meta.get("closing_heading") or CLOSING_DEFAULT.get(a.lang) or "").strip()
    problems = []
    if not closing:
        problems.append("meta.json: closing_heading is empty")
    runtime = load_json(loc / "runtime.json", None)
    if runtime is None and a.lang not in core.MSG:
        problems.append("runtime.json missing: the MCP server will fall back to English for messages and headers")
    for r in rows["translated"] + rows["stale"] + rows["unstamped"]:
        s, t = SRC / r, tdir / r
        st, tt = s.read_text(encoding="utf-8"), t.read_text(encoding="utf-8")
        if t.suffix == ".json":
            try:
                sj, tj = json.loads(st), json.loads(tt)
                if isinstance(sj, dict) and isinstance(tj, dict) and set(sj) != set(tj):
                    problems.append(f"{r}: JSON top-level keys differ from the source")
            except json.JSONDecodeError as e:
                problems.append(f"{r}: invalid JSON ({e})")
            continue
        base = r.split("/")[-1]
        is_ref = "/references/" in f"/{r}" or base == "SKILL.md"
        if is_ref and closing:
            lines = [l.strip() for l in tt.splitlines() if l.startswith("## ")]
            if not lines or core.norm(lines[-1][3:]) != core.norm(closing):
                problems.append(f"{r}: last section is not «{closing}»")
        if base == "SKILL.md":
            fm = frontmatter(tt)
            if fm is None:
                problems.append(f"{r}: no frontmatter")
            else:
                name = re.search(r"^name:\s*(.+)$", fm, re.M)
                if not name or name.group(1).strip() != r.split("/")[0]:
                    problems.append(f"{r}: name does not equal the folder")
                d = re.search(r"^description:\s*\"(.*)\"\s*$", fm, re.M)
                if not d or not 1 <= len(d.group(1)) <= 1024:
                    problems.append(f"{r}: description missing, unquoted or over 1024 characters")
        a1, b1 = sets(st), sets(tt)
        for k in ("commands", "paths", "placeholders"):
            if a1[k] != b1[k]:
                problems.append(f"{r}: {k} differ (only in source: {sorted(a1[k] - b1[k])[:3]}; only in translation: {sorted(b1[k] - a1[k])[:3]})")
        ks = register_kind(st)
        if ks and register_kind(tt) != ks:
            problems.append(f"{r}: register table header is no longer recognized as «{ks}» (translate headers exactly as the aliases)")
    for p in problems:
        print("PROBLEM:", p)
    print(f"\n{len(problems)} problem(s) in {len(rows['translated']) + len(rows['stale']) + len(rows['unstamped'])} translated files.")
    sys.exit(1 if problems else 0)


def cmd_stamp(a):
    loc, rows = state(a.lang)
    man = {}
    for r in rows["translated"] + rows["stale"] + rows["unstamped"]:
        man[r] = sha(SRC / r)
    (loc / "manifest.json").write_text(json.dumps({"source_hashes": man}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"stamped {len(man)} files in {loc / 'manifest.json'}")


def cmd_install(a):
    loc, rows = state(a.lang)
    dest = Path(a.dest).resolve()
    if dest.exists() and any(dest.iterdir()) and not a.force:
        sys.exit(f"{dest} is not empty; use --force to overwrite")
    shutil.copytree(SRC, dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "desktop.ini"))
    tdir = loc / "skills"
    n = 0
    for r in rows["translated"] + rows["stale"] + rows["unstamped"]:
        target = dest / r
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(tdir / r, target)
        n += 1
    print(f"installed to {dest}: {n} translated files over {len(source_files())} source files; {len(rows['missing'])} fall back to English")
    if rows["stale"]:
        print(f"note: {len(rows['stale'])} translated files are older than their English source")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list").set_defaults(fn=cmd_list)
    p = sub.add_parser("init"); p.add_argument("lang"); p.add_argument("--name"); p.add_argument("--closing"); p.set_defaults(fn=cmd_init)
    p = sub.add_parser("status"); p.add_argument("lang"); p.add_argument("-v", "--verbose", action="store_true"); p.add_argument("--strict", action="store_true"); p.set_defaults(fn=cmd_status)
    p = sub.add_parser("tasks"); p.add_argument("lang"); p.add_argument("--batch-kb", type=int, default=60)
    p.add_argument("--include-unstamped", action="store_true", help="also plan files that exist but were never stamped (to re-verify them)"); p.set_defaults(fn=cmd_tasks)
    p = sub.add_parser("check"); p.add_argument("lang"); p.set_defaults(fn=cmd_check)
    p = sub.add_parser("stamp"); p.add_argument("lang"); p.set_defaults(fn=cmd_stamp)
    p = sub.add_parser("install"); p.add_argument("lang"); p.add_argument("--dest", required=True); p.add_argument("--force", action="store_true"); p.set_defaults(fn=cmd_install)
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    a.fn(a)


if __name__ == "__main__":
    main()
