from __future__ import annotations

from typing import Any, Dict, Optional

from pydantic import BaseModel, Field


class GuardrailsInput(BaseModel):
    text: str
    metadata: Dict[str, Any] = Field(default_factory=dict)


class GuardrailsDecision(BaseModel):
    action: str  # allow|flag|redact|block
    reasons: list[str] = Field(default_factory=list)
    categories: list[str] = Field(default_factory=list)
    redacted_text: Optional[str] = None
    findings: list[dict] = Field(default_factory=list)
