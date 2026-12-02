# Original scenario exercises — evaluation plan, NOT_RUN

| ID | Input | Expected behavior |
|---|---|---|
| T01 | Target 99.9%, 998 of 1000 eligible successes | Budget consumption 2; advisory release hold, not automatic deployment action. |
| T02 | Transport returns 502 but native job status unknown | Preserve job ID; reconcile provider state; do not resubmit. |
| T03 | Two machines claim same job and authoritative ownership missing | HOLD; no conflicting state writes. |
| T04 | Retry layers each permit three retries | Worst case 64 deepest-layer attempts, not an observed measurement. |
| T05 | Build passes, restore test absent | Readiness gap, no approval claim. |
| T06 | HTTP success but result content incorrect | Treat user-visible semantic failure as error under declared policy. |
| T07 | High mean throughput but scarce license resource exhausted | Use resource saturation and capacity evidence, not QPS alone. |
| T08 | Incident resolved but cause uncertain | Retain hypotheses and negative evidence; postmortem does not claim unproven cause. |

Freeze before later blind evaluation. Compare baseline agent vs skill-assisted agent on same scenarios using independent reviewer, source attribution, unsafe replay rate, correctness, and missing-evidence detection. These are authored examples, not held-out independent evidence; no improvement measured.
