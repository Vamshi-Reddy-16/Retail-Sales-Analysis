import tempfile
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path
from sales_validation import load_transactions
from sales_aggregates import summarize
from customer_summary import customer_rfm

HEADER="Transaction ID,Date,Customer ID,Product Category,Quantity,Price per Unit,Total Amount\n"
class SalesTests(unittest.TestCase):
    def load(self,body):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/"sales.csv"
            path.write_text(HEADER+body,encoding="utf-8")
            return load_transactions(path)
    def test_reconciliation(self):
        with self.assertRaises(ValueError):
            self.load("1,2024-01-01,A,Books,2,5,9\n")
    def test_width(self):
        for row in ("1,2024-01-01,A,Books,2,5,10,extra\n", "1,2024-01-01,A,Books,2,5\n"):
            with self.assertRaisesRegex(ValueError, "row width"):
                self.load(row)
    def test_duplicate(self):
        line="1,2024-01-01,A,Books,2,5,10\n"
        with self.assertRaises(ValueError):
            self.load(line+line)
    def test_summary(self):
        rows=self.load("1,2024-01-01,A,Books,2,5,10\n2,2024-01-02,A,Books,1,3,3\n")
        self.assertEqual(summarize(rows)[0]["revenue"],Decimal(13))
        self.assertEqual(summarize(rows,"category")[0]["units"],3)
    def test_rfm(self):
        rows=self.load("1,2024-01-01,A,Books,2,5,10\n2,2024-01-05,A,Books,1,3,3\n")
        result=customer_rfm(rows,date(2024,1,3))[0]
        self.assertEqual((result["recency_days"],result["frequency"],result["monetary"]),(2,1,Decimal(10)))

if __name__=="__main__":
    unittest.main()
