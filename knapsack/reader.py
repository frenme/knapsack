import csv
import json

from knapsack.solver import Item


def parse_lines(lines):
    items = []
    seen = set()
    for line_no, raw in enumerate(lines, start=1):
        line = raw.split("#", 1)[0].strip()
        if line == "" or line.startswith("#"):
            continue
        parts = line.replace(",", " ").split()
        if len(parts) not in (3, 4):
            raise ValueError("bad line %s" % line_no)
        name = parts[0]
        if name in seen:
            raise ValueError("duplicate name %s on line %s" % (name, line_no))
        seen.add(name)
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


def read_csv_items(path):
    items = []
    with open(path, "r", newline="") as handle:
        for line_no, row in enumerate(csv.DictReader(handle), start=2):
            try:
                name = row["name"]
                weight = int(row["weight"])
                value = int(row["value"])
                count = int(row.get("count") or 1)
            except (KeyError, TypeError, ValueError):
                raise ValueError("bad row on line %s" % line_no)
            items.append(Item(name, weight, value, count))
    return items


def read_json_items(path):
    with open(path, "r") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise ValueError("json must be a list")
    items = []
    for index, row in enumerate(data, start=1):
        try:
            items.append(Item(row["name"], row["weight"], row["value"], row.get("count", 1)))
        except (KeyError, TypeError, AttributeError):
            raise ValueError("bad item %s" % index)
    return items


def read_any(path):
    if path.endswith(".csv"):
        return read_csv_items(path)
    if path.endswith(".json"):
        return read_json_items(path)
    return read_items(path)
