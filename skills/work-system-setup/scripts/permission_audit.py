#!/usr/bin/env python3
# Adapted from an MIT-licensed project; see NOTICE.md
"""Audit permission schemes for over-permissioned groups and direct grants.

Input, either form:
  1. {"schemes": [{"name": str, "grants": [{"permission": str, "group": str} or {"permission": str, "user": str}]}]}
  2. A scheme document ({"permissionScheme", "roles", "permissions"} as in assets/samples/permissions.json);
     each permission granted to a role is expanded to that role's typical groups.
Rules: system administration granted, delete rights on broad groups, direct user
grants, groups with three or more sensitive rights, many direct users, no admin,
scheme drift, single holder of all sensitive rights.

Usage:
  python -I permission_audit.py permissions.json [--format json]
  python -I permission_audit.py --sample > permissions.json
Exit code 1 when a critical finding exists. No network.
"""
import argparse
import json
import sys
from typing import Any, Dict, List

SENSITIVE = {"administer_project", "administer_system", "system_admin", "delete_items", "delete_all_comments",
             "delete_all_attachments", "administer_global", "bulk_change", "modify_reporter",
             "set_privacy_level", "manage_watchers"}
SYSTEM_ADMIN = {"system_admin", "administer_system", "administer_global"}
DELETE = {"delete_items", "delete_all_comments", "delete_all_attachments"}
ADMIN = {"administer_project"} | SYSTEM_ADMIN
BROAD_GROUPS = {"users", "everyone", "all-users", "all-employees", "org-all-employees", "anyone", "logged-in-users"}
POINTS = {"critical": 25, "high": 15, "medium": 8, "low": 3, "info": 1}

SAMPLE = {"schemes": [
    {"name": "Team project", "grants": [
        {"permission": "browse_project", "group": "team-platform"},
        {"permission": "edit_items", "group": "team-platform"},
        {"permission": "delete_items", "group": "org-all-employees"},
        {"permission": "administer_project", "group": "project-leads"},
        {"permission": "bulk_change", "user": "someone-direct"}]},
    {"name": "Open project", "grants": [
        {"permission": "browse_project", "group": "org-all-employees"},
        {"permission": "edit_items", "group": "team-open"}]},
]}


def normalize(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    if "schemes" in data:
        return data["schemes"]
    if "permissions" in data and "roles" in data:
        roles = data["roles"]
        grants = []
        for area in data["permissions"].values():
            for perm, spec in area.items():
                for role in spec.get("grantedTo", []):
                    groups = roles.get(role, {}).get("typicalGroups") or [role]
                    for g in groups:
                        grants.append({"permission": perm, "group": g})
        return [{"name": data.get("permissionScheme", {}).get("name", "Scheme"), "grants": grants}]
    if "grants" in data:
        return [data]
    return []


def add(out: List[Dict[str, str]], rule: str, sev: str, scheme: str, msg: str) -> None:
    out.append({"rule": rule, "severity": sev, "scheme": scheme, "message": msg})


def audit(schemes: List[Dict[str, Any]]) -> Dict[str, Any]:
    out: List[Dict[str, str]] = []
    perm_sets: Dict[str, set] = {}
    for s in schemes:
        name = s.get("name", "Scheme")
        grants = s.get("grants", [])
        by_group: Dict[str, set] = {}
        users = set()
        allp = set()
        for g in grants:
            perm = str(g.get("permission", "")).lower()
            allp.add(perm)
            grp, usr = g.get("group"), g.get("user")
            if grp:
                by_group.setdefault(grp, set()).add(perm)
                if perm in DELETE and str(grp).lower() in BROAD_GROUPS:
                    add(out, "delete_to_broad_group", "critical", name, "Delete right '%s' granted to broad group '%s'. Restrict to leads or administrators." % (perm, grp))
            elif usr:
                users.add(usr)
                sev = "high" if perm in SENSITIVE else "medium"
                add(out, "direct_user_grant", sev, name, "User '%s' holds '%s' directly. Use a group." % (usr, perm))
        for grp, perms in by_group.items():
            sens = perms & SENSITIVE
            if perms & SYSTEM_ADMIN:
                add(out, "system_admin_group", "critical", name, "Group '%s' has system administration. Confirm it is necessary and membership is tiny." % grp)
            if len(sens) >= 3:
                add(out, "over_permissioned_group", "high", name, "Group '%s' holds %d sensitive rights (%s). Split or trim." % (grp, len(sens), ", ".join(sorted(sens))))
        if len(users) > 5:
            add(out, "many_direct_users", "high", name, "%d direct user grants. Migrate to groups." % len(users))
        if not (allp & ADMIN):
            add(out, "no_admin_defined", "medium", name, "No administrator permission defined; assign project administration.")
        holders = {grp for grp, p in by_group.items() if p & SENSITIVE}
        if len(holders) == 1 and len(by_group) > 1:
            add(out, "single_holder", "info", name, "Only '%s' holds sensitive rights. Consider separation of duties." % next(iter(holders)))
        perm_sets[name] = allp
    names = list(perm_sets)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            diff = perm_sets[names[i]] ^ perm_sets[names[j]]
            if len(diff) > 5:
                add(out, "scheme_drift", "medium", "%s / %s" % (names[i], names[j]), "Schemes differ by %d permissions. Intended or drift?" % len(diff))
    summary = {k: 0 for k in POINTS}
    risk = 0
    for f in out:
        summary[f["severity"]] += 1
        risk += POINTS[f["severity"]]
    risk = min(100, risk)
    health = 100 - risk
    grade = "excellent" if health >= 85 else "good" if health >= 70 else "fair" if health >= 50 else "poor"
    return {"schemes": len(schemes), "risk_score": risk, "health_score": health, "grade": grade, "summary": summary, "findings": out}


def render(r: Dict[str, Any]) -> str:
    L = ["PERMISSION AUDIT", "=" * 40, "Schemes: %d  Health: %d/100 (%s)  Risk: %d" % (r["schemes"], r["health_score"], r["grade"], r["risk_score"]),
         "  ".join("%s=%d" % (k, v) for k, v in r["summary"].items()), ""]
    order = list(POINTS)
    for i, f in enumerate(sorted(r["findings"], key=lambda x: order.index(x["severity"])), 1):
        L.append("%d. [%s] %s: %s" % (i, f["severity"].upper(), f["scheme"], f["message"]))
    if not r["findings"]:
        L.append("No findings.")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description="Permission scheme audit.")
    ap.add_argument("permissions_file", nargs="?", help="JSON with schemes and grants, or a scheme document")
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--sample", action="store_true", help="print a sample input file and exit")
    args = ap.parse_args()
    if args.sample:
        print(json.dumps(SAMPLE, indent=2))
        return 0
    if not args.permissions_file:
        ap.error("permissions_file is required (or use --sample)")
    try:
        with open(args.permissions_file, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, ValueError) as exc:
        print("Cannot read input: %s" % exc, file=sys.stderr)
        return 2
    schemes = normalize(data)
    if not schemes:
        print("No schemes found in input.", file=sys.stderr)
        return 2
    res = audit(schemes)
    print(json.dumps(res, indent=2) if args.format == "json" else render(res))
    return 1 if res["summary"]["critical"] else 0


if __name__ == "__main__":
    sys.exit(main())
