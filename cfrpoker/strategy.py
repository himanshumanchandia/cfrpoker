"""Behavior strategies and regret matching."""
import numpy as np


def normalize(weights, mask):
    values = np.where(mask, weights, 0.0)
    totals = values.sum(axis=1, keepdims=True)
    return np.divide(values, totals, out=mask.astype(float) / mask.sum(axis=1, keepdims=True),
                     where=totals > 0)


def regret_matching(regret, mask):
    return normalize(np.maximum(regret, 0), mask)


def validate_strategy(strategy, tree):
    values = np.asarray(strategy, dtype=float)
    if values.shape != tree.mask.shape or not np.all(np.isfinite(values)):
        raise ValueError("invalid strategy shape or values")
    if np.any(values < 0) or np.any(values[~tree.mask] != 0) or not np.allclose(values.sum(axis=1), 1):
        raise ValueError("rows must be legal probability distributions")
    return values
