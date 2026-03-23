---
name: cs-paper-audit
description: Audit NeurIPS-style empirical CS/ML paper drafts for unsupported claims, claim-evidence mismatch, missing rhetorical slots, vague positioning, redundancy, and sentence-level clarity issues. Use when reviewing existing abstract, introduction, method, experiments, or limitations sections and when preparing a draft for advisor feedback or submission.
---

# CS Paper Audit

## Overview

Use this skill to review an existing draft rather than inventing new science. Audit claims and section coverage first, then audit clarity and concision.

## Run The Audit In This Order

1. Check message consistency.
   Compare the abstract, introduction, experiments, and limitations against the paper's stated message and contribution set.
2. Check claim-to-evidence alignment.
   Load [issue_taxonomy.md](references/issue_taxonomy.md) and verify that strong claims are supported by the `Evidence Map` or by explicit evidence in the draft.
3. Check section slot coverage.
   Load [audit_workflow.md](references/audit_workflow.md) and inspect whether each section covers its required slots with adequate specificity.
4. Check style and reader load.
   Load [style_rules.md](references/style_rules.md) and trim redundancy, vague phrasing, overpacked sentences, and inconsistent terminology.
5. Produce findings first.
   Lead with concrete issues ordered by severity. Only provide rewritten prose for local fixes, not as a substitute for the report.

## Output A Structured Audit

For each issue, capture:
- target section
- issue type
- severity
- evidence from the draft or shared object
- suggested fix

Useful issue classes:
- `unsupported_claim`
- `overclaim`
- `inconsistency`
- `missing_slot`
- `vagueness`
- `redundancy`
- `style`

## Apply These Guardrails

- Do not invent new results or contributions.
- Do not silently "fix" scientific gaps by rewriting them as stronger prose.
- Do not collapse scientific and stylistic findings into one bucket.
- Prefer local revisions over whole-paper rewrites unless the user explicitly asks for a rewrite.

## Do Not Use This Skill To

- create the first version of a paper from scratch
- certify venue compliance
- replace citation verification
- hide scientific problems behind smoother writing

## Load References As Needed

- Load [audit_workflow.md](references/audit_workflow.md) for the section-by-section audit order and reporting format.
- Load [issue_taxonomy.md](references/issue_taxonomy.md) for claim, scope, and evidence failure modes.
- Load [style_rules.md](references/style_rules.md) for sentence-level and paragraph-level clarity checks.

## Degrade Conservatively

- If the draft lacks an explicit `Evidence Map`, infer one provisionally and mark the audit as partial.
- If the paper is too incomplete for a full audit, return a structural audit rather than pretending to verify scientific support.
- If a fix would change scientific meaning, recommend the fix but do not apply it silently.
