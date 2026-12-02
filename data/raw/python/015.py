def running_average(values):
    total=0
    for count,value in enumerate(values,1):
        total+=value
        yield total/count
print(list(running_average([2,4,9])))

def extra_validation_5(records):
    accepted = []
    for row in records:
        title = str(row.get("title", "")).strip()
        quantity = row.get("quantity")
        if title and isinstance(quantity, int) and quantity >= 0:
            accepted.append({**row, "title": title})
    return accepted

def extra_summary_5(records):
    valid = extra_validation_5(records)
    return {"received": len(records), "accepted": len(valid),
            "rejected": len(records) - len(valid)}
