"""Calculate month-over-month sales growth without treating gaps as prior months."""
from decimal import Decimal
from sales_aggregates import summarize

def monthly_growth(rows):
    months = summarize(rows)
    totals = {r["group"]: r["revenue"] for r in months}
    result = []
    for r in months:
        year, month = map(int, r["group"].split("-"))
        previous = f"{year-1:04d}-12" if month == 1 else f"{year:04d}-{month-1:02d}"
        prior = totals.get(previous)
        growth = (r["revenue"] - prior) / prior if prior is not None and prior != Decimal(0) else None
        result.append({**r, "previous_month_revenue": prior, "growth_fraction": growth})
    return result
