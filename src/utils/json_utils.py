import json
from typing import Any

DEFAULT_DUMPS = dict(ensure_ascii=False, indent=2)

def dumps(obj: Any) -> str:
    return json.dumps(obj, **DEFAULT_DUMPS)

def safe_json_loads(text: str) -> Any:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None

def format_json(data: Any) -> str:
    if isinstance(data, (dict, list)):
        return dumps(data)
    return str(data)