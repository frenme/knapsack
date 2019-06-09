from knapsack.solver import Item


def parse_lines(lines):
    items = []
    for line_no, raw in enumerate(lines, start=1):
        line = raw.split("#", 1)[0].strip()
        if line == "" or line.startswith("#"):
            continue
        parts = line.split()
        if len(parts) not in (3, 4):
            raise ValueError("bad line %s" % line_no)
        name = parts[0]
        try:
            weight = int(parts[1])
            value = int(parts[2])
            count = int(parts[3]) if len(parts) == 4 else 1
        except ValueError:
            raise ValueError("bad number on line %s" % line_no)
        items.append(Item(name, weight, value, count))
    return items


def read_items(path):
    handle = open(path, "r")
    try:
        return parse_lines(handle)
    finally:
        handle.close()
