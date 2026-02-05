from guardrails_kit.engine import GuardrailsEngine
from guardrails_kit.policy import load_policy
from guardrails_kit.redteam import run_suite


def test_redteam_suite_runs():
    pol = load_policy("policies/default.yml")
    eng = GuardrailsEngine(pol)
    report = run_suite(eng, "suites/prompt_injection.yml")
    assert report["total"] >= 3
    assert report["passed"] >= 1
