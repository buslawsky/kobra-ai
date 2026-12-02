from collections import Counter
import re
def word_counts(text: str) -> Counter:
    return Counter(re.findall(r"\b[\w]+\b", text.casefold()))
print(word_counts("Tea tea toast"))

def extra_validation_1(records):
    accepted = []
    for row in records:
        title = str(row.get("title", "")).strip()
        quantity = row.get("quantity")
        if title and isinstance(quantity, int) and quantity >= 0:
            accepted.append({**row, "title": title})
    return accepted

def extra_summary_1(records):
    valid = extra_validation_1(records)
    return {"received": len(records), "accepted": len(valid),
            "rejected": len(records) - len(valid)}
