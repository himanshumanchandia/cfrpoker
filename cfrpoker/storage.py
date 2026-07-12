"""Portable strategy files indexed by information-set key."""
import json
from pathlib import Path
import numpy as np
from .tree import GameTree
from .strategy import validate_strategy


def save_strategy(path, tree, policy):
    policy = validate_strategy(policy, tree)
    payload = {"format": 1, "game": tree.game, "strategy": {
        key: {action: float(policy[i, j]) for j, action in enumerate(tree.actions[i])}
        for i, key in enumerate(tree.keys)
    }}
    Path(path).write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def load_strategy(path):
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if payload.get("format") != 1:
        raise ValueError("unsupported strategy format")
    tree = GameTree(payload["game"])
    data = payload["strategy"]
    if set(data) != set(tree.keys):
        raise ValueError("information sets do not match the selected game")
    policy = np.zeros(tree.mask.shape)
    for i, key in enumerate(tree.keys):
        if set(data[key]) != set(tree.actions[i]):
            raise ValueError(f"incorrect actions at {key}")
        policy[i, :len(tree.actions[i])] = [data[key][a] for a in tree.actions[i]]
    return tree, validate_strategy(policy, tree)
