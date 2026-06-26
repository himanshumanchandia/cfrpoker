"""Exact policy value and information-set constrained best responses."""
import numpy as np
from .strategy import validate_strategy


def reaches(tree, policy):
    reach = np.zeros((len(tree.nodes), 2))
    reach[tree.roots] = 1
    for ids, infos, children, valid in tree.layers:
        players = tree.players[infos]
        probabilities = policy[infos]
        parent = np.broadcast_to(reach[ids, None, :], (*children.shape, 2)).copy()
        rows = np.arange(len(ids))[:, None]
        cols = np.arange(tree.width)[None, :]
        parent[rows, cols, players[:, None]] *= probabilities
        reach[children[valid]] = parent[valid]
    return reach


def values(tree, policy):
    utility = tree.terminal_values.copy()
    for ids, infos, children, valid in reversed(tree.layers):
        utility[ids] = (utility[children] * policy[infos] * valid).sum(axis=1)
    return utility


def expected_value(tree, policy):
    policy = validate_strategy(policy, tree)
    utility = values(tree, policy)
    return float(np.dot(tree.chance[tree.roots], utility[tree.roots]))
