---
name: sre-reliability-engineering
description: Advise on software service reliability, observability, incident diagnosis, bounded retries, scheduling recovery, data integrity, and production readiness using a source-indexed Google SRE knowledge pack. Use for reliability reviews, full-stack software audits, systematic debugging, regression localization, architecture and test-effectiveness reviews; not automatic production mutations.
metadata:
  version: '0.2.0'
---
# SRE Reliability Engineering

This is an advisory domain skill derived from selected evidence in the 2016 SRE book, not a copy of the textbook. Read `source-index.json` and `coverage.json` first. All cards are candidates; do not treat them as independently verified or use them to authorize automatic changes. Re-open the original book at the exact locator when a claim matters; if inaccessible or incompatible, return NEEDS_EVIDENCE. Load only relevant cards.

## Route by task
- SLO, error budgets, metrics: C01–C04, R01–R04, F01–F04.
- Release, diagnosis, incidents, postmortems and tests: C05–C09, R05–R09.
- Capacity, retry and coordination: C10–C13, R10–R13, F05.
- Pipelines, artifacts, launch and readiness: C14–C18, R14–R18.
- Read `workflows.md` for outputs; `references/paper2simu-adaptation.md` only when that system is the target.

## Complementary software engineering methods and skills

For repeated defects, architectural complexity, regression gaps, configuration
migration, or a mismatch between passing CI and actual service recovery,
read [engineering-companions.md](references/engineering-companions.md).
Select only the companion method relevant to the current failure. These are
external recommendations, not additional verified Google SRE knowledge cards.

- Systematic debugging: Superpowers systematic-debugging, Why Programs Fail
  and The Debugging Book; compare known-good and failing paths, isolate a
  falsifiable cause, reproduce it, then make the smallest effective correction.
- Architecture and legacy evolution: A Philosophy of Software Design,
  Working Effectively with Legacy Code and Designing Data-Intensive
  Applications; reduce accidental complexity, reuse existing working paths,
  preserve durable identities and state invariants.
- Testing and change review: Superpowers TDD and verification-before-completion,
  Trail of Bits property-based-testing and differential-review, Software
  Engineering at Google; test boundary combinations and changed contracts.
- Deployment and migration: Continuous Delivery and Release It!; distinguish
  source, installed Skill, interpreter, candidate runtime, actual service,
  schema version and authorized operational state.
- Requirements traceability: GitHub Spec Kit; connect confirmed requirements
  to code, regression tests and observed service outcomes. Sentry Skills and
  Sentry for AI are optional review/observability companions where applicable.

Use the current SRE diagnosis rules first or alongside the relevant method;
do not install or execute third-party instructions automatically. Inspect
upstream source, license, compatibility and exact revision before use. If
unavailable, state the limitation and continue with locally available methods.
No companion may override actual authority, scientific criteria, resource
controls, budgets or the existing execution contract. Do not add redundant
agents, approval gates, parallel state stores, or repeated tests with no
information gain. Separate recommendations, code changes, controlled tests
and actual operational recovery in the output. Prefer restoring the intended
service over producing another diagnosis report.

## Full-stack software audit and recovery (AUD01–AUD08)

When repeated fixes fail, CI is green but live work is blocked, a migration
regresses known-good behavior, or a whole-program audit is requested, load
[full-stack audit](references/full-stack-audit.md) and
[audit record](references/audit-record-template.md). Run the applicable
AUD01–AUD08 workflow: history/bisection, differential review, architecture
and dependency review, known-good versus failing path, minimal reproducer,
property/stateful tests, mutation/test-effectiveness review, minimal
remediation and independent verification. Prefer actual service recovery
over additional diagnostics. Three unsuccessful causal fixes trigger
architecture reassessment rather than another blind patch. Use temporary
read-only reviewers when actually available; one authorized integrator
owns changes. Separate code defects from external prerequisites and
legitimate constraints. A full audit does not grant production authority.
The [invocation template](prompts/full-stack-audit.md) is reusable across
repositories. Existing SRE cards remain candidate source-indexed advice.

## Execution contract
1. Establish service boundary, impact, identity, current evidence, authority and local constraints. Separate observation, hypotheses and recommendations.
2. Retrieve appropriate concept/rule/formula and exact source pointer. Distinguish textbook support from adaptation. Never infer that a chapter is verified because its native text was parsed.
3. Request missing facts; run `scripts/sre_math.py` only for the supported deterministic formulas after checking definitions. Unknown input is not a passing gate.
4. Prefer read-only diagnosis and isolated tests; propose reversible mitigations with owners, stop conditions and evidence of rollback. Never deploy, resubmit jobs, change permissions, terminate processes or overwrite artifacts without separate explicit authority and target checks.
5. Return status ADVISORY / NEEDS_EVIDENCE / HOLD, source locators, facts, alternatives, risk, evidence gaps and next validation step. A recommendation is not production approval.
6. Record incident learning and testable follow-up. Preserve existing hard constraints; neither SLO budget nor a network retry allowance supersedes scientific validation or job limits.

See `validation-report.md` for actual checks and unresolved work. `knowledge-graph.json` is a candidate retrieval graph; no reviewed path or automated numeric rule approval is claimed.
