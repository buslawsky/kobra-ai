"""Validate a local JSON configuration and save it atomically."""
import json
from pathlib import Path
from typing import Any


def validate_config(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError("configuration must be a JSON object")
    host = value.get("host")
    port = value.get("port")
    debug = value.get("debug", False)
    if not isinstance(host, str) or not host.strip():
        raise ValueError("host must be a non-empty string")
    if not isinstance(port, int) or isinstance(port, bool) or not 1 <= port <= 65535:
        raise ValueError("port must be an integer from 1 to 65535")
    if not isinstance(debug, bool):
        raise ValueError("debug must be true or false")
    return {"host": host.strip(), "port": port, "debug": debug}


def load_config(path: Path) -> dict[str, Any]:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"could not load configuration: {path}") from exc
    return validate_config(raw)


def save_config(config: dict[str, Any], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


if __name__ == "__main__":
    example = validate_config({"host": "127.0.0.1", "port": 8080, "debug": False})
    print(json.dumps(example, indent=2))
