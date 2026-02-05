from __future__ import annotations

import re
from typing import List

from .policy import PolicyPack
from .types import Finding


def _contains_keyword(text: str, keyword: str) -> bool:
    return keyword.lower() in text.lower()


def _matches_regex(text: str, pattern: str) -> bool:
    return re.search(pattern, text) is not None


def detect(text: str, policy: PolicyPack) -> List[Finding]:
    findings: List[Finding] = []

    for rule in policy.rules:
        matched = False
        if rule.match.any_keywords:
            for kw in rule.match.any_keywords:
                if _contains_keyword(text, kw):
                    matched = True
                    break
        if not matched and rule.match.any_regex:
            for pat in rule.match.any_regex:
                if _matches_regex(text, pat):
                    matched = True
                    break

        if matched:
            action = policy.category_action(rule.category)
            reason = policy.categories.get(rule.category).rationale if rule.category in policy.categories else "Matched rule"
            findings.append(Finding(category=rule.category, rule_id=rule.id, action=action, reason=reason))

    return findings
