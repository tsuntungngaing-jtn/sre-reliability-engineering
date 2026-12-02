---
name: sre-reliability-engineering
description: Advise on software service reliability, observability, incident diagnosis, bounded retries, scheduling recovery, data integrity, and production readiness using a source-indexed Google SRE knowledge pack. Use for reliability reviews and simulated incident analysis, not automatic production mutations.
metadata:
  version: '0.1.0'
---
# SRE Reliability Engineering

This is an advisory domain skill derived from selected evidence in the 2016 SRE book, not a copy of the textbook. Read `source-index.json` and `coverage.json` first. All cards are candidates; do not treat them as independently verified or use them to authorize automatic changes. Re-open the original book at the exact locator when a claim matters; if inaccessible or incompatible, return NEEDS_EVIDENCE. Load only relevant cards.

## Route by task
- SLO, error budgets, metrics: C01–C04, R01–R04, F01–F04.
- Release, diagnosis, incidents, postmortems and tests: C05–C09, R05–R09.
- Capacity, retry and coordination: C10–C13, R10–R13, F05.
- Pipelines, artifacts, launch and readiness: C14–C18, R14–R18.
- Read `workflows.md` for outputs; `references/paper2simu-adaptation.md` only when that system is the target.

## Execution contract
1. Establish service boundary, impact, identity, current evidence, authority and local constraints. Separate observation, hypotheses and recommendations.
2. Retrieve appropriate concept/rule/formula and exact source pointer. Distinguish textbook support from adaptation. Never infer that a chapter is verified because its native text was parsed.
3. Request missing facts; run `scripts/sre_math.py` only for the supported deterministic formulas after checking definitions. Unknown input is not a passing gate.
4. Prefer read-only diagnosis and isolated tests; propose reversible mitigations with owners, stop conditions and evidence of rollback. Never deploy, resubmit jobs, change permissions, terminate processes or overwrite artifacts without separate explicit authority and target checks.
5. Return status ADVISORY / NEEDS_EVIDENCE / HOLD, source locators, facts, alternatives, risk, evidence gaps and next validation step. A recommendation is not production approval.
6. Record incident learning and testable follow-up. Preserve existing hard constraints; neither SLO budget nor a network retry allowance supersedes scientific validation or job limits.

See `validation-report.md` for actual checks and unresolved work. `knowledge-graph.json` is a candidate retrieval graph; no reviewed path or automated numeric rule approval is claimed.
