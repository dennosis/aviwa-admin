from typing import Dict, Any


def set_default_if_none(data: Dict[str, Any], default: Any) -> Dict[str, Any]:
    for key in data.keys():
        if data.get(key) is None:
            data[key] = default
    return data
