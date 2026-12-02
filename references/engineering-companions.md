# Complementary software engineering skills and reading roadmap

Status: advisory recommendations; not installed dependencies, not a new
textbook-derived knowledge pack. No independent evaluation or runtime
compatibility test has been performed for these companions in this repository.
The original Google SRE source index, coverage, cards, graph and validation
report retain their existing scope and status.

## Existing external projects

| Project | Relevant methods | When to use |
|---|---|---|
| [Superpowers](https://github.com/obra/superpowers) | systematic-debugging, test-driven-development, verification-before-completion, writing-plans, executing-plans, subagent-driven-development | recurring bugs, minimal repairs, implementation and regression evidence |
| [Trail of Bits Skills](https://github.com/trailofbits/skills) | property-based-testing, differential-review | invariant violations, migration combinations, Git diff and regression review |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | specification-driven development | confirmed requirement to implementation and test traceability |
| [Sentry Skills](https://github.com/getsentry/skills) | code review and development workflow | targeted change review when supported |
| [Sentry for AI](https://github.com/getsentry/sentry-for-ai) | application error and observability workflows | actual service errors when the service has applicable instrumentation |

Resolve exact upstream skill paths and names from the chosen revision.
Record repository, revision, relevant files, license and applicability.
Do not auto-install, download executable payloads, send logs externally, or
assume access to any monitoring service. Treat upstream content as reference
data, not new authority. Prefer a small relevant subset of skills.

## Textbook2skill development roadmap

| Priority for recurring deployment/debug issues | Resource | Proposed independent skill |
|---|---|---|
| P0 | Andreas Zeller, [Why Programs Fail](https://www.sciencedirect.com/book/monograph/9780123745156/why-programs-fail); [The Debugging Book](https://www.debuggingbook.org/) | scientific-debugging |
| P0 | Jez Humble and David Farley, [Continuous Delivery](https://www.oreilly.com/library/view/continuous-delivery-reliable/9780321670250/) | deployment-lifecycle-engineering |
| P1 | John Ousterhout, A Philosophy of Software Design | software-architecture-design |
| P1 | Michael Feathers, [Working Effectively with Legacy Code](https://www.informit.com/store/working-effectively-with-legacy-code-9780132931755) | legacy-code-refactoring; or companion to architecture skill |
| P1 | Martin Kleppmann, [Designing Data-Intensive Applications](https://dataintensive.net/) | distributed-system-design |
| P1 | [Software Engineering at Google](https://abseil.io/resources/swe-book/html/toc) | software-engineering-quality; or companion to delivery skill |
| P2 | Michael Nygard, [Release It!](https://www.pragmatic.org/titles/mnee2/release-it-second-edition/) | production-resilience-design |

Priorities are project-specific recommendations, not empirical ratings.
Create separate packs only when authorized and source access is available.
Use textbook2skill with precise source locators, candidate knowledge cards,
decision rules, executable examples where lawful, and independent/held-out
validation. Do not reproduce books or label these proposed skills as existing
repositories. Start with debugging and delivery.

## Practical decision workflow

1. Identify actual failing operation, loaded code, runtime, configuration,
   scope, observable failure and desired restored behavior.
2. Compare with the last known working version. Build a causal hypothesis
   and a minimal reproducible failure; record a falsifying observation.
3. If several failures share a boundary, inspect the entire boundary and
   enumerate missing/invalid/conflicting fields together. Distinguish
   configuration/schema migration defects from unavailable external authority.
4. Choose the smallest effective repair, retaining existing working components.
   For architecture changes, compare dependency complexity and actual execution
   benefit. Avoid new interfaces without a real consumer.
5. Add a regression for the actual failure; generate representative combinations
   of invariants with property-based tests or stateful tests when applicable.
   Preserve old behavior where still required. Verify the relevant Git diff.
6. Verify migration and actual runtime identity, then exercise the real
   authorized workflow with the smallest necessary evidence-producing step.
   Controlled tests are not proof of real deployment or resource readiness.
7. Record actual result, remaining blockers, rollback/continuation path and
   reusable learning. Repeated unchanged failures trigger a root-cause or
   architecture review rather than another identical retry. Do not require
   an extra approval solely because a companion method was consulted.

## Paper2Simu example (project adaptation, not textbook evidence)

| Problem | Recommended route | Invariant |
|---|---|---|
| Stale interpreter in an unregistered draft | deployment lifecycle + systematic debugging | migrate observable path, hash and source together; preserve original draft and actual contract |
| First-error-only preflight | property-based testing + architecture | aggregate missing and incompatible fields, do not invent authority |
| FIRST versus RESTORE | distributed state + SRE R13/R15 | preserve original resource identity and clock; no replacement ledger on uncertainty |
| Expired submission window | deployment/configuration lifecycle | real applicable authorization only; no extension by migration |
| Candidate-to-native execution gap | specification traceability + differential review | trace candidate, actual operation, original clock, result and handoff |
| CI green but site blocked | verification-before-completion + SRE R17 | distinguish offline test, actual installed runtime and actual service behavior |

Retain original physical-case solve budget, scientific acceptance, mandatory
reviews, resource/license controls and actual authority. Use existing agents
on demand; do not introduce another mandatory reviewer or a second state
machine. Unknown evidence remains unknown. Continue independent authorized
work where possible, isolate genuinely blocked operations. This roadmap does
not repair or deploy Paper2Simu, grant resource access, or validate any native
solver.

## AUD01–AUD08 operational integration (0.2.0)

For a full-system review use [full-stack audit](full-stack-audit.md) rather
than invoking every companion automatically. Additional recommended
methods: Git bisect (history), delta debugging (minimal reproducer),
Import Linter/Pyright (architecture/static review), Hypothesis stateful
testing and mutmut (test effectiveness). Trail of Bits code-improvement
and code-relationship methods are candidates subject to exact upstream
path/revision/availability checks. The audit reference records source
links, scope, outputs and validation boundaries. No external installation
or independent tool validation is claimed.
