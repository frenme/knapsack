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


def min_weight_for_value(items, target):
    validate(items, 0)
    if type(target) is not int or target < 0:
        raise ValueError("target must be zero or more")
    if target == 0:
        return 0
    limit = sum(item.weight for item in items) + 1
    best = [limit] * (target + 1)
    best[0] = 0
    for item in items:
        for goal in range(target, 0, -1):
            before = max(0, goal - item.value)
            if best[before] + item.weight < best[goal]:
                best[goal] = best[before] + item.weight
    if best[target] >= limit:
        return None
    return best[target]


def can_make(numbers, target):
    if target < 0:
        return False
    reach = 1
    for number in numbers:
        if number < 0:
            raise ValueError("numbers must not be negative")
        reach |= reach << number
    return bool((reach >> target) & 1)


def can_split(numbers):
    total = sum(numbers)
    if total % 2 == 1:
        return False
    return can_make(numbers, total // 2)


def solve_exact(items, capacity):
    validate(items, capacity)
    row = [None] * (capacity + 1)
    row[0] = 0
    for item in items:
        for cap in range(capacity, item.weight - 1, -1):
            before = row[cap - item.weight]
            if before is not None and (row[cap] is None or before + item.value > row[cap]):
                row[cap] = before + item.value
    return row[capacity]


def best_with_limit(items, capacity, limit):
    validate(items, capacity)
    if type(limit) is not int or limit < 0:
        raise ValueError("limit must be zero or more")
    rows = [[0] * (capacity + 1) for _ in range(limit + 1)]
    for item in items:
        for used in range(limit, 0, -1):
            for cap in range(capacity, item.weight - 1, -1):
                candidate = rows[used - 1][cap - item.weight] + item.value
                if candidate > rows[used][cap]:
                    rows[used][cap] = candidate
    return rows[limit][capacity]


def build_table(items, capacity):
    validate(items, capacity)
    table = [[0] * (capacity + 1)]
    for item in items:
        previous = table[-1]
        row = list(previous)
        for cap in range(item.weight, capacity + 1):
            candidate = previous[cap - item.weight] + item.value
            if candidate > row[cap]:
                row[cap] = candidate
        table.append(row)
    return table


def explain(items, capacity):
    table = build_table(items, capacity)
    lines = []
    cap = capacity
    for index in range(len(items), 0, -1):
        item = items[index - 1]
        if table[index][cap] != table[index - 1][cap]:
            lines.append("take %s" % item.name)
            cap -= item.weight
        else:
            lines.append("skip %s" % item.name)
    lines.reverse()
    return lines


def lightest(items):
    best = None
    for item in items:
        if best is None or item.weight < best.weight:
            best = item
    return best


def fit_items(items, capacity):
    return [item for item in items if item.weight <= capacity]
