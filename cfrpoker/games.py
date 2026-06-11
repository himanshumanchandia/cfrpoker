"""Immutable game states with player-zero net-chip utilities."""
from dataclasses import dataclass
from .deals import kuhn_deals, leduc_deals


@dataclass(frozen=True)
class Kuhn:
    deal: tuple[int, int]
    history: str = ""

    @property
    def terminal(self):
        return self.history in {"xx", "bf", "bc", "xbf", "xbc"}

    @property
    def player(self):
        return len(self.history) % 2

    def actions(self):
        if self.terminal:
            return ()
        return ("f", "c") if self.history.endswith("b") else ("x", "b")

    def step(self, action):
        if action not in self.actions():
            raise ValueError("illegal Kuhn action")
        return Kuhn(self.deal, self.history + action)

    def infoset(self):
        return f"K:{self.player}:{self.deal[self.player]}:{self.history}"

    def utility(self):
        if not self.terminal:
            raise ValueError("utility requires a terminal state")
        if self.history.endswith("f"):
            return 1.0 if self.history == "bf" else -1.0
        amount = 1 if self.history == "xx" else 2
        return float(amount if self.deal[0] > self.deal[1] else -amount)


def roots(game):
    if game == "kuhn":
        return [(Kuhn(deal), p) for deal, p in kuhn_deals()]
    raise ValueError(f"unknown game: {game}")


@dataclass(frozen=True)
class Leduc:
    """Two betting rounds, ante 1, bet increments 2/4, two bets per round."""
    deal: tuple[int, int, int]
    street: int = 0
    player: int = 0
    histories: tuple[str, str] = ("", "")
    committed: tuple[int, int] = (1, 1)
    paid: tuple[int, int] = (0, 0)
    bets: int = 0
    terminal: bool = False
    folded: int | None = None

    @property
    def to_call(self):
        return max(self.paid) - self.paid[self.player]

    def actions(self):
        if self.terminal:
            return ()
        if self.to_call:
            return ("f", "c", "r") if self.bets < 2 else ("f", "c")
        return ("x", "r") if self.bets < 2 else ("x",)
