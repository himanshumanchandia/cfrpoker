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


def play_human(tree, policy, seat=0, seed=None):
    """One interactive practice hand. No stakes or real money."""
    policy = validate_strategy(policy, tree)
    if seat not in (0, 1):
        raise ValueError("seat must be zero or one")
    rng = np.random.default_rng(seed)
    state = sample_root(tree.game, rng)
    print(f"Your card: {RANKS[state.deal[seat]]}")
    revealed = False
    while not state.terminal:
        if tree.game == "leduc" and state.street == 1 and not revealed:
            print(f"Board: {RANKS[state.deal[2]]}")
            revealed = True
        actions = state.actions()
        if state.player == seat:
            options = ", ".join(f"{a}: {ACTION_NAMES[a]}" for a in actions)
            action = input(f"Choose [{options}]: ").strip().lower()
            if action not in actions:
                print("Invalid action")
                continue
        else:
            action = choose_action(state, tree, policy, rng)
            print(f"Bot: {ACTION_NAMES[action]}")
        state = state.step(action)
    print(f"Opponent card: {RANKS[state.deal[1-seat]]}")
    net = state.utility() * (1-2*seat)
    print(f"Net virtual chips: {net:+g}")
    return net
