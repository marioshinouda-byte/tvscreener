"""Read-only inventory of published historical Forex scan reports.
No trade execution, no future candles, no claims about filled trades.
"""
import csv
import json
import re
import subprocess
from collections import Counter
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

PATH = "LATEST_FOREX_SCAN.md"
BASE = "cb1435262c8a90e3fc0b9ac3ee653e3ff0dba7bf"
ATHENS = ZoneInfo("Europe/Athens")
OUT = Path("audit-output")
OUT.mkdir(exist_ok=True)

def git(*args):
    return subprocess.check_output(["git", *args], text=True, encoding="utf-8")

def clean(s):
    return s.strip().replace("**", "").replace("✅", "").replace("❌", "").strip()

def num(s):
    try:
        return float(clean(s).replace(",", "."))
    except (ValueError, TypeError):
        return None

commits = git("log", "--format=%H", BASE, "--", PATH).splitlines()
rows, reports, missing = [], [], []
for sha in reversed(commits):
    try:
        report = git("show", f"{sha}:{PATH}")
    except subprocess.CalledProcessError:
        missing.append(sha)
        continue
    match = re.search(r"Τελευταία ενημέρωση:\*\*\s*(\d{2}/\d{2}/\d{4} \d{2}:\d{2})", report)
    if not match:
        reports.append({"sha": sha, "kind": "placeholder_or_unknown"})
        continue
    local = datetime.strptime(match.group(1), "%d/%m/%Y %H:%M").replace(tzinfo=ATHENS)
    date = local.isoformat()
    header = None
    n = 0
    recognized = set()
    for line in report.splitlines():
        if not line.startswith("|"):
            header = None
            continue
        parts = [clean(x) for x in line.strip("|").split("|")]
        if "Pair" in parts and "Entry" in parts and "SL" in parts and "TP" in parts:
            header = parts
            continue
        if not header or len(parts) != len(header):
            continue
        d = dict(zip(header, parts))
        if not re.fullmatch(r"[A-Z]{6}", d.get("Pair", "")):
            continue
        trend = "Setup" in header and "B→R→C" in header
        reversal = "State" in header and "H1 BRC" in header
        if not (trend or reversal):
            continue
        kind = "trend" if trend else "reversal"
        recognized.add(kind)
        stage = d.get("B→R→C", d.get("H1 BRC", ""))
        grade = d.get("Setup", d.get("State", ""))
        if stage != "READY":
            continue
        entry, sl, tp = (num(d.get(k, "")) for k in ("Entry", "SL", "TP"))
        rr = num(d.get("RR", ""))
        direction = d.get("Dir", "")
        sign = 1 if direction == "LONG" else -1 if direction == "SHORT" else 0
        valid = all(x is not None for x in (entry, sl, tp)) and sign*(entry-sl)>0 and sign*(tp-entry)>0
        actual_rr = sign*(tp-entry)/(sign*(entry-sl)) if valid else None
        rows.append(dict(sha=sha, date=date, kind=kind, pair=d["Pair"], direction=direction,
                         grade=grade, h1_zone=d.get("H1 Zone", ""), d1_structure=d.get("D1 Struct", ""),
                         h4_structure=d.get("H4 Struct", ""), ema=d.get("EMA50", ""),
                         h1_bar=next((v for k,v in d.items() if k.startswith("Κλεισμένο H1")), ""),
                         entry=entry, sl=sl, tp=tp, rr_reported=rr, rr_from_printed_levels=actual_rr,
                         valid_levels=valid, meets_reported_rr=bool(rr is not None and rr >= (1.2 if trend else 3.0)),
                         raw=line))
        n += 1
    reports.append({"sha":sha, "date":date,"kind":"report", "tables":sorted(recognized), "ready_rows":n})

# Exact plan duplicates only; do not silently conflate modified entries or
# different setups sharing a price. Preserve all rows for further episode review.
unique = {}
for r in rows:
    key = tuple(r[k] for k in ("kind","pair","direction","entry","sl","tp","h1_zone","grade"))
    if not r["valid_levels"]:
        key += (r["sha"],)
    if key not in unique:
        unique[key] = dict(r, occurrences=1, last_seen=r["date"])
    else:
        unique[key]["occurrences"] += 1
        unique[key]["last_seen"] = r["date"]
plans = list(unique.values())
strict = [r for r in plans if r["kind"]=="trend" and r["grade"]=="A+ READY" and r["valid_levels"] and r["meets_reported_rr"]]
a = [r for r in plans if r["kind"]=="trend" and r["grade"]=="A" and r["valid_levels"] and r["meets_reported_rr"]]
rev = [r for r in plans if r["kind"]=="reversal" and r["grade"]=="READY" and r["valid_levels"] and r["meets_reported_rr"]]
summary = {
    "base":BASE, "path_revisions":len(commits),"read_failures":missing,
    "actual_reports":sum(r["kind"]=="report" for r in reports),
    "placeholder_or_unknown":sum(r["kind"]!="report" for r in reports),
    "reports_without_recognized_trend_table":sum(r["kind"]=="report" and "trend" not in r["tables"] for r in reports),
    "ready_rows":len(rows),"distinct_exact_plans":len(plans),
    "raw_grade_counts":dict(Counter(r["kind"]+":"+r["grade"] for r in rows)),
    "plan_grade_counts":dict(Counter(r["kind"]+":"+r["grade"] for r in plans)),
    "a_plus_eligible_plans":len(strict),"a_eligible_plans":len(a),"reversal_eligible_plans":len(rev),
    "strict_plans": [{k:v for k,v in r.items() if k!="raw"} for r in strict],
    "note":"Historical grades and printed levels only. Distinct exact plans are not necessarily unique setups or filled trades. Outcomes not checked. RR is also recomputed from rounded printed levels for review."
}
for name, data in [("reports", reports), ("ready_rows", rows), ("exact_plans",plans), ("strict_plans",strict), ("summary",summary)]:
    (OUT/f"{name}.json").write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding="utf-8")
for name, data in [("ready_rows",rows),("exact_plans",plans),("strict_plans",strict)]:
    if data:
        with (OUT/f"{name}.csv").open("w",encoding="utf-8-sig",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(data[0]))
            w.writeheader(); w.writerows(data)
print("AUDIT_SUMMARY_BEGIN")
print(json.dumps(summary,ensure_ascii=False,indent=2))
print("AUDIT_SUMMARY_END")
