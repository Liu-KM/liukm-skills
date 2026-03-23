# NeurIPS 2026 Rules To Check

Use official NeurIPS 2026 material as the source of truth.

## Core References

- Main Track Handbook 2026
  https://neurips.cc/Conferences/2026/MainTrackHandbook
- Paper Checklist Guide
  https://neurips.cc/public/guides/PaperChecklist
- Downloads / submission links
  https://neurips.cc/Downloads/2026

## High-Value Checks

### Formatting

- Main text is limited to 9 content pages, including figures and tables.
- References, optional appendices, and the mandatory checklist do not count as content pages.
- Use the LaTeX style file for that year.
- `preprint` is for public non-anonymous preprints, not anonymous submission.

### Double-Blind Submission

- Submission must be anonymized.
- Do not include acknowledgments at submission time.
- Avoid identifying links or linked material that breaks anonymity.
- Self-citations must preserve anonymization.

### Checklist And Transparency

- Include the NeurIPS paper checklist in the submitted PDF.
- Consider limitations, reproducibility, ethics, and possible harms.
- Authors remain responsible for all text, figures, and references, including any LLM-assisted content.

### LLM And Agent Use

- Editing assistance and basic code assistance do not need documentation.
- If agents or LLMs are an important, original, or non-standard part of the method, describe that in the experimental setup or equivalent section.
- Hallucinated citations are explicitly called out as a scientific integrity problem.

## What This Skill Should Flag

- style file year mismatch
- active `preprint` or `final` mode when checking anonymous submission readiness
- obvious author-identifying content in a non-anonymous mode
- missing or suspicious checklist/limitations/reproducibility coverage
- leftover template shell text
