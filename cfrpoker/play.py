"""Sample toy-game hands without using hidden cards in policy lookups."""
import numpy as np
from .games import roots
from .strategy import validate_strategy

RANKS = ("J", "Q", "K")
ACTION_NAMES = {"x": "check", "b": "bet", "r": "bet/raise", "f": "fold", "c": "call"}


def sample_root(game, rng):
    choices = roots(game)
    index = rng.choice(len(choices), p=[p for _, p in choices])
    return choices[index][0]


def choose_action(state, tree, policy, rng):
    info = tree.lookup[state.infoset()]
    actions = state.actions()
    return str(rng.choice(actions, p=policy[info, :len(actions)]))


def simulate(tree, policy, hands=1000, seed=42):
    policy = validate_strategy(policy, tree)
    if type(hands) is not int or hands <= 0:
        raise ValueError("hands must be a positive integer")
    rng = np.random.default_rng(seed)
    payoffs = []
    for _ in range(hands):
        state = sample_root(tree.game, rng)
        while not state.terminal:
            state = state.step(choose_action(state, tree, policy, rng))
        payoffs.append(state.utility())
    return np.asarray(payoffs)
