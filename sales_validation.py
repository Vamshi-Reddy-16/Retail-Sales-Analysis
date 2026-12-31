"""Read retail CSV with typed, reconciled transaction amounts."""
import csv
from datetime import date
from decimal import Decimal, InvalidOperation

def load_transactions(path):
    required={"Transaction ID","Date","Customer ID","Product Category","Quantity","Price per Unit","Total Amount"}
    rows, seen = [], set()
    with open(path,encoding="utf-8-sig",newline="") as source:
        reader=csv.DictReader(source)
        fields = reader.fieldnames or []
        if not required.issubset(fields):
            raise ValueError("Required transaction columns are missing")
        if any(not field.strip() for field in fields) or len({f.strip() for f in fields}) != len(fields):
            raise ValueError("Require unique nonempty column names")
        for line,row in enumerate(reader,2):
            try:
                if None in row or any(row[field] is None for field in fields):
                    raise ValueError("CSV row width mismatch")
                tid, customer, category = (row[key].strip() for key in ("Transaction ID","Customer ID","Product Category"))
                day=date.fromisoformat(row["Date"])
                qty=int(row["Quantity"])
                unit,total=Decimal(row["Price per Unit"]),Decimal(row["Total Amount"])
                if not all((tid,customer,category)) or tid in seen or qty<=0 or not all(x.is_finite() and x>=0 for x in (unit,total)) or qty*unit!=total:
                    raise ValueError("Invalid, duplicate, or unreconciled transaction")
            except (ValueError,TypeError,AttributeError,InvalidOperation) as error:
                raise ValueError(f"Line {line}: {error}") from error
            seen.add(tid)
            rows.append({"id":tid,"customer":customer,"category":category,"date":day,"quantity":qty,"total":total})
    return rows
