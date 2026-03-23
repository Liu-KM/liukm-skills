# Submission Cards

Use these objects to report venue checks consistently.

## Venue Constraint Card

Fields:
- `venue_name`
- `year`
- `page_limit_main`
- `reference_policy`
- `anonymization_rules`
- `template_requirement`
- `checklist_requirement`
- `llm_disclosure_rule`
- `notable_desk_reject_risks`

## Submission Compliance Card

Fields:
- `venue_name`
- `checked_items`
- `missing_items`
- `high_risk_issues`
- `suggested_actions`
- `ready_for_submission`

## Reporting Rules

- Fill both cards even when the result is "not ready".
- Use concrete, actionable wording.
- Distinguish:
  - hard failures
  - likely problems
  - manual review items
