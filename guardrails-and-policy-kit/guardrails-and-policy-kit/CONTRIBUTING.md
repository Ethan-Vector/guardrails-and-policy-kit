# Contributing

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e ".[dev]"
```

## Principles

- Prefer **deterministic** guardrails (regex, schemas, allowlists).
- Add tests for every detector.
- Keep policies in `policies/` human-readable and versioned.
