#!/usr/bin/env python3
"""Check the data files and every cross-reference. Usage: py -3.10 build/validate.py"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KINDS = {"P": "facts", "SYS": "systems", "V": "vendors", "DF": "flows", "A": "activities", "Q": "open_questions", "X": "parties"}
REF = re.compile(r"\b(?:P|SYS|V|DF|A|Q|X|L|R)-\d+\b|\bS-[A-Z0-9]+(?:-[A-Z0-9]+)*\b")


def check(profile: dict, sources: dict, files: dict[str, str]) -> list[str]:
    """files maps a repo path to its text."""
    errors = []

    def ids(items, where):
        got = [i["id"] for i in items]
        errors.extend(f"{where}: duplicate {i}" for i in sorted({i for i in got if got.count(i) > 1}))
        return set(got)

    known, by_kind = set(), {}
    for prefix, key in KINDS.items():
        found = ids(profile[key], key)
        errors.extend(f"{key}: bad id {i}" for i in found if not re.fullmatch(prefix + (r"-\d{3}" if prefix == "P" else r"-\d{2}"), i))
        known |= found
        by_kind[prefix] = found
    source_ids = ids(sources["sources"], "sources")
    official = {s["id"] for s in sources["sources"] if s["official"]}
    by_kind["L"] = ids(sources["claims"], "claims")
    known |= by_kind["L"] | source_ids
    known |= set(re.findall(r"^\| (R-\d{2}) \|", files["docs/runbook.md"], re.M))

    for c in sources["claims"]:
        if c["status"] not in {"verified", "unverified", "open"}:
            errors.append(f"{c['id']}: bad status {c['status']}")
        errors.extend(f"{c['id']}: unknown source {s}" for s in c["sources"] if s not in source_ids)
        if c["status"] == "verified" and not official & set(c["sources"]):
            errors.append(f"{c['id']}: verified without an official source")

    teams = sum(t["staff"] for t in profile["company"]["teams"])
    if teams != profile["company"]["staff"]:
        errors.append(f"company: teams add up to {teams}, staff says {profile['company']['staff']}")
    for a in profile["activities"]:
        if a["role"] not in {"controller", "processor", "open"} or not a["reason"] or not a["facts"]:
            errors.append(f"{a['id']}: needs a role, a reason and facts")

    def link(item, field, *prefixes):
        allowed = set().union(*(by_kind[p] for p in prefixes))
        value = item[field] if isinstance(item[field], list) else [item[field]]
        errors.extend(f"{item['id']}: {field} has bad link {v}" for v in value if v not in allowed)

    for a in profile["activities"]:
        link(a, "facts", "P")
    for q in profile["open_questions"]:
        link(q, "facts", "P")
        link(q, "claims", "L")
        link(q, "activities", "A")
    for s in profile["systems"]:
        link(s, "vendor", "V")
    for f in profile["flows"]:
        link(f, "from", "SYS", "V", "X")
        link(f, "to", "SYS", "V", "X")

    for g in profile["clients"]:
        if g["hr"] + g["recruitment"] - g["both"] != g["clients"]:
            errors.append(f"clients: {g['group']} modules do not add up")
    totals = {}
    for word, eu in (("EU", True), ("Indian", False)):
        group = [g for g in profile["clients"] if g["eu"] is eu]
        for label, key in ((" ", "clients"), (" HR ", "hr"), (" recruitment ", "recruitment")):
            totals[word + label] = sum(g[key] for g in group)
    for f in profile["facts"]:
        for n, who in re.findall(r"of (\d+) ((?:EU|Indian) (?:HR |recruitment )?)clients", f["text"]):
            if int(n) != totals[who]:
                errors.append(f"{f['id']}: says {n} {who}clients, data says {totals[who]}")

    name = profile["company"]["name"].lower()
    for path, text in files.items():
        if name in text.lower() and path != "data/profile.yml":
            errors.append(f"{path}: company name used outside data/profile.yml")
        if path.startswith(("data/", "docs/")) or path == "README.md":
            errors.extend(f"{path}: unknown reference {r}" for r in sorted(set(REF.findall(text)) - known))
    return errors


def main() -> int:
    def load(p):
        return yaml.safe_load((ROOT / p).read_text(encoding="utf-8"))

    skip = {".git", ".venv", "__pycache__", "graphify-out", ".claude"}
    files = {}
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT)
        internal = rel.name in {"CLAUDE.md", "CLAUDE.local.md", "HANDOFF.md"} or rel.name.startswith(("PLAN_", ".env"))
        if p.is_file() and not skip & set(rel.parts) and not internal:
            try:
                files[rel.as_posix()] = p.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                pass  # binary
    profile, sources = load("data/profile.yml"), load("data/sources.yml")
    errors = check(profile, sources, files)
    print("\n".join(errors) if errors else "OK")
    print(", ".join(f"{len(profile[k])} {k}" for k in KINDS.values()), f"{len(sources['claims'])} claims", sep=", ")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
