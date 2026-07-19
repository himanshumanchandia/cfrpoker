import unittest
import numpy as np
from cfrpoker.solver import Solver
from cfrpoker.play import simulate


class PlayTests(unittest.TestCase):
    def test_seeded_rollout_reproducibility(self):
        s = Solver("kuhn")
        p = s.train(20)
        a = simulate(s.tree, p, 20, 2)
        b = simulate(s.tree, p, 20, 2)
        np.testing.assert_array_equal(a, b)
        self.assertTrue(set(a).issubset({-2, -1, 1, 2}))
