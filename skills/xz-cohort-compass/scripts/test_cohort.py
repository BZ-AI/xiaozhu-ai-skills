import unittest
from cohort import assess
class Tests(unittest.TestCase):
    def test_normal(self):
        r=assess([{"id":"A","consented":True,"status":"blocked","due":"2026-11-26","updated":"2026-11-26"},{"id":"B","consented":True,"status":"complete"},{"id":"C","consented":True,"status":"exempt"}],"2026-11-28")
        self.assertEqual(r["completion_rate"],.5);self.assertEqual(r["queue"][0]["priority"],"OVERDUE")
    def test_exempt(self):
        self.assertIsNone(assess([{"id":"A","consented":True,"status":"exempt"}],"2026-11-28")["completion_rate"])
    def test_missing(self):
        self.assertEqual(assess([{"id":"A","consented":True,"status":"pending"}],"2026-11-28")["unknown"],1)
    def test_privacy(self):
        self.assertEqual(assess([{"id":"A","chat":"private"}],"2026-11-28")["eligible"],0)
    def test_duplicate(self):
        with self.assertRaises(ValueError): assess([{"id":"A","consented":True}]*2,"2026-11-28")
if __name__=="__main__":unittest.main(verbosity=2)
