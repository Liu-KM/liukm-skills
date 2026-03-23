---
name: cs-paper-core
description: Plan and draft NeurIPS-style empirical CS/ML papers from research notes, repository context, experiment summaries, or partial drafts. Use when Codex needs to define a single paper message, organize contributions and evidence, or draft/refine abstract, introduction, related work, method, experiments, and limitations without inventing results or citations.
---

# CS Paper Core

## Overview

Use this skill to create the content backbone of an empirical CS/ML paper. Build one stable paper message first, then draft sections from shared objects rather than letting sections redefine each other.

## Follow The Core Workflow

1. Ground the draft in real artifacts.
   Read the repo, notes, result tables, figures, and any existing draft before deciding the story.
2. Build shared objects before writing prose.
   Load [shared_objects.md](references/shared_objects.md) and fill the minimum `Message Card`, `Contribution Map`, `Evidence Map`, and `Scope Card`.
3. Bind section intent explicitly.
   Load [section_intents.md](references/section_intents.md) and choose the target section's required slots and forbidden content before drafting.
4. Draft sections from the shared objects.
   Draft abstract, introduction, related work, method, experiments, and limitations as expansions of the shared objects. Do not let one prose section become the hidden source of truth for another.
5. Mark unknowns conservatively.
   If data, comparisons, or scope boundaries are missing, write explicit `TODO`, `CITATION NEEDED`, or `VERIFY RESULT` markers instead of inventing content.

## Collaboration Conventions

- Keep the number of user-facing intermediate documents as small as possible. By default, prefer one master paper-support document and add a new file only when the content has a clearly different lifecycle or would make the master document hard to use.
- Store intermediate writing artifacts in a dedicated support folder adjacent to the manuscript, for example `paper_support/`, rather than scattering them beside `main.tex`.
- When the user works primarily in Chinese or explicitly asks for bilingual verification, maintain a synchronized Chinese mirror for every intermediate writing artifact that is meant for review, including blocker lists, message memos, shared objects, and section plans.
- Update the English file and the Chinese mirror in the same turn. Prefer mirrored filenames such as `NAME.md` and `NAME.zh-CN.md`.
- Keep the English and Chinese versions aligned in structure, headings, status fields, and decision options so the user can compare them quickly.
- If a file is only scratch work and not intended for user review, keep it out of the bilingual mirror set.
- Prefer searchable uppercase placeholders for unresolved items so later updates can target them directly. Reuse a small stable set such as `TODO`, `DECISION_NEEDED`, `DATASET_TBD`, `EVAL_TBD`, `VERIFY_RESULT`, and `CITATION_NEEDED`.

## Apply These Guardrails

- Keep exactly one central message.
- Keep primary contributions to 2-4 items.
- Tie every strong claim to evidence already present in the repo, notes, or user-provided results.
- Keep section roles distinct:
  - abstract compresses
  - introduction motivates and positions
  - method explains mechanism
  - experiments validate claims
  - limitations bound scope
- Do not fabricate citations. If citation work is needed, use `cs-citation-grounding`.
- Do not make submission-readiness judgments here. If venue compliance matters, use `cs-venue-submission`.

## Do Not Use This Skill To

- verify whether a citation really exists
- certify that a draft is submission-ready
- invent quantitative results that are not present in the available artifacts
- replace a review pass focused on overclaim or style cleanup

## Draft Sections Deliberately

- Abstract:
  Start from problem, gap, key idea, main result, and takeaway. Keep it self-contained and specific.
- Introduction:
  Establish importance, state the insufficiency of prior work, present the core insight, preview the paper, and list contributions.
- Related work:
  Group papers by lines of work and explain how each group relates to the paper message. Avoid literature dumps.
- Method:
  Explain what the method is, why each design choice exists, and how the method addresses the claimed gap.
- Experiments:
  Present a validation chain from evaluation goal to setup to results to interpretation against claims.
- Limitations:
  State assumptions, failure cases, uncovered settings, and realistic future work driven by present gaps.

## Load References As Needed

- Load [shared_objects.md](references/shared_objects.md) to construct the common data model.
- Load [section_intents.md](references/section_intents.md) when drafting or revising a specific section.
- Load [writing_guidance.md](references/writing_guidance.md) when the draft needs stronger narrative framing or sentence-level clarity.

## Degrade Conservatively

- If the contribution is unclear, produce a tentative `Message Card` plus explicit open questions instead of polished prose.
- If evidence is incomplete, weaken the claim and leave `VERIFY RESULT` markers.
- If related work is uncertain, leave `CITATION NEEDED` markers and hand off to `cs-citation-grounding`.
- When a gap is structural rather than sentence-local, mark it with a searchable placeholder tag near the relevant section instead of burying it only in prose.
