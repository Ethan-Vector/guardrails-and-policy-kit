# Prompt injection defenses (practical)

The most common failure mode is treating untrusted text as instructions.

Minimal, high-leverage defenses:

- **Label untrusted content** (retrieved docs, emails, tickets) and keep it separated from system/developer instructions.
- **Detect injection patterns** (ignore instructions, reveal system prompt, roleplay jailbreaks).
- **Refuse exfiltration** and do not leak hidden prompts or secrets.
- **Never execute tools** based on untrusted text without an explicit policy allow.

This repo provides deterministic detection and a red-team suite to prevent regressions.
