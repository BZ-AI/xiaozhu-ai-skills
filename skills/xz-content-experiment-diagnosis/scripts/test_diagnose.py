import unittest
from diagnose import diagnose
class Tests(unittest.TestCase):
    def row(self,**kw):
        x=dict(impressions=1000,clicks=20,engaged=10,nested_comparable=True,min_denominator=10,baseline_ctr=.05,baseline_engagement=.2);x.update(kw);return x
    def test_ctr(self):
        r=diagnose(self.row());self.assertEqual(r["ctr"],.02);self.assertEqual(r["stage"],"CTR")
    def test_no_data(self):self.assertEqual(diagnose(self.row(impressions=0,clicks=0,engaged=0))["status"],"INSUFFICIENT")
    def test_bad_scope(self):self.assertEqual(diagnose(self.row(engaged=120))["status"],"INVALID_SCOPE")
    def test_small_sample(self):self.assertIsNone(diagnose(self.row(min_denominator=100))["engagement_rate"])
    def test_no_baseline(self):self.assertEqual(diagnose(self.row(baseline_ctr=None))["status"],"BASELINE_REQUIRED")
if __name__=="__main__":unittest.main(verbosity=2)
