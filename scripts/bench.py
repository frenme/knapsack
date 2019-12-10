import random
import sys
import time

sys.path.insert(0, ".")

from knapsack.fast import best_value
from knapsack.greedy import greedy
from knapsack.solver import Item, solve


def make_items(count, seed):
    rng = random.Random(seed)
    return [Item("i%d" % index, rng.randint(1, 50), rng.randint(1, 100)) for index in range(count)]


def timed(function, items, capacity):
    start = time.time()
    function(items, capacity)
    return time.time() - start


def main():
    sizes = [int(arg) for arg in sys.argv[1:]] or [50, 200]
    for size in sizes:
        items = make_items(size, 1)
        for name, function in (("table", solve), ("fast", best_value), ("greedy", greedy)):
            print("%s %d %.4f" % (name, size, timed(function, items, 2000)))


if __name__ == "__main__":
    main()
