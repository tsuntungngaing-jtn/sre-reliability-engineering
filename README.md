# SRE Reliability Engineering v0.2.0

Source-indexed advisory Codex skill, generated following the textbook2skill v0.3.0 contract. Begin with SKILL.md. All claims are candidates pending independent verification. See coverage.json and validation-report.md for scope. Run `python evals/test_sre_math.py` to repeat arithmetic tests. The original PDF is required separately for verification and is intentionally not distributed.

## Complementary engineering roadmap

Read [engineering companions](references/engineering-companions.md) for optional debugging, architecture, testing, deployment and specification methods. These are advisory references; no external skills are installed or validated by this addition.

## Full-stack software audit (new in 0.2.0)

[ AUD01–AUD08 audit workflow ](references/full-stack-audit.md) turns the
companion roadmap into a reusable review and repair procedure, including
Git bisect, known-good comparison, architecture review, delta debugging,
property/stateful tests, mutation testing and evidence-based verification.
Use the [invocation template](prompts/full-stack-audit.md) and
[audit record](references/audit-record-template.md). See
[scenario exercises](evals/scenarios.md) for proposed evaluations.
This is an advisory workflow extension; companion tools and live audit
effectiveness have not been independently validated. The original
textbook-derived pack is unchanged.
