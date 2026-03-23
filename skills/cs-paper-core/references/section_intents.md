# Section Intents

## Contents

- Abstract
- Introduction
- Related Work
- Method
- Experiments
- Limitations
- Use The Cards Correctly

Use these intent cards when drafting or revising a section.

## Abstract

Reader question: What did this paper do, why does it matter, and what is the main result?

Required slots:
- `problem`
- `gap`
- `key_idea_or_contribution`
- `main_result`
- `significance_or_takeaway`

Forbidden content:
- long background
- implementation detail dumps
- unsupported strong claims
- side results not tied to the core message

## Introduction

Reader question: Why is this problem important, why is prior work insufficient, and why should I continue reading?

Required slots:
- `problem_importance`
- `insufficiency_of_prior_work`
- `core_insight`
- `paper_overview`
- `contribution_list`

Forbidden content:
- literature chronology
- premature low-level implementation detail
- unsupported generalization claims

## Related Work

Reader question: Where exactly does this paper sit relative to existing lines of work?

Required slots:
- `prior_work_groups`
- `strengths_of_existing_lines`
- `unresolved_gap`
- `positioning_of_this_work`

Forbidden content:
- literature dumps
- unfair weakening of prior work
- paragraphs that summarize papers without connecting them to the message

## Method

Reader question: What is the method and why should this design address the claimed gap?

Required slots:
- `setup_or_notation`
- `high_level_intuition`
- `formal_or_structural_definition`
- `mechanism_or_pipeline`
- `design_rationale`

Forbidden content:
- marketing language
- unexplained module names
- experiment conclusions inside the method
- inconsistent symbols or terminology

## Experiments

Reader question: Which claims does each experiment support, and how strong is that support?

Required slots:
- `evaluation_goal`
- `setup_and_baselines`
- `main_results`
- `ablation_or_analysis`
- `interpretation_against_claims`

Forbidden content:
- unrelated result piles
- numbers without interpretation
- unexplained baseline choices
- mixing core and auxiliary results without structure

## Limitations

Reader question: Where does this method stop working or remain incomplete?

Required slots:
- `assumptions`
- `valid_scope`
- `failure_cases`
- `uncovered_settings`
- `realistic_future_work`

Forbidden content:
- generic future work filler
- weak "there is room for improvement" language
- limitations that contradict the method or experiments

## Use The Cards Correctly

- Draft from the intent card and shared objects, not from another section's prose.
- If a required slot is weak, record it in `slot_coverage`.
- If a forbidden pattern is unavoidable because data is missing, flag it in `unresolved_issues`.
