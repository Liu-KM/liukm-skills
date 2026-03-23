---
name: cs-venue-submission
description: Check NeurIPS submission readiness for LaTeX papers and draft manuscripts. Use when Codex needs to verify template year and mode, anonymization, obvious page-limit risks, checklist coverage, limitations/reproducibility/LLM-usage disclosures, or produce a submission compliance report for a NeurIPS paper.
---

# CS Venue Submission

## Overview

Use this skill to review a draft against NeurIPS submission constraints, not to rewrite the paper's scientific story. Read official NeurIPS guidance first, then inspect the project files.

## Run The Compliance Workflow

1. Identify the target manuscript entrypoint.
   Find the main TeX file and the active NeurIPS style import.
2. Load the current venue rules.
   Read [neurips_2026.md](references/neurips_2026.md) before making policy claims.
3. Run the static checker.
   Use `scripts/check_neurips_readiness.py` on the main TeX file to catch obvious problems.
4. Review missing policy items manually.
   Inspect anonymity, checklist, limitations, reproducibility, and any obvious leftover template content.
5. Output a compliance report.
   Summarize findings in `Venue Constraint Card` and `Submission Compliance Card` form.

## Use The Helper Script

Example:

```bash
python scripts/check_neurips_readiness.py main.tex --year 2026
```

The script only catches obvious structural issues. It does not replace judgment about scientific adequacy or exact page count after compilation.

## Apply These Guardrails

- Base venue claims on official NeurIPS documents, not memory.
- Separate "paper is good" from "paper is submission-compliant".
- Report exact risk class when possible: template mismatch, anonymity risk, leftover shell text, missing compliance section, or likely desk-reject issue.
- If an item cannot be checked statically, mark it as manual review required.

## Do Not Use This Skill To

- rewrite the scientific narrative of the paper
- verify whether a citation exists
- claim exact compiled page counts without compilation evidence
- replace a substantive paper review

## Load References As Needed

- Load [neurips_2026.md](references/neurips_2026.md) for official rules and links.
- Load [submission_cards.md](references/submission_cards.md) for the reporting objects and expected output format.
- Load [review_order.md](references/review_order.md) for the checklist order and common failure patterns.

## Degrade Conservatively

- If the script cannot determine a policy item statically, report it as manual review required.
- If the target venue year is unclear, state the assumption before evaluating the draft.
- If the paper is clearly non-anonymous or on the wrong template, surface that before lower-severity polish issues.
