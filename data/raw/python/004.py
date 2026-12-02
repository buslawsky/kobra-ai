import json
from pathlib import Path
def read_settings(path: Path) -> dict:
    try: value=json.loads(path.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError) as exc: raise ValueError("Invalid settings") from exc
    if not isinstance(value,dict): raise ValueError("Expected object")
    return value
