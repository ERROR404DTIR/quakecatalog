import unittest
from main import summarize

class QuakeCatalogTests(unittest.TestCase):
    def test_summary(self):
        rows=[{"time":"2026-01-01T00:00:00Z","latitude":"10","longitude":"20","depth_km":"5","magnitude":"3.2"},{"time":"2026-01-02T00:00:00Z","latitude":"-5","longitude":"30","depth_km":"12","magnitude":"6.1"}]
        out=summarize(rows)
        self.assertEqual(out["count"],2)
        self.assertEqual(out["magnitude_bins"]["6+"],1)
    def test_bad_coordinates(self):
        row={"time":"2026-01-01T00:00:00Z","latitude":"100","longitude":"0","depth_km":"5","magnitude":"2"}
        self.assertEqual(summarize([row])["count"],0)
if __name__=="__main__": unittest.main()
