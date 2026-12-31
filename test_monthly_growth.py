import unittest
from datetime import date
from decimal import Decimal
from monthly_growth import monthly_growth

class GrowthTests(unittest.TestCase):
    def test_gap_and_year_boundary(self):
        rows = [{"date": date.fromisoformat(day), "quantity": 1, "total": Decimal(total)}
                for day,total in (("2023-12-01",10),("2024-01-01",15),("2024-03-01",20))]
        result = monthly_growth(rows)
        self.assertIsNone(result[0]["growth_fraction"])
        self.assertEqual(result[1]["growth_fraction"], Decimal(".5"))
        self.assertIsNone(result[2]["growth_fraction"])
    def test_zero_prior(self):
        rows=[{"date":date(2024,m,1),"quantity":1,"total":Decimal(t)} for m,t in ((1,0),(2,10))]
        self.assertIsNone(monthly_growth(rows)[1]["growth_fraction"])
