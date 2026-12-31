import unittest
from datetime import date
from decimal import Decimal
from customer_report import build_report

class CustomerReportTests(unittest.TestCase):
    def test_cutoff_excludes_future_customers(self):
        rows=[{"customer":name,"date":date(2024,1,day),"total":Decimal(amount)}
              for name,day,amount in (("A",1,10),("A",2,20),("B",3,99))]
        result=build_report(rows,date(2024,1,2))
        self.assertEqual(result["as_of"],"2024-01-02")
        self.assertEqual(result["customers"],[
            {"customer":"A","frequency":2,"recency_days":0,"monetary":Decimal(30)}])
