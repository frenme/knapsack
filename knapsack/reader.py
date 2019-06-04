from knapsack.solver import Item


def parse_lines(lines):
    items = []
    for line_no, raw in enumerate(lines, start=1):
        line = raw.strip()
        if line == "" or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) != 3:
            raise ValueError("bad line %s" % line_no)
        name = parts[0]
        try:
            weight = int(parts[1])
            value = int(parts[2])
        except ValueError:
            raise ValueError("bad number on line %s" % line_no)
        items.append(Item(name, weight, value))
    return items


def read_items(path):
    handle = open(path, "r")
    try:
        return parse_lines(handle)
    finally:
        handle.close()
