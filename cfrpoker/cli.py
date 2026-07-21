"""Command-line interface for training, evaluating, and toy play."""
import argparse
from .solver import Solver
from .evaluate import expected_value, exploitability
from .storage import load_strategy, save_strategy
from .play import play_human, simulate


def main(argv=None):
    parser = argparse.ArgumentParser(prog="cfrpoker")
    sub = parser.add_subparsers(dest="command", required=True)
    train = sub.add_parser("train")
    train.add_argument("--game", choices=["kuhn", "leduc"], default="leduc")
    train.add_argument("--algorithm", choices=["cfr", "cfr+"], default="cfr+")
    train.add_argument("--iterations", type=int, default=1000)
    train.add_argument("--average-delay", type=int, default=0)
    train.add_argument("--output", default="strategy.json")
    evaluate = sub.add_parser("evaluate")
    evaluate.add_argument("path")
    play = sub.add_parser("play")
    play.add_argument("path")
    play.add_argument("--seat", type=int, choices=[0, 1], default=0)
    play.add_argument("--seed", type=int)
    sample = sub.add_parser("simulate")
    sample.add_argument("path")
    sample.add_argument("--hands", type=int, default=1000)
    sample.add_argument("--seed", type=int, default=42)
    args = parser.parse_args(argv)
    if args.command == "train":
        solver = Solver(args.game, args.algorithm, args.average_delay)
        policy = solver.train(args.iterations)
        tree = solver.tree
        save_strategy(args.output, tree, policy)
        print(f"Saved {args.output}")
    else:
        tree, policy = load_strategy(args.path)
    if args.command == "play":
        play_human(tree, policy, args.seat, args.seed)
        return
    if args.command == "simulate":
        payoffs = simulate(tree, policy, args.hands, args.seed)
        print(f"Sample mean P0 payoff: {payoffs.mean():.6f}")
        return
    print(f"Game value (P0): {expected_value(tree, policy):.8f}")
    print(f"Exploitability: {exploitability(tree, policy):.8f} virtual chips/hand")


if __name__ == "__main__":
    main()
