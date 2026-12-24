#!/usr/bin/env python3
"""Starter learning template: summarise a sample knowledge-article tracker.

Usage:
    python3 scripts/knowledge-summary.py it-knowledge-sharing-guide.csv
"""
import csv
import sys
from collections import Counter


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"Total sample articles: {len(rows)}")
    print("By category:", dict(Counter(r["category"] for r in rows)))
    print("By status:", dict(Counter(r["status"] for r in rows)))
    print("By audience:", dict(Counter(r["audience"] for r in rows)))
    pending = [r for r in rows if r["status"].lower() != "published"]
    print(f"Not published: {len(pending)}")
    for r in pending:
        print(f"  {r['article_id']} [{r['category']}] {r['status']} - {r['title_sample']}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "it-knowledge-sharing-guide.csv")
