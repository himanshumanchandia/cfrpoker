"""Full-tree counterfactual regret minimization."""
import numpy as np
from .tree import GameTree
from .strategy import normalize, regret_matching
from .evaluate import reaches, values


class Solver:
    def __init__(self, game="leduc"):
        self.tree = GameTree(game)
        self.regret = np.zeros(self.tree.mask.shape)
        self.strategy_sum = np.zeros_like(self.regret)
        self.iterations = 0

    def current_strategy(self):
        return regret_matching(self.regret, self.tree.mask)

    def average_strategy(self):
        return normalize(self.strategy_sum, self.tree.mask)

    def _pass(self, policy, player=None, weight=1):
        tree = self.tree
        reach = reaches(tree, policy)
        utility = values(tree, policy)
        changes = np.zeros_like(self.regret)
        for ids, infos, children, valid in tree.layers:
            owners = tree.players[infos]
            keep = np.ones(len(ids), dtype=bool) if player is None else owners == player
            ids, infos, children, valid, owners = [x[keep] for x in (ids, infos, children, valid, owners)]
            sign = 1 - 2 * owners
            cf = tree.chance[ids] * reach[ids, 1-owners]
            advantage = (utility[children] - utility[ids, None]) * sign[:, None]
            np.add.at(changes, infos, advantage * cf[:, None] * valid)
            own = tree.chance[ids] * reach[ids, owners]
            np.add.at(self.strategy_sum, infos, weight * own[:, None] * policy[infos])
        return changes

    def step(self):
        self.regret += self._pass(self.current_strategy())
        self.iterations += 1

    def train(self, iterations):
        if isinstance(iterations, bool) or not isinstance(iterations, int) or iterations < 0:
            raise ValueError("iterations must be a nonnegative integer")
        for _ in range(iterations):
            self.step()
        return self.average_strategy()
