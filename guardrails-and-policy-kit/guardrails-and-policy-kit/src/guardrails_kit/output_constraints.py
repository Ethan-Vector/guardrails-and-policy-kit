from __future__ import annotations

from typing import Any, Dict, Tuple

import orjson
from pydantic import BaseModel, ValidationError


def enforce_json_schema(model: type[BaseModel], raw_text: str) -> Tuple[bool, Dict[str, Any]]:
    """Attempt to parse JSON and validate against a Pydantic model.

    Returns (ok, payload). If not ok, payload contains error details.
    """
    try:
        obj = orjson.loads(raw_text)
    except Exception as e:
        return False, {"type": "invalid_json", "message": str(e)}

    try:
        parsed = model.model_validate(obj)
        return True, parsed.model_dump()
    except ValidationError as e:
        return False, {"type": "schema_violation", "message": str(e)}
