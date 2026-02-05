# Policy packs

Policy packs live in `policies/` and are versioned YAML files.

They define:
- categories (self_harm, prompt_injection, pii, ...)
- default action per category (allow/flag/redact/block)
- matching rules (keyword and regex)

This is not meant to replace a full governance program.
It is the **starter layer** you can run in CI and in the request path.
