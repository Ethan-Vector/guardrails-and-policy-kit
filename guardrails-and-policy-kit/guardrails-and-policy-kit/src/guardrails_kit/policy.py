from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional

import yaml


@dataclass(frozen=True)
class Category:
    id: str
    action: str
    rationale: str


@dataclass(frozen=True)
class RuleMatch:
    any_keywords: Optional[List[str]] = None
    any_regex: Optional[List[str]] = None


@dataclass(frozen=True)
class Rule:
    id: str
    category: str
    match: RuleMatch


@dataclass(frozen=True)
class PolicyPack:
    version: int
    name: str
    description: str
    categories: Dict[str, Category]
    rules: List[Rule]

    def category_action(self, category_id: str) -> str:
        cat = self.categories.get(category_id)
        return cat.action if cat else "flag"


def load_policy(path: str) -> PolicyPack:
    with open(path, "r", encoding="utf-8") as f:
        raw = yaml.safe_load(f)

    categories = {c["id"]: Category(**c) for c in raw.get("categories", [])}
    rules: List[Rule] = []
    for r in raw.get("rules", []):
        m = r.get("match", {}) or {}
        rules.append(Rule(id=r["id"], category=r["category"], match=RuleMatch(**m)))

    return PolicyPack(
        version=int(raw.get("version", 1)),
        name=str(raw.get("name", "unnamed")),
        description=str(raw.get("description", "")),
        categories=categories,
        rules=rules,
    )
