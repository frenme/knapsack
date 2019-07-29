import argparse
import sys

from knapsack.bnb import branch_and_bound
from knapsack.bounded import bounded
from knapsack.brute import brute_force
from knapsack.greedy import greedy
from knapsack.reader import read_items
from knapsack.report import format_text
from knapsack.solver import solve
from knapsack.unbounded import unbounded

ALGOS = {
    "dp": solve,
    "greedy": greedy,
    "brute": brute_force,
    "bnb": branch_and_bound,
    "unbounded": unbounded,
    "bounded": bounded,
}


def build_parser():
    parser = argparse.ArgumentParser(prog="knapsack")
    parser.add_argument("path")
    parser.add_argument("capacity", type=int)
    parser.add_argument("--algo", choices=sorted(ALGOS), default="dp")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        items = read_items(args.path)
        result = ALGOS[args.algo](items, args.capacity)
    except ValueError as error:
        print("error: %s" % error)
        return 1
    print(format_text(result))
    print("time O(n*W) memory O(n*W)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
