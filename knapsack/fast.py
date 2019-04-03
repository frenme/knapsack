from knapsack.solver import validate


def best_value(items, capacity):
    validate(items, capacity)
    row = [0] * (capacity + 1)
    for item in items:
        for cap in range(capacity, item.weight - 1, -1):
            candidate = row[cap - item.weight] + item.value
            if candidate > row[cap]:
                row[cap] = candidate
    return row[capacity]
