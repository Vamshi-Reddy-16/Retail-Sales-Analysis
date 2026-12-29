"""Exact-decimal revenue summaries over validated transactions."""
from collections import defaultdict
from decimal import Decimal

def summarize(rows, group="month"):
    if group not in {"month","category"}:
        raise ValueError("Group must be month or category")
    groups=defaultdict(lambda: {"transactions":0,"units":0,"revenue":Decimal(0)})
    for row in rows:
        key=row["date"].strftime("%Y-%m") if group=="month" else row["category"]
        item=groups[key]
        item["transactions"]+=1
        item["units"]+=row["quantity"]
        item["revenue"]+=row["total"]
    return [{"group":key,**groups[key]} for key in sorted(groups)]
