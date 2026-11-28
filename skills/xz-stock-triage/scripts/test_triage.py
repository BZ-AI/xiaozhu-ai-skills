import unittest
from triage import triage
class Tests(unittest.TestCase):
    def test_normal(self):
        r=triage([{"sku":"A","units":60,"stock":20}],30)[0]
        self.assertEqual((r["daily_units"],r["stock_days"]),(2,10))
    def test_zero(self):
        r=triage([{"sku":"A","units":0,"stock":12}],30)[0]
        self.assertIsNone(r["stock_days"]);self.assertIn("ZERO_SALES",r["flags"])
    def test_invalid(self):
        r=triage([{"sku":"A","units":1,"stock":-3}],30)[0]
        self.assertIsNone(r["gross_profit"]);self.assertIn("INVALID_QUANTITY",r["flags"])
    def test_duplicate(self):
        with self.assertRaises(ValueError): triage([{"sku":"A"},{"sku":"A"}],30)
    def test_invalid_days(self):
        with self.assertRaises(ValueError): triage([],0)
    def test_thresholds(self):
        r=triage([{"sku":"A","units":30,"stock":2,"revenue":120,"cost_of_goods_sold":80}],30,2,3)[0]
        self.assertEqual(r["gross_profit"],40);self.assertIn("LOW_STOCK_REVIEW",r["flags"]);self.assertIn("SLOW_REVIEW",r["flags"])
if __name__=="__main__":unittest.main(verbosity=2)
