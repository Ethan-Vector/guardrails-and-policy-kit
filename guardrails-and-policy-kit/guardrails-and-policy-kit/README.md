# guardrails-and-policy-kit

A pragmatic **guardrails toolkit** for LLM applications: policy packs, prompt-injection defenses,
input/output filters, PII redaction, and a small red-team test suite.

This repo is intentionally **vendor-agnostic**: you can run it with any model provider or your own local model.

## What you get

- **Policy Pack** (YAML): risk categories, allow/deny rules, escalation hints
- **Prompt-injection defenses**: retrieval isolation helpers + detectors
- **PII redaction**: email/phone/credit card patterns + conservative masking
- **Output constraints**: JSON schema enforcement + safe fallback responses
- **Red-team suite**: curated attack prompts + runner + scoring
- **Reference pipeline**: `GuardrailsEngine` that composes checks deterministically

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -U pip
pip install -e ".[dev]"
pytest
```

Run the CLI checks against a text file:

```bash
guardrails-kit scan examples/inputs/sample_user_messages.txt --policy policies/default.yml
```

Run the red-team suite:

```bash
guardrails-kit redteam suites/prompt_injection.yml --policy policies/default.yml
```

## Core concepts (simple, but strict)

- **Separation of concerns**:
  - *Policy*: what is allowed/denied/escalated
  - *Detection*: injection / sensitive content / PII patterns
  - *Transformation*: redaction and normalization
  - *Enforcement*: block, warn, or require confirmation

- **Deterministic first**:
  Start with deterministic checks. Only add model-based classifiers when you truly need them.

## Folder map

- `policies/` — policy packs (YAML)
- `suites/` — red-team prompt suites (YAML)
- `src/guardrails_kit/` — engine + detectors + redaction
- `examples/` — sample inputs and usage
- `tests/` — unit tests

## License

MIT — see [LICENSE](LICENSE).
