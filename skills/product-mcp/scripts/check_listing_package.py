#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Check a plugin listing package before upload, using only what files can show.

    python -I check_listing_package.py <package dir> [--zip ARCHIVE] [--manifest plugin.json] [--server-config mcp.json]

Checks the rules in references/assistant-platform-package.md; with --zip the archive must equal
the folder byte for byte. Errors exit 1. Standard library only; no network.
"""
import argparse
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

errors = []
FORBIDDEN = {"test_credentials", "reviewer_instructions", "clientsecret", "client_secret"}
AUTH_TYPES = {"none", "oauth", "mixed", "api_key"}


def err(m):
    errors.append(m)


def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except (ValueError, UnicodeDecodeError):
        err(f"{path.name}: not valid UTF-8 JSON")


def secure(v):
    return isinstance(v, str) and v.startswith("https://") and v.count("/") >= 2 and "@" not in v.split("/")[2]


def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def png_size(p):
    d = p.read_bytes()[:24]
    return struct.unpack(">II", d[16:24]) if d[:8] == b"\x89PNG\r\n\x1a\n" else None


def forbidden(node, where=""):
    if isinstance(node, dict):
        for k, v in node.items():
            if k.lower() in FORBIDDEN:
                err(f"{where}{k}: must never be in the package")
            forbidden(v, f"{where}{k}.")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            forbidden(v, f"{where}{i}.")


def manifest(root, m):
    n = str(m.get("name", ""))
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", n) or len(n) > 64:
        err("name: lowercase letters, digits and single hyphens, at most 64")
    if not m.get("description") or len(m["description"]) > 1024:
        err("description: required, at most 1,024 characters")
    if not re.fullmatch(r"\d+\.\d+\.\d+([-+][\w.]+)?", str(m.get("version", ""))):
        err("version: must be a semantic version")
    if not (m.get("author") or {}).get("name"):
        err("author.name: required")
    ui = m.get("interface") or {}
    dn = ui.get("displayName", "")
    if len(dn) > 30 or "\n" in dn or re.search(r"\b(MCP|plugin|server)\b", dn, re.I):
        err("interface.displayName: at most 30, one line, no MCP, server or plugin")
    if len(ui.get("shortDescription", "")) > 30 or len(ui.get("longDescription", "")) > 4000:
        err("interface: shortDescription at most 30, longDescription 4,000")
    for k in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        if not secure(ui.get(k)):
            err(f"interface.{k}: required, https, no credentials")
    pr = ui.get("defaultPrompt", [])
    pr = [pr] if isinstance(pr, str) else pr
    if len(pr) > 3 or len(set(pr)) != len(pr) or any(len(p) > 128 or "@" in p for p in pr):
        err("interface.defaultPrompt: at most 3, unique, 128 characters each, no mentions")
    col = ui.get("brandColor")
    if col:
        try:
            hi, lo = sorted((lum(col), 1.0), reverse=True)
            if (hi + 0.05) / (lo + 0.05) < 2:
                err(f"interface.brandColor {col}: contrast against white below 2:1")
        except ValueError:
            err("interface.brandColor: not a hex color")
    for k in ("composerIcon", "logo"):
        v = ui.get(k)
        p = root / v.lstrip("./") if v else None
        if not p or not p.is_file():
            err(f"interface.{k}: missing or not a file in the package")
            continue
        sz = png_size(p)
        if p.stat().st_size > 5 * 1024 * 1024 or (sz and max(sz) > 4096):
            err(f"interface.{k}: over 5 MiB or 4,096 px")
        if sz and k == "composerIcon" and (sz[0] != sz[1] or sz[0] < 48):
            err(f"interface.{k}: must be square and at least 48 px")
    rv = m.get("review") or {}
    cases = rv.get("test_cases") or {}
    pos, neg = cases.get("positive", []), cases.get("negative", [])
    if len(pos) != 5 or len(neg) != 3:
        err(f"review.test_cases: exactly 5 positive and 3 negative, found {len(pos)} and {len(neg)}")
    for i, c in enumerate(pos):
        for f in ("description", "prompt", "tools_triggered", "expected_behavior"):
            if not c.get(f):
                err(f"review.test_cases.positive[{i}].{f}: required")
    if not secure(rv.get("demo_recording_url")):
        err("review.demo_recording_url: required, https")
    forbidden(m)


def server(cfg):
    servers = cfg.get("mcpServers") or {}
    if len(servers) != 1:
        err(f"server configuration: exactly one server, found {len(servers)}")
    for name, s in servers.items():
        if s.get("type") != "streamable-http" or not secure(s.get("url")):
            err(f"server {name}: type streamable-http and an https address without credentials")
        if s.get("headers"):
            err(f"server {name}: headers must stay empty")
        auth = s.get("auth") or {}
        for ext in (s.get("extensions") or {}).values():
            if isinstance(ext, dict) and ext.get("auth"):
                auth = ext["auth"]
        if auth.get("type") not in AUTH_TYPES:
            err(f"server {name}: declare an explicit auth type ({', '.join(sorted(AUTH_TYPES))}) before upload")
        elif auth["type"] == "api_key":
            err(f"server {name}: a fixed key cannot be connected by the portal")
    forbidden(cfg)


def skills(root, plugin):
    found = sorted(root.glob("skills/*/SKILL.md"))
    if not found:
        err("skills: at least one skills/<name>/SKILL.md")
    seen = set()
    for f in found:
        text = f.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---", text, re.S)
        fm = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M)) if m else {}
        n, d = fm.get("name", "").strip("\"' "), fm.get("description", "").strip("\"' ")
        tag = f.parent.name
        if not n or not d or len(d) > 1024 or n in seen or len(f"{plugin}:{n}") > 64:
            err(f"{tag}: needs a unique name, a description under 1,024, plugin:skill within 64")
        seen.add(n)
        if not text.split("---", 2)[-1].strip():
            err(f"{tag}: empty body")


def check_zip(root, zpath):
    files = {p.relative_to(root).as_posix(): p for p in root.rglob("*") if p.is_file()}
    with zipfile.ZipFile(zpath) as z:
        names = {n for n in z.namelist() if not n.endswith("/")}
        if "plugin.json" not in names:
            err("zip: the manifest must be at the archive root")
        for n in sorted(names - set(files)):
            err(f"zip: {n} is not in the folder")
        for n in sorted(set(files) - names):
            err(f"zip: {n} missing from the archive")
        for n in sorted(names & set(files)):
            if z.read(n) != files[n].read_bytes():
                err(f"zip: {n} differs from the folder")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("package")
    ap.add_argument("--zip")
    ap.add_argument("--manifest", default="plugin.json")
    ap.add_argument("--server-config", default="mcp.json")
    a = ap.parse_args()
    root = Path(a.package)
    m = load(root / a.manifest)
    if m is None:
        err(f"{a.manifest}: missing at the package root")
    else:
        manifest(root, m)
        skills(root, str(m.get("name", "")))
    cfg = load(root / a.server_config)
    if cfg is None:
        err(f"{a.server_config}: missing")
    else:
        server(cfg)
    if a.zip:
        check_zip(root, a.zip)
    for e in errors:
        print("error:", e)
    print(f"{len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
