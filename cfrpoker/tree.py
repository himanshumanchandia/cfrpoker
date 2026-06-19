"""Compile all chance-weighted states into a shared information-set tree."""
from dataclasses import dataclass
from .games import roots


@dataclass
class Node:
    player: int
    info: int
    children: tuple[int, ...]
    utility: float
    chance: float
    depth: int


class GameTree:
    def __init__(self, game):
        self.game = game
        self.nodes = []
        self.keys = []
        self.actions = []
        self.owners = []
        self.lookup = {}
        self.roots = []
        for state, probability in roots(game):
            self.roots.append(self._visit(state, probability, 0))

    def _visit(self, state, chance, depth):
        i = len(self.nodes)
        self.nodes.append(None)
        if state.terminal:
            self.nodes[i] = Node(-1, -1, (), state.utility(), chance, depth)
            return i
        key, actions = state.infoset(), state.actions()
        if key not in self.lookup:
            self.lookup[key] = len(self.keys)
            self.keys.append(key)
            self.actions.append(actions)
            self.owners.append(state.player)
        info = self.lookup[key]
        if self.actions[info] != actions or self.owners[info] != state.player:
            raise ValueError("inconsistent information set")
        children = tuple(self._visit(state.step(a), chance, depth+1) for a in actions)
        self.nodes[i] = Node(state.player, info, children, 0.0, chance, depth)
        return i
