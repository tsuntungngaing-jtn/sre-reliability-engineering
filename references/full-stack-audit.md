# AUD01–AUD08: full-stack software audit and recovery

Version: SRE Skill 0.2.0, original engineering adaptation. The SRE textbook
knowledge pack and its source/verification status are unchanged. This is a
reusable audit method, not a claim that companion software is installed,
the target system has been audited, or production recovery has occurred.

## Entry, scope and stop rules

Choose targeted investigation for one localized failure. Choose FULL_AUDIT
when repeated fixes do not restore the intended user outcome, offline CI
passes but the live workflow fails, migration breaks an established path,
several layers disagree about runtime identity, or the user explicitly
requests whole-system review. After three unsuccessful causal repair attempts
on the same symptom, stop adding patches and reassess the architecture and
the falsifiability of the oracle; do not treat the count as a safety waiver.
Freeze the target repository/ref, intended behavior, current actual runtime,
last observed good state, required constraints, allowed write scope, and
available evidence. Ask only for genuinely essential missing facts;
otherwise complete the accessible work and mark inaccessible items.

Read existing project instructions, manifests and interfaces first. Separate
code-review permission, isolated test permission, deployment authority,
and actual resource ownership. Repository writes require applicable scope;
production mutation needs its own real authority. Use an isolated clean
worktree/copy, never discard user changes, alter live state, run untrusted
test code, export private logs or automatically install third-party tools.
Do not invent approvals, agents, source revisions, successful tests or
field evidence. Make the minimum effective change, including removal or
simplification if warranted. Token/tool budget may be increased on request,
but stop repeated experiments with unchanged evidence.

## AUD01 — last known good and regression localization

Establish a version timeline with exact commits, installed artifact hashes,
interpreter/provider identity, configuration/schema, license and resource
scope. Compare the last actually working operation, current actual deployed
operation and candidate branch, not just checkout labels. Define a behavior
oracle using the intended output and side effects, with GOOD, BAD and
UNTESTABLE (missing license, external authority, unreachable host or
incompatible environment). Use Git bisect only with a comparable,
reproducible isolated oracle. A skipped/unusable revision is not BAD; for
an automated bisect harness return 0 good, 1–127 except 125 bad only on
actual reproduced regression, 125 untestable; reserve tool failures for
abort rather than accidental false verdicts. Record tested commits and
uncertainty range. Never mark an old success as proof of today's permission.
If no comparable oracle exists, use static history and name the gap.
Output: revision matrix, exact first divergent boundary or candidate range,
reproducer and evidence; no unsubstantiated first bad commit.

## AUD02 — differential review and blast radius

Use a reviewed differential-review method on the full relevant changeset,
then expand to unchanged callers/callees, contracts, migrations, tests,
deployment and rollback paths. Check removed/changed behavior, error
handling, defaults, schema evolution, ordering, retries and lifecycle.
Trace each significant finding to file/function/line and commit.
Rank by actual impact, likelihood and evidence; report counterexamples,
including legitimate work incorrectly blocked. Distinguish deliberate
requirement changes from defects. Output: change-impact map and issue
register with original behavior, expected behavior, actual behavior,
cause evidence and competing explanation.

## AUD03 — architecture, dependency and static review

Draw a concrete call/data/state graph from entry point through validation,
authorization, resource, execution, completion and readback; label
process/host/privilege boundaries and authoritative state owners.
Inventory imports, dynamic dispatch, plugin/API boundaries, database
transactions, time sources, retries, locks/fences, caches and cleanup.
Inspect both incoming and outgoing dependencies; static import graphs are
not proof of dynamic call coverage. Use a compatible type checker,
architecture linter or code-relationship tool where already available
or explicitly approved. Check cycles, dead paths, duplicate sources of
truth, accidental coupling, inconsistent error semantics, privilege
requirements, unbounded retry and recovery gaps. For every proposed
dependency removal prove it is irrelevant to that specific operation.
Output: call graph, dependency matrix (required/shared/operation-specific/
unknown), owner map and justified simplification candidates.

## AUD04 — known-good path versus failing path

Compare independently observed routes stage by stage: input provenance,
installed/runtime identity, transport, operation capability, resource/license
allocation, admission, job ID, persistent clock, native invocation, process
tree, completion, artifact readback and acceptance. Include last known
good, alternative working subsystem and failing candidate where available.
Hold task semantics and environment constant when possible; identify
noncomparable differences rather than drawing causal conclusions from
them. Find the first divergence that explains the failure and its
falsifier. Reuse established code where it meets current real constraints;
do not copy an older bypass or change the solver/acceptance definition to
obtain a PASS. Output: comparison matrix with actual evidence and minimal
candidate recovery path.

## AUD05 — minimal failure / counterfactual isolation

Use delta-debugging and one-variable controlled tests to reduce the failing
input or operation sequence, preserving the failure signature and all
mandatory invariants. Partition shared prerequisites, operation-specific
prerequisites, missing external facts, and confirmed code defects.
Compare a valid input, the observed failing input and deliberately invalid
controls in a non-production fixture. If the failure requires actual
external conditions not available, use UNTESTABLE and a precise evidence
request; do not simulate authorization as live evidence. Remove only
proven irrelevant conditions, not needed guards. Output: minimized
reproducer, hypothesis/falsifier ledger, actual command/exit/output,
minimal fix proposal or external dependency decision.

## AUD06 — property-based and stateful testing

Use generated boundary cases and state-machine sequences against the
existing domain model. Declare invariants and progress assumptions first:
one authoritative owner, no duplicate side effects, original identities and
budget preserved, no progression from unresolved ownership, and eligible
legitimate work advances when its actual prerequisites become available.
Cover normal path, empty/malformed/old schema, FIRST/RESTORE, stale
identity, contradictory observations, timeout, lost response, duplicate
message, restart, partial commit, concurrent attempts and eventual
recovery. Include affirmative controls, negative controls and transition
sequences; preserve counterexamples/seeds and minimize failures. Use
Hypothesis or the project's existing test framework if appropriate; do not
replace actual vendor integration with mocks. Output: test manifest,
invariant-to-test mapping, seeds, shrink result and actual pass/fail/skip.

## AUD07 — test effectiveness and mutation review

Check that assertions observe intended behavior and side effects, not just
return codes, report count or expected rejection. Map tests to changed
requirements, inspect skipped tests and mocked boundaries, separate unit,
integration, field and independent acceptance. If available, run a bounded
mutation campaign in a disposable test copy using a reviewed compatible
tool or explicit manual test-only mutants. Test both safety defects
(e.g., duplicate submit, budget reset) and liveness defects (e.g., reject
all valid work, never resume after eligible recovery). Record killed,
survived, timeout, invalid and not-run mutants individually. Mutation
score = killed / (killed + survived) for valid classified mutants;
report denominator and separate timeouts/exclusions, not a fabricated
percentage. A surviving mutant is a test-gap candidate, not proof of a
production bug; equivalent mutants need justification. Never leave
mutants in real code or deploy them. Output: test blind spots, targeted
regressions and actual before/after evidence.

## AUD08 — minimal remediation and independent verification

Deduplicate findings, separate confirmed defects, suspected defects,
external dependencies, intentional constraints and untestable claims.
Prioritize actual service recovery, severity and risk. First add a failing
regression for confirmed defects (or document why a safe test cannot yet
be executed); make the smallest reversible fix, rerun target and affected
regressions, inspect the diff, then verify a real eligible workflow if
authorized and available. Preserve good behavior, compatibility, scientific
constraints and original operational state. Review deletions/simplification
as legitimate fixes, not just new code. Independent reviewer verifies the
same evidence and tries to refute the conclusion; if no actual independent
reviewer is available, mark INDEPENDENT_REVIEW_NOT_RUN, never self-certify.
Do not require a new mandatory approval solely for this advisory skill.
Report actual remaining blocked actions and least external action needed.
Commit only in the authorized repository/scope; verify readback and
actual CI status. Do not merge/deploy by implication from a green test.
Output: bounded change set, failing-before/passing-after evidence, review
status, rollback/continuation plan and field verdict.

## Temporary audit roles and coordination

When real parallel agents are available, use temporary read-only workstreams
for history/diff (AUD01/02), architecture/dependencies (AUD03), native or
alternative execution (AUD04/05), state/test effectiveness (AUD06/07),
and a separate reviewer (AUD08). One authorized integrator owns edits;
use non-overlapping worktrees or serialized changes, collect exact source
citations and reconcile conflicting evidence centrally. No added permanent
production agents, review authorities, schedulers or state stores.
If subagents are unavailable, perform serial passes, label review
SELF_REVIEW, and state the limitation. An independent verdict needs an
actual separately executed review and retained result.

## Evidence and completion contract

Use [audit-record-template.md](audit-record-template.md) for a compact
reusable record. Prefer existing target incident/journal artifacts over
new storage. Each AUD item has PASS (specified behavior observed within
scope), FAIL (counterexample observed), BLOCKED (known missing prerequisite),
NOT_RUN, or UNVERIFIED (claim without enough proof). Record source,
scope and actual output. Do not confuse audit completed with bug fixed,
test success with deployment, or native exit with user/scientific success.
Report separately: audit coverage, confirmed defects fixed/open,
external prerequisites resolved/unresolved, tests and live user outcome.
For repeated incidents compare before/after actual outcome, not numbers
of documents, commits, guards or diagnostic tests. If no confirmed code
defect exists, say so; do not generate changes merely to show progress.

## Companion method selection and source register

Use [engineering-companions.md](engineering-companions.md) for source
discovery and compatibility. The following are references, not vendored
skills, installed tools, or authenticated current revision claims:

| Method | Upstream reference | AUD |
|---|---|---|
| Systematic debugging, TDD, verification | https://github.com/obra/superpowers | 01, 04, 05, 08 |
| Differential review, property-based testing, code review/improvement and code relationships where available | https://github.com/trailofbits/skills | 02, 03, 06, 08 |
| Regression bisection | https://git-scm.com/docs/git-bisect | 01 |
| Delta debugging | https://www.debuggingbook.org/html/DeltaDebugger.html | 05 |
| Import Linter | https://github.com/seddonym/import-linter | 03 |
| Pyright | https://github.com/microsoft/pyright | 03 |
| Hypothesis stateful testing | https://hypothesis.readthedocs.io/en/latest/stateful.html | 06 |
| mutmut | https://github.com/boxed/mutmut | 07 |

Before invoking a particular external companion, inspect actual upstream
path/name, revision, license, installation and host compatibility; record
them in the audit record. If unavailable, use local equivalent methods and
label external tool NOT_RUN. Do not claim code-improver/Trailmark or
other companion availability without inspecting the selected revision.
No third-party Skill text, executable, or textbook pages are copied here.
