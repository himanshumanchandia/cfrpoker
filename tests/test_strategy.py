import unittest
import numpy as np
from cfrpoker.strategy import regret_matching, validate_strategy
from cfrpoker.tree import GameTree


class StrategyTests(unittest.TestCase):
    def test_regret_matching_masks(self):
        mask = np.array([[True, True, False], [True, True, True]])
        actual = regret_matching(np.array([[2, 1, 99], [-1, -3, 0]]), mask)
        np.testing.assert_allclose(actual, [[2/3, 1/3, 0], [1/3, 1/3, 1/3]])

    def test_validate_rejects_invalid_distribution(self):
        tree = GameTree("kuhn")
        with self.assertRaises(ValueError):
            validate_strategy(np.ones(tree.mask.shape), tree)
