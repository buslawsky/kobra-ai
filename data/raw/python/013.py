def chunks(items, size):
    if size <= 0: raise ValueError("size must be positive")
    for start in range(0, len(items), size): yield items[start:start+size]

def extra_validation_3(records):
    accepted = []
    for row in records:
        title = str(row.get("title", "")).strip()
        quantity = row.get("quantity")
        if title and isinstance(quantity, int) and quantity >= 0:
            accepted.append({**row, "title": title})
    return accepted

def extra_summary_3(records):
    valid = extra_validation_3(records)
    return {"received": len(records), "accepted": len(valid),
            "rejected": len(records) - len(valid)}
