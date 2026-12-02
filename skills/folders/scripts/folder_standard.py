#!/usr/bin/env python3
"""Plan, audit and archive-check a product folder against the pm folder standard.

The standard (see skills/folders/SKILL.md): PARA lifecycle at the top, decimal IDs below, names that say what the work is.

  00-inbox / 10-projects / 20-areas / 30-resources / 90-archive          (Spanish: 00-inbox / 10-proyectos / 20-areas / 30-recursos / 90-archivo)
  10-projects/11-<initiative>/11.01-discovery ... 11.08-reports

Commands (standard library only, no network):
  plan  --product NAME [--initiative NAME ...] [--lang en|es] [--dest DIR --apply --confirm]
        Prints the tree it would create. Creates folders only with --apply AND --confirm; never overwrites.
  audit ROOT [--stale-days 90] [--inbox-days 7] [--json]
        Checks names, depth, duplicate IDs, INDEX.md coverage, inbox age and stale projects (archive candidates).
        Exit code 1 when there are errors; warnings do not fail.
  next-id ROOT --parent 11 | --area 10
        Prints the next free ID under a category (11 -> 11.09) or the next free category under an area (10 -> 12).

Usage: python -I folder_standard.py <command> --help
"""
import argparse
import json
import re
import sys
import time
from pathlib import Path

LANGS = {
    "en": {
        "top": {"00": "inbox", "10": "projects", "20": "areas", "30": "resources", "90": "archive"},
        "initiative_ids": ["discovery", "definition", "planning", "risks-and-dependencies", "meetings", "decisions",
                           "quality-and-launch", "reports"],
        "areas": ["21-governance", "22-budget", "23-operations-and-support", "24-stakeholders"],
        "resources": ["31-templates", "32-research", "33-glossary"],
        "index": "INDEX.md",
    },
    "es": {
        "top": {"00": "inbox", "10": "proyectos", "20": "areas", "30": "recursos", "90": "archivo"},
        "initiative_ids": ["descubrimiento", "definicion", "planeacion", "riesgos-y-dependencias", "reuniones", "decisiones",
                           "calidad-y-lanzamiento", "reportes"],
        "areas": ["21-gobierno", "22-presupuesto", "23-operacion-y-soporte", "24-interesados"],
        "resources": ["31-plantillas", "32-investigacion", "33-glosario"],
        "index": "INDEX.md",
    },
}
ALL_TOP = {f"{k}-{v}" for lang in LANGS.values() for k, v in lang["top"].items()}
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
CATEGORY = re.compile(rf"^(\d{{2}})-({SLUG})$")  # 11-launch-v2, 21-governance
ID_FOLDER = re.compile(rf"^(\d{{2}}\.\d{{2}})-({SLUG})$")  # 11.04-risks-and-dependencies
FILE_OK = re.compile(r"^[a-z0-9][a-z0-9._-]*$")  # lowercase, hyphens, no spaces, no accents
MAX_DEPTH = 4  # product root / area / category / id folder / (files)
IGNORED = {".pm", ".git", ".github", ".claude", "__pycache__"}


def slug(text):
    import unicodedata
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def build_plan(product, initiatives, lang):
    cfg = LANGS[lang]
    top = {k: f"{k}-{v}" for k, v in cfg["top"].items()}
    paths = [top[k] for k in ("00", "10", "20", "30", "90")]
    for i, name in enumerate(initiatives, start=1):
        cat = f"1{i}"  # 11, 12, ... 19
        if i > 9:
            raise SystemExit("A PARA area holds at most 9 initiatives; archive or split before adding more.")
        base = f"{top['10']}/{cat}-{slug(name)}"
        paths.append(base)
        for n, idn in enumerate(cfg["initiative_ids"], start=1):
            paths.append(f"{base}/{cat}.{n:02d}-{idn}")
    paths += [f"{top['20']}/{a}" for a in cfg["areas"]]
    paths += [f"{top['30']}/{r}" for r in cfg["resources"]]
    return paths


def render_tree(product, paths):
    lines = [f"{slug(product) or 'product'}/"]
    for p in sorted(paths):
        depth = p.count("/")
        lines.append("  " * (depth + 1) + p.split("/")[-1] + "/")
    lines.append("  " + "INDEX.md")
    return "\n".join(lines)


def cmd_plan(a):
    lang = a.lang
    initiatives = a.initiative or []
    paths = build_plan(a.product, initiatives, lang)
    print(render_tree(a.product, paths))
    if not a.apply:
        print("\nPreview only. Add --dest DIR --apply --confirm to create these folders.")
        return 0
    if not (a.dest and a.confirm):
        print("\nNothing created: --apply needs both --dest DIR and --confirm.", file=sys.stderr)
        return 2
    root = Path(a.dest) / (slug(a.product) or "product")
    if root.exists() and any(root.iterdir()):
        print(f"\nNothing created: {root} already exists and is not empty. Audit it instead.", file=sys.stderr)
        return 2
    for p in paths:
        (root / p).mkdir(parents=True, exist_ok=True)
    idx = root / LANGS[lang]["index"]
    rows = ["| ID | Folder | Owner | Status | Last review |", "|---|---|---|---|---|"]
    for p in sorted(paths):
        m = ID_FOLDER.match(p.split("/")[-1]) or CATEGORY.match(p.split("/")[-1])
        if m:
            rows.append(f"| {m.group(1)} | {p} | [pending: assign] | active | |")
    idx.write_text(f"# Index · {a.product}\n\n" + "\n".join(rows) + "\n", encoding="utf-8")
    print(f"\nCreated {len(paths)} folders and {idx.name} under {root}.")
    return 0


def read_index_ids(root):
    idx = root / "INDEX.md"
    ids = set()
    if not idx.exists():
        return None
    for line in idx.read_text(encoding="utf-8").splitlines():
        if line.startswith("|"):
            first = line.strip("|").split("|")[0].strip()
            if re.fullmatch(r"\d{2}(\.\d{2})?", first):
                ids.add(first)
    return ids


def newest_mtime(path):
    best = path.stat().st_mtime
    for f in path.rglob("*"):
        try:
            best = max(best, f.stat().st_mtime)
        except OSError:
            pass
    return best


def cmd_audit(a):
    root = Path(a.root).resolve()
    errors, warnings, info = [], [], {"stale": [], "inbox_old": []}
    if not root.is_dir():
        print(f"{root} is not a folder", file=sys.stderr)
        return 2
    now = time.time()
    seen_ids = {}
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        parts = rel.parts
        if any(x in IGNORED for x in parts):
            continue
        depth = len(parts)
        if depth > MAX_DEPTH + (1 if p.is_file() else 0):
            errors.append(f"{rel.as_posix()}: nested deeper than {MAX_DEPTH} levels; flatten it or label instead of nesting")
            continue
        name = p.name
        if p.is_dir():
            if depth == 1:
                if name not in ALL_TOP:
                    errors.append(f"{rel.as_posix()}: top-level folder is not part of the standard ({', '.join(sorted(ALL_TOP))})")
                else:
                    seen_ids[name[:2]] = rel.as_posix()
                continue
            m = ID_FOLDER.match(name)
            c = CATEGORY.match(name)
            if m:
                if m.group(1) in seen_ids:
                    errors.append(f"{rel.as_posix()}: ID {m.group(1)} is also used by {seen_ids[m.group(1)]}")
                seen_ids[m.group(1)] = rel.as_posix()
                subdirs = [d for d in p.iterdir() if d.is_dir() and d.name not in IGNORED]
                if subdirs:
                    warnings.append(f"{rel.as_posix()}: ID folders hold files, not folders; found {len(subdirs)} subfolder(s)")
            elif c:
                if c.group(1) in seen_ids:
                    errors.append(f"{rel.as_posix()}: category {c.group(1)} is also used by {seen_ids[c.group(1)]}")
                seen_ids[c.group(1)] = rel.as_posix()
            elif depth <= 3:
                errors.append(f"{rel.as_posix()}: folder name must be <NN>-<slug> or <NN.NN>-<slug>, lowercase with hyphens")
        else:
            if depth == 1:
                if name not in ("INDEX.md", "SSOT.md", "README.md") and not name.startswith("."):
                    warnings.append(f"{rel.as_posix()}: loose file at the root; move it to 00-inbox or its ID folder")
            elif not FILE_OK.match(name):
                errors.append(f"{rel.as_posix()}: file name must be lowercase, hyphens, no spaces or accents")
            parent = p.parent.name
            if parent.startswith(("00-")) and (now - p.stat().st_mtime) / 86400 > a.inbox_days:
                info["inbox_old"].append(rel.as_posix())
    for f in info["inbox_old"]:
        warnings.append(f"{f}: in the inbox for more than {a.inbox_days} days; file it or delete it")
    idx_ids = read_index_ids(root)
    if idx_ids is None:
        errors.append("INDEX.md is missing: every category and ID folder must be listed with owner, status and review date")
    else:
        for i, where in sorted(seen_ids.items()):
            if i not in idx_ids:
                errors.append(f"{where}: ID {i} is not listed in INDEX.md")
        for i in sorted(idx_ids - set(seen_ids)):
            warnings.append(f"INDEX.md lists {i} but no folder has that ID")
    for top in root.iterdir():
        if top.is_dir() and top.name.startswith("10-"):
            for cat in sorted(top.iterdir()):
                if cat.is_dir() and CATEGORY.match(cat.name):
                    age = (now - newest_mtime(cat)) / 86400
                    if age > a.stale_days:
                        info["stale"].append((cat.relative_to(root).as_posix(), int(age)))
    for rel, age in info["stale"]:
        warnings.append(f"{rel}: no changes for {age} days; archive candidate (propose a move to 90-*, wait for approval)")
    if a.json:
        print(json.dumps({"errors": errors, "warnings": warnings}, indent=2, ensure_ascii=False))
    else:
        for e in errors:
            print("ERROR:", e)
        for w in warnings:
            print("WARNING:", w)
        print(f"\n{len(errors)} error(s), {len(warnings)} warning(s).")
    return 1 if errors else 0


def cmd_next_id(a):
    root = Path(a.root).resolve()
    if a.parent:
        used = set()
        for p in root.rglob("*"):
            m = ID_FOLDER.match(p.name)
            if m and m.group(1).startswith(a.parent + "."):
                used.add(int(m.group(1).split(".")[1]))
        n = max(used, default=0) + 1
        if n > 99:
            print("Category is full (99 IDs): split it.", file=sys.stderr)
            return 1
        print(f"{a.parent}.{n:02d}")
    else:
        base = int(a.area)
        used = set()
        for p in root.rglob("*"):
            m = CATEGORY.match(p.name)
            if m and base < int(m.group(1)) < base + 10:
                used.add(int(m.group(1)))
        free = [n for n in range(base + 1, base + 10) if n not in used]
        if not free:
            print("Area is full (9 categories): archive or split.", file=sys.stderr)
            return 1
        print(free[0])
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("--product", required=True)
    p.add_argument("--initiative", action="append")
    p.add_argument("--lang", choices=sorted(LANGS), default="en")
    p.add_argument("--dest")
    p.add_argument("--apply", action="store_true")
    p.add_argument("--confirm", action="store_true")
    p.set_defaults(fn=cmd_plan)
    p = sub.add_parser("audit")
    p.add_argument("root")
    p.add_argument("--stale-days", type=int, default=90)
    p.add_argument("--inbox-days", type=int, default=7)
    p.add_argument("--json", action="store_true")
    p.set_defaults(fn=cmd_audit)
    p = sub.add_parser("next-id")
    p.add_argument("root")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--parent")
    g.add_argument("--area")
    p.set_defaults(fn=cmd_next_id)
    a = ap.parse_args()
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
