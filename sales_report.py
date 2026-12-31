"""Generate an aggregate retail sales report without notebook dependencies."""
import argparse
import json
from sales_validation import load_transactions
from sales_aggregates import summarize
from monthly_growth import monthly_growth

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    args=parser.parse_args()
    try:
        rows=load_transactions(args.csv)
    except (OSError,ValueError) as error:
        parser.error(str(error))
    print(json.dumps({"transaction_count":len(rows),"monthly":monthly_growth(rows),"categories":summarize(rows,"category")},default=str,indent=2))

if __name__=="__main__":
    main()
