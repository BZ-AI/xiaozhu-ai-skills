import unittest
from audit import audit
class Tests(unittest.TestCase):
    def sample(self):
        identity=dict(domain="example.test",repository="demo/repo",deployment="demo",source_directory="demo-src")
        return dict(expected=identity.copy(),observed=identity.copy(),tests=[dict(command="test",exit_code=0,evidence="synthetic result")],security_review=True,rollback_verified=True,approval=True,rollback_version="v1")
    def test_pass(self):
        self.assertEqual(audit(self.sample())["status"],"PASS")
        self.assertFalse(audit(self.sample())["deploy"])
    def test_mismatch(self):
        x=self.sample();x["observed"]["repository"]="other";self.assertEqual(audit(x)["status"],"BLOCKED")
    def test_missing(self):
        x=self.sample();x["tests"]=[];self.assertEqual(audit(x)["status"],"UNKNOWN")
    def test_failure(self):
        x=self.sample();x["tests"][0]["exit_code"]=1;self.assertEqual(audit(x)["status"],"BLOCKED")
    def test_no_approval(self):
        x=self.sample();x["approval"]=False;self.assertEqual(audit(x)["status"],"BLOCKED")
if __name__=="__main__":unittest.main(verbosity=2)
