# Source Policy

Use reliable metadata and paper sources in this priority order.

## Preferred Sources

1. DOI resolution and Crossref metadata
2. arXiv paper pages and arXiv API for preprints
3. Official venue pages or publisher pages
4. OpenAlex or Semantic Scholar as secondary discovery support

## Hard Rules

- Treat DOI-backed metadata as the strongest default source.
- Treat title-only search as provisional until the result is checked for identity.
- Treat citation strings from user notes or LLM output as untrusted until verified.
- Never convert vague memory into a polished citation.

## Failure Policy

If you cannot verify a citation:
- mark `verification_status` as `failed` or `partial`
- keep a placeholder key such as `PLACEHOLDER_verify_me`
- explain what was missing: title match, DOI, year, or support for the claim

## Claim Grounding Policy

Verification has two levels:
- identity verification: the paper exists and metadata is correct
- claim verification: the cited paper actually supports the manuscript statement

Do not treat the first as proof of the second.
