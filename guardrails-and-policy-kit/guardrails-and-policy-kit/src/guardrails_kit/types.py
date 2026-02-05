from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Literal, Optional


Action = Literal["allow", "flag", "redact", "block"]


@dataclass(frozen=True)
class Finding:
    category: str
    rule_id: str
    action: Action
    reason: str
    spans: Optional[List[Dict[str, Any]]] = None
