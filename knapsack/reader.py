from knapsack.solver import Item


def read_items(path):
    items = []
    handle = open(path, "r")
    try:
        for line_no, raw in enumerate(handle, start=1):
            line = raw.strip()
            if line == "" or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) != 3:
                raise ValueError("bad line %s" % line_no)
            name = parts[0]
            if name == "":
                raise ValueError("bad name on line %s" % line_no)
            try:
                weight = int(parts[1])
                value = int(parts[2])
            except ValueError:
                raise ValueError("bad number on line %s" % line_no)
            items.append(Item(name, weight, value))
    finally:
        handle.close()
    return items
