from knapsack.solver import PackResult, validate


def bounded(items, capacity):
    validate(items, capacity)
    pieces = []
    for item in items:
        left = item.count
        size = 1
        while left > 0:
            take = min(size, left)
            pieces.append((item, take))
            left -= take
            size *= 2
    count = len(pieces)
    table = []
    for _ in range(count + 1):
        table.append([0] * (capacity + 1))
    for index in range(1, count + 1):
        item, take = pieces[index - 1]
        weight = item.weight * take
        value = item.value * take
        for cap in range(capacity + 1):
            best = table[index - 1][cap]
            if weight <= cap:
                other = table[index - 1][cap - weight] + value
                if other > best:
                    best = other
            table[index][cap] = best
    chosen = []
    cap = capacity
    for index in range(count, 0, -1):
        if table[index][cap] != table[index - 1][cap]:
            item, take = pieces[index - 1]
            chosen.extend([item] * take)
            cap -= item.weight * take
    return PackResult(table[count][capacity], chosen)
