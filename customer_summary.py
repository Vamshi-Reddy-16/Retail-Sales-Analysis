"""RFM features using a declared observation cutoff."""
from decimal import Decimal

def customer_rfm(rows, as_of):
    groups={}
    for row in rows:
        if row["date"]>as_of:
            continue
        key=row["customer"]
        item=groups.setdefault(key,{"last":row["date"],"frequency":0,"monetary":Decimal(0)})
        item["last"]=max(item["last"],row["date"])
        item["frequency"]+=1
        item["monetary"]+=row["total"]
    return [{"customer":key,"recency_days":(as_of-item["last"]).days,
             "frequency":item["frequency"],"monetary":item["monetary"]}
            for key,item in sorted(groups.items())]
