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

    def test_known_kuhn_equilibrium(self):
        from cfrpoker.evaluate import exploitability
        tree = GameTree("kuhn")
        policy = np.zeros(tree.mask.shape)
        for i, key in enumerate(tree.keys):
            _, player, rank, history = key.split(":")
            rank = int(rank)
            if history in ("", "x"):
                bet = (1/3, 0, 1)[rank]
                policy[i] = [1-bet, bet]
            elif history == "b":
                call = (0, 1/3, 1)[rank]
                policy[i] = [1-call, call]
            else:
                call = (0, 2/3, 1)[rank]
                policy[i] = [1-call, call]
        self.assertAlmostEqual(expected_value(tree, policy), -1/18, places=12)
        self.assertLess(exploitability(tree, policy), 1e-12)

    def test_best_response_matches_exhaustive_pure_strategies(self):
        from itertools import product
        from cfrpoker.evaluate import best_response
        tree = GameTree("kuhn")
        policy = normalize(np.random.default_rng(11).random(tree.mask.shape), tree.mask)
        for player in (0, 1):
            owned = np.flatnonzero(tree.players == player)
            best = float("-inf")
            for choice in product((0, 1), repeat=len(owned)):
                candidate = policy.copy()
                candidate[owned] = 0.0
                candidate[owned, choice] = 1.0
                best = max(best, (1 - 2 * player) * expected_value(tree, candidate))
            self.assertAlmostEqual(best_response(tree, policy, player)[0], best)
