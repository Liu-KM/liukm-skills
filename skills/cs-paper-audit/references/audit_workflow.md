# Audit Workflow

Run the review in a strict order so scientific issues are not hidden by surface polish.

## Pass 1: Reconstruct The Paper Message

- Extract the paper's central message.
- List primary and secondary contributions.
- Note the strongest claimed results.
- Compare abstract and introduction for message drift.

If the central message changes across sections, report that first.

## Pass 2: Check Claim Coverage

For each strong claim:
- locate the claim text
- identify the supporting experiment, analysis, theorem, or citation
- assess support strength
- note missing or weak support

Escalate if:
- the abstract states a stronger claim than the experiments support
- the introduction promises evidence that the body never delivers
- the limitations section quietly contradicts the introduction

## Pass 3: Check Required Slots

Review each section against its intended purpose:
- abstract must compress the full story
- introduction must motivate and position
- method must explain mechanism and rationale
- experiments must validate claims
- limitations must bound scope

Report missing slots explicitly. Do not hide them inside generic prose feedback.

## Pass 4: Check Reader Load

After scientific checks, inspect:
- redundancy
- vague nouns
- overly long sentences
- terminology drift
- weak topic sentences

Only now propose local rewrites.

## Report Format

For each finding, provide:
- `audit_target`
- `issue_type`
- `severity`
- `evidence`
- `suggested_fix`

Order findings:
1. scientific correctness and support
2. structural coverage
3. clarity and style

If no serious finding exists, say so explicitly and mention residual risks or unverified areas.
