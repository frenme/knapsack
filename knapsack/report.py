import json


def format_text(result):
    lines = ["value %s" % result.total_value]
    if len(result.chosen) == 0:
        lines.append("no items")
    for item in result.chosen:
        lines.append("%s %s %s" % (item.name, item.weight, item.value))
    return "\n".join(lines)


def format_table(result):
    rows = [("name", "weight", "value")]
    for item in result.chosen:
        rows.append((item.name, str(item.weight), str(item.value)))
    widths = [max(len(row[column]) for row in rows) for column in range(3)]
    lines = []
    for row in rows:
        cells = [row[column].ljust(widths[column]) for column in range(3)]
        lines.append("  ".join(cells).rstrip())
    lines.append("total %s" % result.total_value)
    return "\n".join(lines)


def format_json(result):
    rows = []
    for item in result.chosen:
        rows.append({"name": item.name, "weight": item.weight, "value": item.value})
    data = {"value": result.total_value, "weight": result.total_weight, "items": rows}
    return json.dumps(data, sort_keys=True)


def format_csv(result):
    lines = ["name,weight,value"]
    for item in result.chosen:
        lines.append("%s,%s,%s" % (item.name, item.weight, item.value))
    return "\n".join(lines)


def format_usage(result, capacity):
    if capacity == 0:
        return "weight 0 of 0"
    percent = 100.0 * result.total_weight / capacity
    return "weight %s of %s (%.0f%%)" % (result.total_weight, capacity, percent)
