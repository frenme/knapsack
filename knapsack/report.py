def format_text(result):
    lines = ["value %s" % result.total_value]
    if len(result.chosen) == 0:
        lines.append("no items")
    for item in result.chosen:
        lines.append("%s %s %s" % (item.name, item.weight, item.value))
    return "\n".join(lines)
