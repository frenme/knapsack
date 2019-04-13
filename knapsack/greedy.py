from knapsack.solver import PackResult, validate


def greedy(items, capacity):
    validate(items, capacity)
    order = sorted(items, key=lambda item: item.ratio, reverse=True)
    left = capacity
    total = 0
    chosen = []
    for item in order:
        if item.weight <= left:
            chosen.append(item)
            left -= item.weight
            total += item.value
    return PackResult(total, chosen)
