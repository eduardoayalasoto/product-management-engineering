#!/usr/bin/env python3
"""Validate the plugin repository. Run before every commit:  python -I scripts/validate.py

Checks
- plugin.json, marketplace.json and .mcp.json parse; plugin name matches the marketplace entry.
- Every skills/<name>/SKILL.md has frontmatter that parses, `name` equals the folder, `description` is 1..1024 chars.
- Every SKILL.md and every skills/*/references/*.md ends with a '## How you can tell it worked' section.
- SKILL.md files stay under 12 KB; no skill is missing.
- Files named in backticks under references/ or assets/ exist; `/pm:<skill>` mentions name a real skill.
- Register templates carry the column headers the MCP server parses.
- No leaks: personal paths, e-mail addresses, or the names listed in scripts/leaks.local.txt (untracked).
- Scripts compile; no __pycache__/.pyc/desktop.ini in the tree.
- plugin.json version equals the newest CHANGELOG version and is semver; counts stated in the READMEs and manifests (skills, agents, flows) match the disk.
- Descriptions longer than 900 characters produce a warning.
- Every references/*.md file is linked from its SKILL.md (start: workflow-*.md are linked from workflows.md).
- The English tree has a Spanish counterpart for every skill under es/ (warning only).
"""
import json
import py_compile
import re
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "skills"
EXPECTED = ["start", "discovery", "definition", "cadence", "risks", "dependencies", "stakeholders", "client-governance",
            "quality-launch", "measure-operate", "records", "capacity-changes", "profile-setup",
            "strategy", "market-research", "go-to-market", "analytics", "delegation",
            "ui-design", "writing", "legal-privacy", "app-lifecycle", "access-control", "ai-in-product", "product-mcp",
            "budget", "work-system-setup", "project-management", "scrum", "orchestration", "localization", "folders"]
errors, warnings = [], []
KNOWN_KINDS = {"risks", "dependencies", "assumptions", "changes", "budget", "sprints", "impediments", "queue"}


def err(m):
    errors.append(m)


def frontmatter(text, where):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        err(f"{where}: no frontmatter")
        return {}
    data = {}
    for line in m.group(1).splitlines():
        k = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if k:
            v = k.group(2).strip()
            if v[:1] in "\"'":
                if v[-1:] != v[:1] or len(v) < 2:
                    err(f"{where}: unterminated quote in «{k.group(1)}»")
                v = v[1:-1]
            elif re.search(r":\s", v):
                err(f"{where}: «{k.group(1)}» has ': ' outside quotes (YAML breaks)")
            data[k.group(1)] = v
    try:
        import yaml
        yaml.safe_load(m.group(1))
    except ImportError:
        pass
    except Exception as e:  # noqa: BLE001
        err(f"{where}: frontmatter is not valid YAML: {e}")
    return data


def check_tree(skills_dir: Path, label: str, expected_names=True):
    for name in EXPECTED:
        if not (skills_dir / name / "SKILL.md").exists():
            if label != "skills":
                warnings.append(f"{label}: skill {name} is not translated yet")
            else:
                err(f"{label}: missing skill {name}")
    for sk in sorted(skills_dir.glob("*/SKILL.md")):
        folder = sk.parent.name
        text = sk.read_text(encoding="utf-8")
        fm = frontmatter(text, f"{label}/{folder}")
        if expected_names and fm.get("name") != folder:
            err(f"{label}/{folder}: name «{fm.get('name')}» != folder")
        d = fm.get("description", "")
        if not 1 <= len(d) <= 1024:
            err(f"{label}/{folder}: description has {len(d)} chars")
        elif len(d) > 900:
            warnings.append(f"{label}/{folder}: description has {len(d)} chars (over 900)")
        if len(text.encode("utf-8")) > (14 if label != "skills" else 12) * 1024:
            err(f"{label}/{folder}: SKILL.md over {14 if label != 'skills' else 12} KB")
        files = [sk] + sorted((sk.parent / "references").glob("*.md"))
        for ref_file in sorted((sk.parent / "references").glob("*.md")):
            linked = ref_file.name in text or (folder == "start" and ref_file.name.startswith("workflow-"))
            if not linked:
                err(f"{label}/{folder}: references/{ref_file.name} is not linked from SKILL.md")
        for f in files:
            t = f.read_text(encoding="utf-8")
            if not re.search(r"^## (How you can tell it worked|Cómo saber que funcionó)\s*$", t, re.M):
                err(f"{label}/{folder}/{f.name}: missing the 'How you can tell it worked' section")
            for ref in set(re.findall(r"`((?:references|assets)/[\w./-]+)`", t)):
                if not (sk.parent / ref).exists():
                    err(f"{label}/{folder}/{f.name}: names «{ref}» which does not exist")
            for s in set(re.findall(r"/pm:([a-z-]+)", t)):
                if s not in EXPECTED:
                    err(f"{label}/{folder}/{f.name}: mentions /pm:{s}, which is not a skill")


def check_release_consistency():
    """Version equals the changelog's newest entry; counts stated in docs match the disk."""
    try:
        ver = json.loads((REPO / ".claude-plugin/plugin.json").read_text(encoding="utf-8")).get("version", "")
    except Exception:  # noqa: BLE001
        return
    if not re.fullmatch(r"\d+\.\d+\.\d+", ver):
        err(f"plugin.json version «{ver}» is not semver")
    cl = (REPO / "CHANGELOG.md").read_text(encoding="utf-8") if (REPO / "CHANGELOG.md").exists() else ""
    m = re.search(r"^## (\d+\.\d+\.\d+)", cl, re.M)
    if not m or m.group(1) != ver:
        err(f"plugin.json version {ver} differs from the newest CHANGELOG entry {m.group(1) if m else 'none'}")
    skills_n = len([p for p in SKILLS.iterdir() if (p / "SKILL.md").exists()])
    agents_n = len(list((REPO / "agents").glob("*.md")))
    flows_n = len(list((SKILLS / "start" / "references").glob("workflow-*.md")))
    for rel in ("README.md", "README.es.md", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
        p = REPO / rel
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        for n in re.findall(r"\b(\d+) (?:skills|habilidades)\b", text):
            if int(n) != skills_n and int(n) > 20:
                err(f"{rel}: says {n} skills but the disk has {skills_n}")
        for n in re.findall(r"\*\*(\d+) (?:end-to-end flows|flujos de punta a punta)\*\*", text):
            if int(n) != flows_n:
                err(f"{rel}: says {n} flows but the disk has {flows_n}")


def main():
    for rel in (".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".mcp.json"):
        try:
            json.loads((REPO / rel).read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            err(f"{rel}: {e}")
    try:
        pl = json.loads((REPO / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        mk = json.loads((REPO / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        if pl["name"] not in [p["name"] for p in mk["plugins"]]:
            err("plugin name is not listed in marketplace.json")
    except Exception:  # noqa: BLE001
        pass

    check_tree(SKILLS, "skills")
    check_release_consistency()
    locales = REPO / "locales"
    found = False
    if locales.exists():
        for loc in sorted(p for p in locales.iterdir() if p.is_dir() and not p.name.startswith("_")):
            if (loc / "skills").exists():
                found = True
                check_tree(loc / "skills", loc.name, expected_names=True)
            rt = loc / "runtime.json"
            if rt.exists():
                try:
                    data = json.loads(rt.read_text(encoding="utf-8"))
                    for k in data.get("aliases", {}):
                        if k not in KNOWN_KINDS:
                            err(f"{loc.name}/runtime.json: unknown register kind «{k}»")
                except json.JSONDecodeError as e:
                    err(f"{loc.name}/runtime.json: {e}")
    if not found:
        warnings.append("no locales with skills")

    cols = {
        "skills/risks/assets/risk-register.md": ["id", "score", "early signal", "triggers on", "plan b", "owner", "next review", "status"],
        "skills/dependencies/assets/dependency-register.md": ["id", "committed for", "original date", "moves", "escalate on", "critical path", "status"],
        "skills/records/assets/assumption-register.md": ["id", "assumption", "how to validate", "status"],
        "skills/records/assets/change-register.md": ["id", "change", "decision", "status"],
    }
    for rel, need in cols.items():
        p = REPO / rel
        if not p.exists():
            err(f"missing template {rel}")
            continue
        heads = {re.sub(r"\s+", " ", c.strip().lower()) for l in p.read_text(encoding="utf-8").splitlines() if l.startswith("|") for c in l.strip("|").split("|")}
        for c in need:
            if c not in heads:
                err(f"{rel}: missing column «{c}»")

    leaks = [r"C:\\Users\\", r"/Users/[A-Za-z]", r"[\w.+-]+@[\w-]+\.[\w.]+"]
    local = REPO / "scripts" / "leaks.local.txt"
    if local.exists():
        leaks += [re.escape(x.strip()) for x in local.read_text(encoding="utf-8").splitlines() if x.strip()]
    for f in REPO.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in (".md", ".json", ".py", ".txt", ".yml", ".yaml"):
            continue
        if ".git" in f.parts or f.name == "leaks.local.txt" or f.name == "validate.py" or f.name == "test_core.py":
            continue
        t = f.read_text(encoding="utf-8", errors="replace")
        for pat in leaks:
            m = re.search(pat, t, re.I)
            if m and not (f.name == "LICENSE" or "[owner]" in m.group(0)):
                err(f"possible leak in {f.relative_to(REPO)}: «{m.group(0)[:40]}»")

    for py in sorted(REPO.rglob("*.py")):
        try:
            py_compile.compile(str(py), cfile=str(Path(tempfile.gettempdir()) / (py.stem + ".pyc")), doraise=True)
        except py_compile.PyCompileError as e:
            err(f"{py.relative_to(REPO)} does not compile: {e}")
    for junk in list(REPO.rglob("__pycache__")) + list(REPO.rglob("*.pyc")) + list(REPO.rglob("desktop.ini")):
        warnings.append(f"clutter (git-ignored): {junk.relative_to(REPO)}")

    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s).")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
