from knapsack.solver import Item


def read_items(path):
    items = []
    handle = open(path, "r")
    try:
        for raw in handle:
            line = raw.strip()
            parts = line.split()
            if len(parts) != 3:
                raise ValueError("bad line")
            name = parts[0]
            weight = int(parts[1])
            value = int(parts[2])
            items.append(Item(name, weight, value))
    finally:
        handle.close()
    return items
