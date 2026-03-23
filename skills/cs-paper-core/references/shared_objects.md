# Shared Objects

## Contents

- Message Card
- Contribution Map
- Evidence Map
- Scope Card
- Section Draft Object
- Section Intent Card
- Default Fallbacks

Use these exact object names and keep them stable across drafts. Treat them as the internal contract for the writing workflow.

## Message Card

Purpose: hold the single semantic anchor for the paper.

Fields:
- `paper_title_hint`
- `central_message`
- `target_problem`
- `why_it_matters`
- `insufficiency_of_prior_work`
- `key_idea`
- `main_benefit`
- `target_setting`
- `target_reader`
- `reader_takeaway`
- `non_core_material`

Rules:
- Keep exactly one `central_message`.
- Keep each field short and stable.
- Expand these fields into prose later; do not replace them with freeform summary paragraphs.

## Contribution Map

Purpose: enumerate the paper's core contributions.

Each contribution item should contain:
- `contribution_id`
- `contribution_text`
- `contribution_type`
- `novelty_against_prior`
- `value_to_reader`
- `priority`
- `belongs_to_message`

Rules:
- Keep 2-4 contributions total.
- Mark only 1-2 contributions as `primary` unless the paper truly needs more.
- Downgrade unsupported side stories to `secondary` or `non_core_material`.

## Evidence Map

Purpose: align claims with actual supporting evidence.

Each evidence item should contain:
- `evidence_id`
- `linked_claim_id`
- `linked_claim_text`
- `support_type`
- `support_location`
- `support_strength`
- `scope_of_support`
- `overclaim_risk`
- `missing_support`

Rules:
- Treat this as the claim ledger for the whole paper.
- Update it when experiments or analyses are added.
- Use `missing` and `high` risk values openly instead of silently overstating confidence.

## Scope Card

Purpose: capture assumptions and boundaries.

Fields:
- `assumptions`
- `valid_settings`
- `invalid_settings`
- `known_failure_cases`
- `unresolved_risks`
- `limitation_summary`

Rules:
- Keep limitations consistent with method and experiments.
- Use this object to stop the abstract or introduction from drifting into unsupported generality.

## Section Draft Object

Purpose: standardize section outputs.

Fields:
- `section_name`
- `rhetorical_goal`
- `input_objects_used`
- `supported_contribution_ids`
- `draft_text`
- `explicit_claims`
- `slot_coverage`
- `unresolved_issues`

Each `slot_coverage` item should contain:
- `slot_name`
- `covered`
- `supporting_text_span`
- `linked_object`
- `quality_note`

Rules:
- Always record which contributions the section serves.
- Always note unresolved issues rather than burying them in prose.

## Section Intent Card

Purpose: make section expectations explicit before writing.

Fields:
- `section_name`
- `rhetorical_goal`
- `reader_question_answered`
- `required_slots`
- `recommended_order`
- `must_reference_objects`
- `forbidden_content`
- `success_criteria`

Rules:
- Bind a section intent before drafting a section.
- Treat `required_slots` and `forbidden_content` as hard constraints.

## Default Fallbacks

When information is missing:
- Write `TODO` for missing content.
- Write `VERIFY RESULT` for unconfirmed quantitative claims.
- Write `CITATION NEEDED` for unsupported literature references.
- Keep unsupported material out of `primary` contributions.
