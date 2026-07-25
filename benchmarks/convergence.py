"""Compare convergence of vanilla CFR and CFR+ using exact exploitability."""
import argparse
import json
import platform
import sys
import time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cfrpoker.solver import Solver
from cfrpoker.evaluate import expected_value, exploitability


def benchmark(game, checkpoints):
    report = {"game": game, "python": platform.python_version(),
              "numpy": np.__version__, "platform": platform.platform(), "rows": []}
    for algorithm in ("cfr", "cfr+"):
        solver = Solver(game, algorithm)
        report["information_sets"] = len(solver.tree.keys)
        report["tree_nodes"] = len(solver.tree.nodes)
        elapsed = 0.0
        for n in checkpoints:
            start = time.perf_counter()
            p = solver.train(n - solver.iterations)
            elapsed += time.perf_counter() - start
            row = {"algorithm": algorithm, "iterations": n, "seconds": elapsed,
                   "exploitability": exploitability(solver.tree, p),
                   "value_p0": expected_value(solver.tree, p)}
            report["rows"].append(row)
            print(f"{algorithm:4s} {n:6d} {elapsed:8.3f}s  {row['exploitability']:.8f}")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", choices=["kuhn", "leduc"], default="leduc")
    parser.add_argument("--checkpoints", type=int, nargs="+", default=[100, 500, 1000, 2000, 5000])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if any(i < 1 for i in args.checkpoints) or args.checkpoints != sorted(set(args.checkpoints)):
        parser.error("checkpoints must be positive and strictly increasing")
    report = benchmark(args.game, args.checkpoints)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
