# Issue Taxonomy

Use this taxonomy to keep findings precise.

## High-Severity Issues

### Unsupported Claim

Definition: a claim has no matching evidence, or the cited evidence does not actually support it.

Typical signals:
- abstract states a broad win; body only supports a narrow setting
- paper claims causal explanation from a descriptive ablation
- literature comparison is asserted without verified citation support

### Overclaim

Definition: evidence exists, but the stated scope is broader than the support.

Typical signals:
- "general" claim supported by one dataset family
- "efficient" claim supported without wall-clock, compute, or memory evidence
- "robust" claim supported only by one perturbation

### Inconsistency

Definition: two sections imply different problem settings, contribution scope, or result strength.

Typical signals:
- introduction frames a compression method; experiments frame a retrieval method
- limitations admit a narrow scope that the abstract ignores

## Medium-Severity Issues

### Missing Slot

Definition: a section fails to answer the reader question it is supposed to answer.

Examples:
- introduction lacks a clear gap
- method lacks design rationale
- experiments lack interpretation against claims

### Vagueness

Definition: a statement uses fuzzy wording where a specific statement is possible.

Typical signals:
- "significant improvement" with no number
- "various baselines" without names
- "real-world settings" with no operational definition

## Low-Severity Issues

### Redundancy

Definition: repeated claims, repeated background, or repeated phrasing that does not add evidence.

### Style

Definition: sentence-level clarity problems that do not change scientific meaning but hurt readability.

## Fixing Rules

- Do not patch `unsupported_claim` with stronger rhetoric.
- Fix `overclaim` either by weakening the claim or adding evidence.
- Fix `missing_slot` by adding the missing function, not by making nearby sentences prettier.
- Fix `style` last.
