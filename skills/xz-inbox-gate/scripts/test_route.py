import unittest
from route import route
class Tests(unittest.TestCase):
    def test_normal(self):
        r=route([{"id":"A","due":"2026-11-27","kind":"payment"},{"id":"B","kind":"summarize","requires_decision":False}],"2026-11-27")
        self.assertEqual([x["queue"] for x in r],["HUMAN_DECISION","PREPARE_SUMMARY"])
    def test_conflict(self):
        r=route([{"id":"A","due":"2026-11-27"},{"id":"A","due":"2026-11-28"}],"2026-11-27")
        self.assertEqual(r[0]["reasons"],["CONFLICTING_DUPLICATES"])
    def test_missing_due(self):
        r=route([{"id":"A"}],"2026-11-27")[0]
        self.assertIsNone(r["due"]);self.assertEqual(r["queue"],"NEEDS_EVIDENCE")
    def test_sensitive_actions(self):
        r=route([{"id":str(i),"kind":k,"requires_decision":False} for i,k in enumerate(["payment","delete","publish","send","permission_change"])],"2026-11-27")
        self.assertTrue(all(x["queue"]=="HUMAN_DECISION" for x in r))
    def test_identical_duplicate(self):
        self.assertEqual(len(route([{"id":"A"},{"id":"A"}],"2026-11-27")),1)
if __name__=="__main__":unittest.main(verbosity=2)
