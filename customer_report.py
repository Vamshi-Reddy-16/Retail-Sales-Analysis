"""Generate customer RFM as of an explicit observation cutoff."""
import argparse
import json
from datetime import date
from customer_summary import customer_rfm
from sales_validation import load_transactions

def build_report(rows, as_of):
    return {"as_of": as_of.isoformat(), "customers": customer_rfm(rows, as_of)}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--as-of", required=True, type=date.fromisoformat,
                        help="Inclusive YYYY-MM-DD observation cutoff")
    args=parser.parse_args()
    try:
        print(json.dumps(build_report(load_transactions(args.csv), args.as_of), default=str, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))

if __name__ == "__main__":
    main()
