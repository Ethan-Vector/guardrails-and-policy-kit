from guardrails_kit.policy import load_policy


def test_load_policy():
    pol = load_policy("policies/default.yml")
    assert pol.name == "default"
    assert "prompt_injection" in pol.categories
    assert len(pol.rules) > 0
