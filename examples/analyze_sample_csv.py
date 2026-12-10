"""Reproduce key ATS statistics locally from the live 5,000-row public sample CSV
(zero API key required).
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

SAMPLE = Path(__file__).resolve().parent.parent / "data" / "weekly-sample.csv"


def main():
    rows = list(csv.DictReader(SAMPLE.open(encoding="utf-8")))
    print(f"Rows in sample: {len(rows):,}")

    by_ats = Counter(r["ats"] for r in rows)
    print("\nBy ATS:")
    for ats, count in by_ats.most_common():
        print(f"  {ats:16} {count:>5}")

    with_domain = sum(1 for r in rows if (r.get("company_domain") or "").strip())
    agencies = sum(1 for r in rows if str(r.get("is_agency") or "0") == "1")
    print(f"\nClean company_domain fill rate: {with_domain:,}/{len(rows):,} ({100 * with_domain / len(rows):.1f}%)")
    print(f"Flagged staffing agencies:      {agencies:,}/{len(rows):,} ({100 * agencies / len(rows):.2f}%)")

    us_sal = defaultdict(list)
    for r in rows:
        if r.get("country") != "US" or r.get("salary_currency") != "USD" or str(r.get("is_agency") or "0") == "1":
            continue
        lo = float(r["salary_annual_min"]) if r.get("salary_annual_min") else None
        hi = float(r["salary_annual_max"]) if r.get("salary_annual_max") else None
        mid = (lo + hi) / 2 if lo and hi else (lo or hi)
        if mid and 40000 <= mid <= 1000000 and r.get("workplace_type"):
            us_sal[r["workplace_type"]].append(mid)

    print("\nUS USD non-agency median annualized salary by workplace_type (sample):")
    for mode in ("hybrid", "remote", "onsite"):
        vals = us_sal[mode]
        if vals:
            print(f"  {mode:8} n={len(vals):>4}  median=${round(median(vals)):,}")


if __name__ == "__main__":
    main()
