import sys

from knapsack.reader import read_items
from knapsack.solver import solve


def main(argv):
    if len(argv) != 3:
        print("usage: python -m knapsack.cli <items-file> <capacity>")
        return 2
    path = argv[1]
    try:
        capacity = int(argv[2])
    except ValueError:
        print("capacity must be an integer")
        return 2
    try:
        items = read_items(path)
        result = solve(items, capacity)
    except ValueError as error:
        print("error: %s" % error)
        return 1
    print("value %s" % result.total_value)
    if len(result.chosen) == 0:
        print("no items")
    else:
        for item in result.chosen:
            print("%s %s %s" % (item.name, item.weight, item.value))
    print("time O(n*W) memory O(n*W)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
