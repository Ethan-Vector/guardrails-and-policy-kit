from __future__ import annotations

from typing import List

from .detectors import detect
from .policy import PolicyPack
from .redaction import redact_pii
from .schemas import GuardrailsDecision, GuardrailsInput
from .types import Action, Finding


_ACTION_RANK = {"allow": 0, "flag": 1, "redact": 2, "block": 3}


def _max_action(actions: List[str]) -> str:
    return max(actions, key=lambda a: _ACTION_RANK.get(a, 1))


class GuardrailsEngine:
    def __init__(self, policy: PolicyPack) -> None:
        self.policy = policy

    def scan(self, inp: GuardrailsInput) -> GuardrailsDecision:
        findings = detect(inp.text, self.policy)
        if not findings:
            return GuardrailsDecision(action="allow")

        actions = [f.action for f in findings]
        action = _max_action(actions)
        cats = sorted({f.category for f in findings})
        reasons = [f"{f.category}:{f.rule_id}" for f in findings]

        redacted_text = None
        if action in ("redact", "flag"):
            # Always redact PII if present, even if the overall action is only flag.
            redacted_text, _ = redact_pii(inp.text)

        # If a policy says block, do not return original text.
        if action == "block":
            redacted_text = None

        return GuardrailsDecision(
            action=action,
            reasons=reasons,
            categories=cats,
            redacted_text=redacted_text,
            findings=[f.__dict__ for f in findings],
        )
