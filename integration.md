# Integration

Standalone domain-skill mode, based on textbook2skill main SKILL.md metadata 0.3.0. Copy the entire directory into a configured Codex skill location, then invoke `sre-reliability-engineering` with a concrete task. Keep the source PDF outside the skill; provide it read-only when verifying claims. Load cards by topic and cite the chapter and page. Do not overwrite textbook2skill or Paper2Simu. No repository changes are included. Optional target mapping in references/paper2simu-adaptation.md is advisory and untested. Source metadata, coverage and JSONL card structure follow textbook2skill output contract v1. Candidate graph is not an approval engine.

## Optional engineering companions

Route recurring debugging, architecture, regression and deployment problems through [the companion roadmap](references/engineering-companions.md). Invoke only relevant, separately available and reviewed tools. Record exact source revisions and actual evidence; the SRE authority and validation boundaries remain unchanged.

## Whole-program audit invocation (0.2.0)

Copy the complete current Skill directory into its configured host location.
Read [full-stack audit](references/full-stack-audit.md), then use the
[invocation template](prompts/full-stack-audit.md) with an actual target
repository and evidence. Check the loaded Skill revision. External
companions are optional, separately reviewed methods, not dependencies.
Existing card schemas and source verification rules are unchanged.
