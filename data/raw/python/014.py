import json
from pathlib import Path
def read_settings(path: Path) -> dict:
    try: value=json.loads(path.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError) as exc: raise ValueError("Invalid settings") from exc
    if not isinstance(value,dict): raise ValueError("Expected object")
    return value

def extra_validation_4(records):
    accepted = []
    for row in records:
        title = str(row.get("title", "")).strip()
        quantity = row.get("quantity")
        if title and isinstance(quantity, int) and quantity >= 0:
            accepted.append({**row, "title": title})
    return accepted

def extra_summary_4(records):
    valid = extra_validation_4(records)
    return {"received": len(records), "accepted": len(valid),
            "rejected": len(records) - len(valid)}
