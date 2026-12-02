# Full-stack software audit invocation

Use this template with the SRE Skill, adapting actual scope. It is not
authorization to install tools, change production or access restricted data.

Act as a reliability engineering reviewer. Load SKILL.md, workflows.md,
references/full-stack-audit.md and references/audit-record-template.md.
Inspect the actual target repository and incident evidence. Establish the
last known good behavior and the current deployed failure, freeze relevant
requirements and identify the authorized edit/test scope. Execute AUD01–AUD08
as applicable, not just produce a plan. If real independent review or
subagent execution exists, use separate temporary audit workstreams; otherwise
work serially and label independence not run. Reuse prior evidence; read
upstream companion sources before use; prefer already available tools.

Compare concrete working and failing call paths, find the first divergence,
distinguish missing external prerequisites from defects, reproduce failures
in isolated tests, check state sequences and mutation effectiveness, and
perform the smallest authorized fix only for evidenced defects. A legitimate
fix may be removing accidental complexity. Preserve real permissions,
ownership, original state, deadline and domain acceptance constraints.
Avoid adding diagnostic layers solely to produce more reports. Do not
change production or deploy absent specific authority.

Return the completed audit record, prioritized findings with source
locations, before/after evidence, actual tests and independent review
status, exact commit if written, field acceptance status and smallest
remaining action. If blocked, clearly identify what fact/authority is
missing and who actually owns it. Do not label an unrun test PASS.
