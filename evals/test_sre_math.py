import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import sre_math as m
class TestSRE(unittest.TestCase):
    def test_availability(self): self.assertAlmostEqual(m.availability(999,1),.999)
    def test_yield(self): self.assertAlmostEqual(m.yield_fraction(998,1000),.998)
    def test_budget(self): self.assertAlmostEqual(m.error_budget(.999),.001)
    def test_consumption(self): self.assertAlmostEqual(m.consumption(998,1000,.999),2)
    def test_zero_failures(self): self.assertEqual(m.consumption(1000,1000,.999),0)
    def test_retries(self): self.assertEqual(m.retry_bound([3,3,3]),64)
    def test_no_retries(self): self.assertEqual(m.retry_bound([0,0]),1)
    def test_invalid_duration(self):
        for x in [(0,0),(-1,2),(float('nan'),1)]:
            with self.assertRaises(ValueError): m.availability(*x)
    def test_invalid_counts(self):
        for x in [(1,0),(4,3),(True,1),(1.0,2)]:
            with self.assertRaises(ValueError): m.yield_fraction(*x)
    def test_invalid_target(self):
        for x in [-1,1.1,float('inf'),True]:
            with self.assertRaises(ValueError): m.error_budget(x)
    def test_zero_budget(self):
        with self.assertRaises(ValueError): m.consumption(1,1,1)
    def test_invalid_retries(self):
        for x in [[],[True],[-1],[1.5]]:
            with self.assertRaises(ValueError): m.retry_bound(x)
if __name__=='__main__': unittest.main()
