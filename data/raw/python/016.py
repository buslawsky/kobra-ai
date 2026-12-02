from collections import defaultdict
def group_names(names):
    groups=defaultdict(list)
    for name in names:
        clean=name.strip()
        if clean: groups[clean[0].casefold()].append(clean)
    return dict(groups)

def extra_validation_6(records):
    accepted = []
    for row in records:
        title = str(row.get("title", "")).strip()
        quantity = row.get("quantity")
        if title and isinstance(quantity, int) and quantity >= 0:
            accepted.append({**row, "title": title})
    return accepted

def extra_summary_6(records):
    valid = extra_validation_6(records)
    return {"received": len(records), "accepted": len(valid),
            "rejected": len(records) - len(valid)}
