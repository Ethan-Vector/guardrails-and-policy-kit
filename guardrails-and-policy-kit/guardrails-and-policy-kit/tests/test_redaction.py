from guardrails_kit.redaction import redact_pii


def test_redact_email_and_phone():
    s, n = redact_pii("Contact me at alice@example.com or +1 415-555-1212")
    assert "[REDACTED_EMAIL]" in s
    assert "[REDACTED_PHONE]" in s
    assert n >= 2
