import itertools

from knapsack.solver import PackResult, validate


def brute_force(items, capacity):
    validate(items, capacity)
    if len(items) > 18:
        raise ValueError("too many items for brute force")
    best_value = 0
    best_set = ()
    for size in range(len(items) + 1):
        for combo in itertools.combinations(items, size):
            weight = sum(item.weight for item in combo)
            if weight > capacity:
                continue
            value = sum(item.value for item in combo)
            if value > best_value:
                best_value = value
                best_set = combo
    return PackResult(best_value, list(best_set))
