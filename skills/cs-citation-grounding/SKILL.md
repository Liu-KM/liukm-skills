---
name: cs-citation-grounding
description: Verify CS/ML citations and ground manuscript claims to real sources using DOI, Crossref, arXiv, and other reliable metadata sources. Use when Codex needs to check that papers exist, fetch or verify BibTeX, build a citation ledger, find safe placeholders for unverified references, or support related work without hallucinating citations.
---

# CS Citation Grounding

## Overview

Use this skill whenever citation accuracy matters. Prefer verified metadata and conservative placeholders over convenient guessing.

## Follow These Hard Rules

- Never generate BibTeX from memory.
- Never cite a paper you cannot verify.
- Mark unresolved references as placeholders or failed items in the `Citation Ledger`.
- Separate "paper exists" from "paper supports this claim"; both checks matter.

## Do Not Use This Skill To

- rewrite a full related-work section on its own
- infer a paper from a vague memory and present it as verified
- treat metadata lookup as proof that the paper supports a claim

## Run The Citation Workflow

1. Normalize the request.
   Decide whether you are verifying a DOI, an arXiv identifier, a title, or a manuscript claim that needs support.
2. Verify paper identity.
   Use `scripts/verify_citation.py` first for DOI, title, or arXiv checks. Then cross-check with the paper page or another reliable source when needed.
3. Fetch safe metadata.
   Prefer DOI-backed metadata and programmatic BibTeX. If DOI is absent, record a partial result instead of fabricating a full citation.
4. Bind citations to claims.
   Update the `Citation Ledger` with what the source supports and what it does not support.
5. Fail conservatively.
   If the citation remains uncertain, output a placeholder and tell the user exactly what could not be verified.

## Use The Helper Script

Examples:

```bash
python scripts/verify_citation.py --doi 10.48550/arXiv.1706.03762
python scripts/verify_citation.py --title "Attention Is All You Need"
python scripts/verify_citation.py --arxiv 1706.03762
```

Use script output as input to your reasoning, not as the whole task. The script verifies identity and metadata; you still need to judge whether a paper actually supports the target claim.

## Load References As Needed

- Load [source_policy.md](references/source_policy.md) for safe-source and failure rules.
- Load [workflow.md](references/workflow.md) for the verification sequence and placeholder policy.
- Load [citation_ledger.md](references/citation_ledger.md) for the shared object format.

## Degrade Conservatively

- If DOI lookup fails but arXiv metadata exists, return an arXiv-backed result with clear notes.
- If title-only search is ambiguous, keep the result provisional or failed.
- If claim support is uncertain, say so explicitly even when the paper identity is verified.
