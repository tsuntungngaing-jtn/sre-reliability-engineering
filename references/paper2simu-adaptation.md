# Candidate application to a multi-host simulation workflow

These are proposed local mappings, not claims made by Google or assertions about current Paper2Simu implementation. Do not change the target skill without authorization.

| SRE concept | Suggested observable / control | Required evidence |
|---|---|---|
| SLI and SLO | Job completion and valid-result rate as separate measures | Defined denominator, time window, independent acceptance |
| Golden signals | Queue age / runtime, arrival and completion rates, failures, solver/license/CPU/RAM saturation | Timestamped host and provider telemetry |
| Hypothesis testing | Separate proxy, transport, provider, native solver and numerical failure hypotheses | Read-only probes and actual error records |
| Bounded retry | Recover connection without duplicating native jobs | Existing job ID, process/provider state, retry ledger |
| Distributed scheduling | Single authoritative owner and reconciled job status before takeover | Durable ownership and provider receipts; resource-side enforcement tested independently |
| Integrity | Input/output lineage, checksum, checkpoint and restore | Original artifact provenance and independent verification |
| Production readiness | Isolated failure tests, rollback, explicit approval before native run | Actual test artifacts; not simply CI green |

Scientific error tolerance and per-case compute budget, where imposed by the target project, remain separate hard constraints; an SRE error budget cannot waive them. An inaccessible host is UNKNOWN, not stopped. A transport success is not scientific success. The skill may recommend a test but cannot autonomously change native jobs or deployment state.

## Recovery-oriented full audit example (not a target repository change)

Apply AUD01–AUD08 to the actual last-known-good solver path, an alternative
working solver path and the current failing candidate, preserving their
different physics and actual permissions. For a case such as PC10/P044,
distinguish native connection, authorized execution, historical resource
ownership, original clock, and scientific acceptance. An expired window
or missing real resource decision is not a code bug; a reproducible
unrelated dependency that rejects otherwise eligible isolated tests may
be. Require a real resource boundary and separate applicable authority
before capability tests; do not use an old executor to bypass unresolved
ownership. Test both correctly blocked and legitimately progressing paths.
Preserve original four-hour budget and per-QoI thresholds where imposed
by the target contract. Use actual original logs/IDs/intervals, never
invent historical release or reset a clock. Measure real restored user
outcome rather than CI count. Do not modify or deploy Paper2Simu merely
because this SRE audit workflow was loaded.
