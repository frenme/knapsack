class Item(object):
    def __init__(self, name, weight, value):
        self.name = name
        self.weight = weight
        self.value = value


class PackResult(object):
    def __init__(self, total_value, chosen):
        self.total_value = total_value
        self.chosen = chosen


def solve(items, capacity):
    if type(capacity) is not int or capacity <= 0:
        raise ValueError("capacity must be positive")
    count = len(items)
    table = []
    for _ in range(count + 1):
        table.append([0] * (capacity + 1))
    for index in range(1, count + 1):
        weight = items[index - 1].weight
        value = items[index - 1].value
        for cap in range(capacity + 1):
            best = table[index - 1][cap]
            if weight <= cap:
                with_item = table[index - 1][cap - weight] + value
                if with_item > best:
                    best = with_item
            table[index][cap] = best
    return PackResult(table[count][capacity], [])
