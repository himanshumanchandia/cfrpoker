"""Exact chance distribution over rank deals."""
from collections import Counter
from itertools import permutations


def kuhn_deals():
    return [(tuple(d), 1 / 6) for d in permutations(range(3), 2)]


def leduc_deals():
    # Six physical cards: two of each rank. Aggregate equivalent rank deals.
    counts = Counter(tuple(card // 2 for card in d)
                     for d in permutations(range(6), 3))
    return [(deal, count / 120) for deal, count in sorted(counts.items())]
