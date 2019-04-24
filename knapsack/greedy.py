from knapsack.solver import PackResult, validate


def greedy(items, capacity):
    validate(items, capacity)
    order = sorted(items, key=lambda item: (-item.ratio, item.name))
    left = capacity
    total = 0
    chosen = []
    for item in order:
        if item.weight <= left:
            chosen.append(item)
            left -= item.weight
            total += item.value
    return PackResult(total, chosen)


def fractional(items, capacity):
    validate(items, capacity)
    order = sorted(items, key=lambda item: item.ratio, reverse=True)
    left = float(capacity)
    total = 0.0
    parts = []
    for item in order:
        if left <= 0:
            break
        take = min(1.0, left / item.weight)
        total += item.value * take
        left -= item.weight * take
        parts.append((item, take))
    return total, parts
