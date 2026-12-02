# Advisory workflows

## Reliability contract (R01–R04)
Input: service/user outcome, eligibility, measurement window, SLI/SLO and telemetry source. Output: metric definition, observed numerator/denominator, remaining allowance when meaningful, coverage gaps and recommendation. Separate error rate from scientific model error. No SLO defaults.

## Incident (R06–R09)
Input: reported symptom, timestamp, scope, recent changes, logs, ownership, test limits. Output: incident ID, impact, role assignments, evidence ledger, ranked hypotheses and falsifiable predictions, proposed bounded test, result including negative evidence, mitigation and recovery checks. After recovery record contributing factors, actions, owner and due date. See Figure 12-1 (printed 134 / PDF 160), reviewed visually: examination and testing can loop back rather than forcing a single diagnosis.

## Retry / scheduling (R10–R14)
Input: error class, resource state, retry owner and counters, absolute deadline, durable job ID, provider state, side-effect/idempotency evidence. Output: HOLD if state or ownership ambiguous; otherwise an advisory bounded recovery plan. Figure 24-1 (printed 320 / PDF 346), reviewed visually, illustrates one leader interacting with the scheduler and other replicas; do not infer exactly-once external execution from that drawing. Never resubmit simply because a transport connection failed.

## Release and integrity (R15–R18)
Input: revision, build and test results, dependency map, change blast radius, restoration evidence, rollback, ownership, local acceptance gates. Output: readiness gaps, staged plan, stop conditions, validation evidence and suggested decision. No production mutation. Use only authorized isolated fault tests.

All workflows are original advisory applications; no independent field validation.

## Full-stack audit (AUD01–AUD08)

Input: target ref, real deployed identity, last known good and failing
operation, invariants, incident evidence and authorized work scope.
Trigger on repeated failures, passing CI without real recovery, migration
regressions or explicit full-audit request. Follow
[the eight-part audit](references/full-stack-audit.md); compare real
execution paths, establish a minimal reproducer, review dependencies and
test effectiveness, repair confirmed defects within scope and verify.
Output: [audit record](references/audit-record-template.md), findings with
source locations, actual before/after tests, unresolved external conditions,
review/field status and smallest next action. No automatic deployment.
