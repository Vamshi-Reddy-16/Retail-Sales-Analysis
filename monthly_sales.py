"""Aggregate transactions by month and flag inconsistent transaction totals.

Run: python monthly_sales.py
"""
import csv
from collections import defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path


def summarize(path):
    months = defaultdict(lambda: {"transactions": 0, "units": 0, "revenue": Decimal(0)})
    mismatches = []
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            month = date.fromisoformat(row["Date"]).strftime("%Y-%m")
            quantity = int(row["Quantity"])
            total = Decimal(row["Total Amount"])
            if Decimal(row["Price per Unit"]) * quantity != total:
                mismatches.append(row["Transaction ID"])
            record = months[month]
            record["transactions"] += 1
            record["units"] += quantity
            record["revenue"] += total
    return dict(months), mismatches


def main():
    months, mismatches = summarize(Path(__file__).with_name("retail_sales_dataset.csv"))
    print(f"{'Month':8} {'Transactions':>12} {'Units':>8} {'Revenue':>14}")
    for month, record in sorted(months.items()):
        print(f"{month:8} {record['transactions']:12} {record['units']:8} {record['revenue']:14.2f}")
    print(f"Total amount mismatches: {len(mismatches)}")
    if mismatches:
        print("Transaction IDs:", ", ".join(mismatches))


if __name__ == "__main__":
    main()
