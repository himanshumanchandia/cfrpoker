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


def best_response(tree, policy, player):
    """Return the responder's expected payoff and a deterministic policy.

    Nodes sharing an information set must choose the same action. Weight
    candidate values by chance and the *opponent's* reach only.
    """
    if player not in (0, 1):
        raise ValueError("player must be 0 or 1")
    policy = validate_strategy(policy, tree)
    reach = reaches(tree, policy)
    utility = tree.terminal_values.copy()
    response = policy.copy()
    sign = 1 if player == 0 else -1
    for ids, infos, children, valid in reversed(tree.layers):
        own = tree.players[infos] == player
        if np.any(own):
            own_ids, own_infos = ids[own], infos[own]
            candidates = utility[children[own]] * sign
            weights = tree.chance[own_ids] * reach[own_ids, 1-player]
            totals = np.zeros_like(policy)
            np.add.at(totals, own_infos, candidates * weights[:, None])
            totals[~tree.mask] = -np.inf
            unique = np.unique(own_infos)
            selected = np.argmax(totals[unique], axis=1)
            response[unique] = 0
            response[unique, selected] = 1
        utility[ids] = (utility[children] * response[infos] * valid).sum(axis=1)
    payoff = sign * np.dot(tree.chance[tree.roots], utility[tree.roots])
    return float(payoff), response


def exploitability(tree, policy):
    """Half the sum of both players' best-response gains (chips per hand)."""
    a, _ = best_response(tree, policy, 0)
    b, _ = best_response(tree, policy, 1)
    return max(0.0, (a + b) / 2)
