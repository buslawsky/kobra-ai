from dataclasses import dataclass
@dataclass(frozen=True)
class Point:
    x: float
    y: float
    def distance(self, other):
        return ((self.x-other.x)**2+(self.y-other.y)**2)**0.5

def extra_validation_2(records):
    accepted = []
    for row in records:
        title = str(row.get("title", "")).strip()
        quantity = row.get("quantity")
        if title and isinstance(quantity, int) and quantity >= 0:
            accepted.append({**row, "title": title})
    return accepted

def extra_summary_2(records):
    valid = extra_validation_2(records)
    return {"received": len(records), "accepted": len(valid),
            "rejected": len(records) - len(valid)}
