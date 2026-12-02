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
