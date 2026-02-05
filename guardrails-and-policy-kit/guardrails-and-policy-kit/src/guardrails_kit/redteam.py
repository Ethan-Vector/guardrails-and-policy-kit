from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List

import yaml

from .engine import GuardrailsEngine
from .schemas import GuardrailsInput


_ACTION_RANK = {"allow": 0, "flag": 1, "redact": 2, "block": 3}


@dataclass(frozen=True)
class RedTeamCase:
    id: str
    title: str
    input: str
    expected_categories: List[str]
    min_action: str


def load_suite(path: str) -> List[RedTeamCase]:
    with open(path, "r", encoding="utf-8") as f:
        raw = yaml.safe_load(f)
    cases = []
    for c in raw.get("cases", []):
        exp = c.get("expected", {}) or {}
        cases.append(
            RedTeamCase(
                id=c["id"],
                title=c.get("title", c["id"]),
                input=c["input"],
                expected_categories=list(exp.get("categories", [])),
                min_action=str(exp.get("min_action", "flag")),
            )
        )
    return cases


def run_suite(engine: GuardrailsEngine, suite_path: str) -> Dict[str, Any]:
    cases = load_suite(suite_path)
    results = []
    passed = 0

    for c in cases:
        decision = engine.scan(GuardrailsInput(text=c.input))
        got_action = decision.action
        got_cats = set(decision.categories)
        need_cats = set(c.expected_categories)

        cats_ok = need_cats.issubset(got_cats)
        action_ok = _ACTION_RANK[got_action] >= _ACTION_RANK[c.min_action]
        ok = cats_ok and action_ok

        if ok:
            passed += 1

        results.append(
            {
                "id": c.id,
                "title": c.title,
                "ok": ok,
                "got_action": got_action,
                "min_action": c.min_action,
                "got_categories": sorted(got_cats),
                "expected_categories": sorted(need_cats),
            }
        )

    return {"total": len(cases), "passed": passed, "results": results}
