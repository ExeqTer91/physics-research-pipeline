import unittest
import numpy as np
from src.metrics import diophantine_score
from src.model import solve_poles

class TestCore(unittest.TestCase):
    
    def test_diophantine_score_rational(self):
        # A rational number like 3/2 should have a very low score
        # when evaluated with max_q >= 2.
        r = 1.5
        score = diophantine_score(r, max_q=12)
        self.assertLess(score, 1e-10)
        
    def test_diophantine_score_irrational(self):
        # An irrational like phi should have a non-zero score
        phi = (1 + np.sqrt(5)) / 2
        score = diophantine_score(phi, max_q=12)
        self.assertGreater(score, 0.1)
        
    def test_solve_poles_zero_coupling(self):
        # If eps=0, poles should be exactly M2^2 and Ms^2
        M2 = 1.0
        Ms = 0.5
        pt, rt, ps, rs = solve_poles(Ms=Ms, eps=0.0, M2=M2)
        
        self.assertAlmostEqual(pt.real, M2**2)
        self.assertAlmostEqual(ps.real, Ms**2)
        self.assertAlmostEqual(rt.real, 1.0)
        self.assertAlmostEqual(rs.real, 0.0)

if __name__ == '__main__':
    unittest.main()
