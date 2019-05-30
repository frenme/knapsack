from knapsack.solver import PackResult, validate


def branch_and_bound(items, capacity):
    validate(items, capacity)
    order = sorted(items, key=lambda item: (-item.ratio, item.name))
    best = [0, []]
    visited = [0]

    def bound(index, weight, value):
        left = capacity - weight
        total = float(value)
        while index < len(order) and left > 0:
            item = order[index]
            if item.weight <= left:
                left -= item.weight
                total += item.value
            else:
                total += item.value * left / float(item.weight)
                left = 0
            index += 1
        return total

    def walk(index, weight, value, picked):
        visited[0] += 1
        if value > best[0]:
            best[0] = value
            best[1] = list(picked)
        if index == len(order):
            return
        if bound(index, weight, value) <= best[0]:
            return
        item = order[index]
        if weight + item.weight <= capacity:
            picked.append(item)
            walk(index + 1, weight + item.weight, value + item.value, picked)
            picked.pop()
        walk(index + 1, weight, value, picked)

    walk(0, 0, 0, [])
    result = PackResult(best[0], best[1])
    result.nodes = visited[0]
    return result
