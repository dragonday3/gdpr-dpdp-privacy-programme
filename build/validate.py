#!/usr/bin/env python3
"""Check the data files, every cross-reference and the generated pages. Usage: py -3.10 build/validate.py"""
import re
import sys
from pathlib import Path

import generate

ROOT = Path(__file__).resolve().parent.parent
KINDS = {"P": "facts", "SYS": "systems", "V": "vendors", "DF": "flows", "A": "activities", "Q": "open_questions", "X": "parties"}
REF = re.compile(r"\b(?:P|SYS|V|DF|A|Q|X|L|R|M|TR)-\d+\b|\bS-[A-Z0-9]+(?:-[A-Z0-9]+)*\b")


def check(d: dict, files: dict[str, str]) -> list[str]:
    """files maps a repo path to its text."""
    errors = []
    profile, sources = d["profile"], d["sources"]
    entries, records, transfers = d["data_map"]["entries"], d["records"]["records"], d["records"]["transfers"]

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
    by_kind["M"], by_kind["TR"] = ids(entries, "data_map"), ids(transfers, "transfers")
    known |= by_kind["L"] | by_kind["M"] | by_kind["TR"] | source_ids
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
    for v in profile["vendors"]:
        if (v.get("dpf") in {"Listed", "Not listed", "Not recorded"}) != (v["based"] == "United States"):
            errors.append(f"{v['id']}: dpf is for US-based vendors, and all of them need it")
    for s in profile["systems"]:
        link(s, "vendor", "V")
    for f in profile["flows"]:
        link(f, "from", "SYS", "V", "X")
        link(f, "to", "SYS", "V", "X")

    # Data map: links are valid, and nothing in the profile is left out.
    for e in entries:
        link(e, "places", "SYS", "V")
        link(e, "activities", "A")
        link(e, "facts", "P")
        link(e, "flows", "DF")
        link({"id": e["id"], "profile": e.get("profile", [])}, "profile", "SYS", "V")
        if not e["facts"] + e["flows"] + e.get("profile", []):
            errors.append(f"{e['id']}: cites nothing in the profile")
        medical = any(w in " ".join(e["data"]).lower() for w in ("sick", "doctor"))
        if not isinstance(e["health"], bool) or medical and not e["health"]:
            errors.append(f"{e['id']}: health must be true or false, and true for sickness data")
    reserved = set(re.findall(r"\bV-\d{2}\b", files["docs/runbook.md"]))
    for t in transfers:
        link(t, "flows", "DF")
        link(t, "activities", "A")
        if t["status"] not in generate.GUARD or not t["activities"]:
            errors.append(f"{t['id']}: needs a valid status and an activity")
        if (t.get("vendor") in reserved) != (t["status"] == "facts_only") or ("detail" in t) == (t["status"] == "facts_only"):
            errors.append(f"{t['id']}: a vendor with a reserved rating gets facts only, any other transfer needs a detail")
        for a in t["activities"]:
            if not any(a in e["activities"] and set(t["flows"]) & set(e["flows"]) for e in entries):
                errors.append(f"{t['id']}: no map entry of {a} has this flow")
    for prefix, field in (("SYS", "places"), ("A", "activities"), ("DF", "flows")):
        errors.extend(f"data_map: {i} is not covered" for i in sorted(by_kind[prefix] - {x for e in entries for x in e[field]}))

    # Records: one per activity, same role as the profile, no basis named where none is shown.
    roles = {a["id"]: a["role"] for a in profile["activities"]}
    got = [r["activity"] for r in records]
    errors.extend(f"records: {i} needs exactly one record" for i in sorted(set(roles) | set(got)) if got.count(i) != 1 or i not in roles)
    asked = {a: q["id"] for q in profile["open_questions"] if "branches" in q for a in q["activities"]}
    for r in records:
        r = {**r, "id": f"record {r['activity']}"}
        link({"id": r["id"], "facts": r["retention"]["facts"]}, "facts", "P")
        is_open = roles.get(r["activity"]) == "open"
        if is_open != ("branches" in r) or is_open and sorted(b["role"] for b in r["branches"]) != ["controller", "processor"]:
            errors.append(f"{r['id']}: an open role needs both branches, a settled role none")
        if r["reach"] != asked.get(r["activity"], "none"):
            errors.append(f"{r['id']}: reach {r['reach']} does not match the open questions")
        if r["retention"]["status"] not in generate.KEEP:
            errors.append(f"{r['id']}: bad retention status")
        if r["retention"]["status"] in {"set", "partly", "client_sets"} and not r["retention"]["facts"]:
            errors.append(f"{r['id']}: a retention period needs a fact")
        errors.extend(f"{r['id']}: bad answer for {k}" for k in ("today", "omnibus") if r[k]["answer"] not in generate.ANSWER or not r[k]["why"] or (r[k]["answer"] == "not_covered") != (r["reach"] == "none"))
        for v in generate.versions(r):
            role = v["role"] if is_open else roles.get(r["activity"])
            if (role == "processor") != ("categories" in v) or not v.get("purpose"):
                errors.append(f"{r['id']}: a processor record needs categories, a controller record must not have them, both need a purpose")
            if (v["gdpr"]["status"] == "not_applicable") != (r["reach"] == "none"):
                errors.append(f"{r['id']}: GDPR basis does not fit reach")
            for law in ("gdpr", "dpdp"):
                if v[law]["status"] not in generate.BASIS or not v[law]["text"]:
                    errors.append(f"{r['id']}: {law} needs a valid status and a text")
                elif (role == "processor") != (v[law]["status"] == "client"):
                    errors.append(f"{r['id']}: {law} status does not fit the role {role}")

    for g in profile["clients"]:
        if g["hr"] + g["recruitment"] - g["both"] != g["clients"]:
            errors.append(f"clients: {g['group']} modules do not add up")
    totals = {}
    for word, eu in (("EU", True), ("Indian", False)):
        group = [g for g in profile["clients"] if g["eu"] is eu]
        for label, key in ((" ", "clients"), (" HR ", "hr"), (" recruitment ", "recruitment")):
            totals[word + label] = sum(g[key] for g in group)
    for f in profile["facts"] + [{"id": f"record {r['activity']}", "text": str(r)} for r in records]:
        for n, who in re.findall(r"of (\d+) ((?:EU|Indian) (?:HR |recruitment )?)clients", f["text"]):
            if int(n) != totals[who]:
                errors.append(f"{f['id']}: says {n} {who}clients, data says {totals[who]}")

    if errors:
        errors.append("generated pages not checked: fix the errors above first")
    else:
        for path, text in generate.render(d, files["README.md"]).items():
            if files.get(path) != text:
                errors.append(f"{path}: out of date, run build/generate.py")

    name = profile["company"]["name"].lower()
    for path, text in files.items():
        if name in text.lower() and path != "data/profile.yml":
            errors.append(f"{path}: company name used outside data/profile.yml")
        if path.startswith(("data/", "docs/")) or path == "README.md":
            errors.extend(f"{path}: unknown reference {r}" for r in sorted(set(REF.findall(text)) - known))
    return errors


def main() -> int:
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
    d = generate.load()
    errors = check(d, files)
    profile, sources = d["profile"], d["sources"]
    print("\n".join(errors) if errors else "OK")
    print(", ".join(f"{len(profile[k])} {k}" for k in KINDS.values()), f"{len(sources['claims'])} claims, {len(d['data_map']['entries'])} map entries, {len(d['records']['records'])} records", sep=", ")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
