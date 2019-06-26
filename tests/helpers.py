import os
import random
import tempfile

from knapsack.solver import Item


def random_items(seed, count, max_weight=9, max_value=20):
    rng = random.Random(seed)
    return [Item("i%d" % index, rng.randint(1, max_weight), rng.randint(0, max_value)) for index in range(count)]


def write_temp(text, suffix):
    handle = tempfile.NamedTemporaryFile(mode="w", suffix=suffix, delete=False)
    handle.write(text)
    handle.close()
    return handle.name


def remove_quietly(path):
    if os.path.exists(path):
        os.remove(path)
