import unittest
import numpy as np
from cfrpoker.tree import GameTree
from cfrpoker.strategy import normalize
from cfrpoker.evaluate import expected_value, reaches


class EvalTests(unittest.TestCase):
    def test_uniform_kuhn_value(self):
        tree = GameTree("kuhn")
        policy = normalize(np.ones(tree.mask.shape), tree.mask)
        self.assertAlmostEqual(expected_value(tree, policy), 0.125)

    def test_reach_is_player_specific(self):
        tree = GameTree("kuhn")
        policy = normalize(np.ones(tree.mask.shape), tree.mask)
        reach = reaches(tree, policy)
        np.testing.assert_allclose(reach[tree.roots], 1)
        first = tree.nodes[tree.roots[0]].children[0]
        np.testing.assert_allclose(reach[first], [0.5, 1])

    def test_best_response_against_uniform(self):
        from cfrpoker.evaluate import best_response, exploitability
        tree = GameTree("kuhn")
        policy = normalize(np.ones(tree.mask.shape), tree.mask)
        a, p0 = best_response(tree, policy, 0)
        b, p1 = best_response(tree, policy, 1)
        self.assertAlmostEqual(a, expected_value(tree, p0))
        self.assertAlmostEqual(b, -expected_value(tree, p1))
        self.assertAlmostEqual(exploitability(tree, policy), (a+b)/2)
        self.assertGreater(exploitability(tree, policy), 0.1)
