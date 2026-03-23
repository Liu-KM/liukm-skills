# Citation Ledger

Use this object to keep citation work structured and auditable.

## Fields

- `citation_id`
- `query`
- `claimed_paper`
- `verified_title`
- `verified_authors`
- `year`
- `venue`
- `doi`
- `bibtex_key`
- `verification_status`
- `supported_claim_ids`
- `notes`

## Status Values

- `verified`: identity verified and metadata good enough to cite safely
- `partial`: likely correct, but some metadata or claim support remains unresolved
- `failed`: not safe to cite yet

## Update Rules

- Add one ledger item per citation task, not per draft paragraph.
- Preserve failed items; they are part of the audit trail.
- Use `supported_claim_ids` to connect literature work back to manuscript claims.
- Keep notes short and factual.
