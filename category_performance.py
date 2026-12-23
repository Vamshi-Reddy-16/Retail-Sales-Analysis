"""Analyze category revenue, units and average transaction value.

Run: python category_performance.py [--data PATH]
The report uses recorded transaction totals, not profit or net revenue.
"""
import argparse
import csv
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path


def summarize(path):
    categories = defaultdict(lambda: {"transactions": 0, "units": 0, "revenue": Decimal(0)})
    seen = set()
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            txid = row["Transaction ID"].strip()
            category = row["Product Category"].strip()
            units, revenue = int(row["Quantity"]), Decimal(row["Total Amount"])
            if not txid or txid in seen or not category or units <= 0 or not revenue.is_finite() or revenue < 0:
                raise ValueError(f"Invalid or repeated transaction: {txid}")
            seen.add(txid)
            record = categories[category]
            record["transactions"] += 1
            record["units"] += units
            record["revenue"] += revenue
    total = sum((r["revenue"] for r in categories.values()), Decimal(0))
    report = []
    for category, r in categories.items():
        report.append({"category": category, **r,
                       "avg_transaction_value": r["revenue"] / r["transactions"],
                       "revenue_share": r["revenue"] / total if total else Decimal(0)})
    return sorted(report, key=lambda r: (-r["revenue"], r["category"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).with_name("retail_sales_dataset.csv"))
    args = parser.parse_args()
    try:
        report = summarize(args.data)
    except (ValueError, OSError, KeyError, InvalidOperation) as error:
        parser.error(str(error))
    print(f"{'Category':<15} {'Transactions':>12} {'Units':>8} {'Revenue':>14} {'Avg value':>12} {'Share':>8}")
    for r in report:
        print(f"{r['category']:<15} {r['transactions']:12} {r['units']:8} {r['revenue']:14.2f} "
              f"{r['avg_transaction_value']:12.2f} {r['revenue_share']:8.1%}")
    print(f"Total transactions: {sum(r['transactions'] for r in report)}")


if __name__ == "__main__":
    main()
