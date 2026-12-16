#!/usr/bin/env python3
"""Starter learning template: summarise a data classification CSV.

Usage: python3 scripts/classification-summary.py data-classification-guide.csv

Sample data only. Counts data types by classification level and
flags rows with no owner, no sharing rule, or an overdue review.
"""
import csv
import sys
from collections import Counter
from datetime import date

LEVELS = ["Public", "Internal", "Confidential", "Restricted"]


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    today = date.today()
    counts = Counter()
    problems = []
    for r in rows:
        level = (r.get("classification") or "").strip()
        counts[level] += 1
        if level not in LEVELS:
            problems.append(f"{r['data_id']}: unknown level '{level}'")
        if not (r.get("owner_role") or "").strip():
            problems.append(f"{r['data_id']}: no owner")
        if not (r.get("sharing_rule") or "").strip():
            problems.append(f"{r['data_id']}: no sharing rule")
        try:
            if date.fromisoformat(r["review_date"]) < today:
                problems.append(f"{r['data_id']}: review overdue ({r['review_date']})")
        except (KeyError, ValueError):
            problems.append(f"{r['data_id']}: missing/invalid review_date")
    print("Data types by level:")
    for level in LEVELS:
        print(f"  {level:<13} {counts.get(level, 0)}")
    other = {k: v for k, v in counts.items() if k not in LEVELS}
    if other:
        print("  Other:", other)
    print()
    if problems:
        print("Needs attention:")
        for p in problems:
            print("  -", p)
    else:
        print("Needs attention: none")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data-classification-guide.csv")
