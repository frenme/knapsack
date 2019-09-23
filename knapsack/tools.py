from knapsack.solver import validate


def values_for_capacities(items, capacities):
    if len(capacities) == 0:
        return []
    top = max(capacities)
    validate(items, top)
    for capacity in capacities:
        if type(capacity) is not int or capacity < 0:
            raise ValueError("capacity must be zero or more")
    row = [0] * (top + 1)
    for item in items:
        for cap in range(top, item.weight - 1, -1):
            candidate = row[cap - item.weight] + item.value
            if candidate > row[cap]:
                row[cap] = candidate
    return [row[capacity] for capacity in capacities]
