from math import gcd


class Item(object):
    def __init__(self, name, weight, value, count=1):
        self.name = name
        self.weight = weight
        self.value = value
        self.count = count

    def __repr__(self):
        return "Item(%r, %r, %r)" % (self.name, self.weight, self.value)

    def __eq__(self, other):
        if not isinstance(other, Item):
            return NotImplemented
        return (self.name, self.weight, self.value, self.count) == (other.name, other.weight, other.value, other.count)

    def __hash__(self):
        return hash((self.name, self.weight, self.value))

    @property
    def ratio(self):
        return float(self.value) / self.weight


class PackResult(object):
    def __init__(self, total_value, chosen):
        self.total_value = total_value
        self.chosen = chosen

    @property
    def total_weight(self):
        return sum(item.weight for item in self.chosen)

    def leftover(self, capacity):
        return capacity - self.total_weight

    def counts(self):
        found = {}
        for item in self.chosen:
            found[item.name] = found.get(item.name, 0) + 1
        return found

    def __repr__(self):
        return "PackResult(%r, %r)" % (self.total_value, [item.name for item in self.chosen])


def _check_item(item):
    if not isinstance(item.name, str) or item.name == "":
        raise ValueError("name must not be empty")
    if type(item.weight) is not int:
        raise ValueError("weight must be an integer")
    if type(item.value) is not int:
        raise ValueError("value must be an integer")
    if item.weight <= 0:
        raise ValueError("weight must be positive")
    if item.value < 0:
        raise ValueError("value must be zero or more")
    if type(item.count) is not int or item.count < 1:
        raise ValueError("count must be one or more")


def validate(items, capacity):
    if type(capacity) is not int:
        raise ValueError("capacity must be an integer")
    if capacity < 0:
        raise ValueError("capacity must be zero or more")
    for item in items:
        _check_item(item)


def solve(items, capacity):
    validate(items, capacity)
    scaled, small = reduce_weights(items, capacity)
    if (len(items) + 1) * (small + 1) > 50000000:
        raise ValueError("table is too large")
    count = len(items)
    table = []
    for _ in range(count + 1):
        table.append([0] * (small + 1))
    for index in range(1, count + 1):
        weight = scaled[index - 1].weight
        value = scaled[index - 1].value
        for cap in range(small + 1):
            best = table[index - 1][cap]
            if weight <= cap:
                with_item = table[index - 1][cap - weight] + value
                if with_item > best:
                    best = with_item
            table[index][cap] = best
    chosen = []
    cap = small
    for index in range(count, 0, -1):
        if table[index][cap] != table[index - 1][cap]:
            chosen.append(items[index - 1])
            cap -= scaled[index - 1].weight
    chosen.reverse()
    return PackResult(table[count][small], chosen)


def reduce_weights(items, capacity):
    validate(items, capacity)
    divisor = capacity
    for item in items:
        divisor = gcd(divisor, item.weight)
    if divisor <= 1:
        return items, capacity
    scaled = [Item(item.name, item.weight // divisor, item.value, item.count) for item in items]
    return scaled, capacity // divisor
