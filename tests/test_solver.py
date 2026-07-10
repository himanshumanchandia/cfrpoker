import unittest
import numpy as np
from cfrpoker.solver import Solver
from cfrpoker.evaluate import expected_value, exploitability


class SolverTests(unittest.TestCase):
    def test_cfr_kuhn_converges(self):
        s = Solver("kuhn")
        initial = exploitability(s.tree, s.average_strategy())
        p = s.train(500)
        self.assertLess(exploitability(s.tree, p), initial / 10)
        self.assertAlmostEqual(expected_value(s.tree, p), -1/18, delta=0.012)

    def test_cfr_plus_nonnegative_regrets_and_convergence(self):
        s = Solver("kuhn", "cfr+")
        p = s.train(500)
        self.assertTrue(np.all(s.regret >= 0))
        self.assertLess(exploitability(s.tree, p), 0.004)
        self.assertAlmostEqual(expected_value(s.tree, p), -1/18, delta=0.005)

    def test_training_continuation(self):
        a, b = Solver("kuhn", "cfr+"), Solver("kuhn", "cfr+")
        a.train(15)
        a.train(25)
        b.train(40)
        np.testing.assert_array_equal(a.average_strategy(), b.average_strategy())

    def test_leduc_cfr_plus_regression(self):
        solver = Solver("leduc", "cfr+")
        p = solver.train(600)
        self.assertLess(exploitability(solver.tree, p), 0.002)
        self.assertAlmostEqual(expected_value(solver.tree, p), -0.0856, delta=0.002)

    def test_invalid_iterations(self):
        solver = Solver("kuhn")
        for invalid in (-1, 1.2, True):
            with self.assertRaises(ValueError):
                solver.train(invalid)
