import argparse
import sys
import time

from knapsack import __version__
from knapsack.bnb import branch_and_bound
from knapsack.bounded import bounded
from knapsack.brute import brute_force
from knapsack.greedy import greedy
from knapsack.reader import parse_lines, read_items
from knapsack.report import format_csv, format_json, format_table, format_text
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

FORMATS = {
    "text": format_text,
    "table": format_table,
    "json": format_json,
    "csv": format_csv,
}


SORTS = {
    "none": None,
    "name": lambda item: item.name,
    "weight": lambda item: item.weight,
    "value": lambda item: -item.value,
    "ratio": lambda item: -item.ratio,
}


def build_parser():
    parser = argparse.ArgumentParser(prog="knapsack")
    parser.add_argument("--version", action="version", version="knapsack " + __version__)
    parser.add_argument("path", help="items file, or - to read standard input")
    parser.add_argument("capacity", type=int, help="size of the bag")
    parser.add_argument("--algo", choices=sorted(ALGOS), default="dp", help="solver to use")
    parser.add_argument("--format", choices=sorted(FORMATS), default="text", help="output format")
    parser.add_argument("--sort", choices=sorted(SORTS), default="none", help="order of chosen items")
    parser.add_argument("--quiet", action="store_true", help="print only the total value")
    parser.add_argument("--verbose", action="store_true", help="print the running time")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    start = time.time()
    try:
        if args.path == "-":
            items = parse_lines(sys.stdin)
        else:
            items = read_items(args.path)
        result = ALGOS[args.algo](items, args.capacity)
    except (OSError, ValueError) as error:
        print("error: %s" % error)
        return 1
    if SORTS[args.sort] is not None:
        result.chosen = sorted(result.chosen, key=SORTS[args.sort])
    if args.quiet:
        print(result.total_value)
        return 0
    print(FORMATS[args.format](result))
    if args.format == "text":
        print("time O(n*W) memory O(n*W)")
    if args.verbose:
        print("seconds %.4f" % (time.time() - start))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
