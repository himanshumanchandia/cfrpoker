# cfrpoker

An educational, from-scratch Python/NumPy implementation of counterfactual
regret minimization (CFR) and CFR+, applied to small imperfect-information
poker games. Learn a strategy through self-play and measure its distance
from Nash equilibrium with exact best responses.

## Games

- **Kuhn:** J/Q/K, one private card each, ante 1, one optional bet of 1.
- **Leduc:** two copies of each rank, one private card each, ante 1; public
  board revealed between two capped betting rounds. Bet increments 2 and 4;
  at most two aggressive actions per round. A pair with the board beats
  high card, equal ranks split the pot. Player 0 acts first each round.

## Quick start

Requires Python 3.10+ and NumPy. Use a virtual environment if desired.

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
python -m cfrpoker train --game leduc --algorithm cfr+ --iterations 1000 --output strategy.json
python -m cfrpoker evaluate strategy.json
python -m cfrpoker play strategy.json
```

Practice mode uses virtual chips only. Use `x` to check, `r` to bet/raise,
`c` to call, and `f` to fold (Kuhn uses `b` to bet). You can choose
`--seat 1` when playing as the second player.

## Library

```python
from cfrpoker.solver import Solver
from cfrpoker.evaluate import exploitability, expected_value

solver = Solver("leduc", "cfr+")
policy = solver.train(1000)
print(exploitability(solver.tree, policy))
print(expected_value(solver.tree, policy))
```

The returned policy contains an action distribution per information set;
illegal padded actions have probability zero. Train additional iterations
by calling `train` again.

## Reproducible experiment

```bash
python benchmarks/convergence.py --game leduc --checkpoints 100 500 1000 2000 5000 --output results/leduc.json
python benchmarks/plot.py results/leduc.json results/leduc.svg
```

The harness records elapsed training time, exact exploitability, and game
value at each checkpoint. See [results](results/README.md) for the measured
run and [algorithm notes](docs/algorithm.md) for the computation.

## Scope

This is a small-game solver, not a real-money gambling tool or an optimal
full-size poker bot. Approximate equilibrium play can lose individual hands
even if the strategy has very low exploitability. Timing and convergence
depend on the selected rules and implementation.
