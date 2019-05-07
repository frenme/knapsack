from knapsack.solver import PackResult, validate


def unbounded(items, capacity):
    validate(items, capacity)
    best = [0] * (capacity + 1)
    pick = [None] * (capacity + 1)
    for cap in range(1, capacity + 1):
        best[cap] = best[cap - 1]
        for index, item in enumerate(items):
            if item.weight <= cap:
                candidate = best[cap - item.weight] + item.value
                if candidate > best[cap]:
                    best[cap] = candidate
                    pick[cap] = index
    chosen = []
    cap = capacity
    while cap > 0:
        if pick[cap] is None:
            cap -= 1
        else:
            item = items[pick[cap]]
            chosen.append(item)
            cap -= item.weight
    return PackResult(best[capacity], chosen)
