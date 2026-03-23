# Review Order

Check NeurIPS readiness in this order.

## 1. Entrypoint And Template

- find the main TeX file
- find the active `neurips_YYYY` package line
- note the active mode: submission, `preprint`, or `final`

## 2. Shell Text And Placeholder Risk

- detect leftover template sections
- detect empty abstract
- detect obvious sample text

## 3. Anonymity Risk

- active preprint/final mode
- acknowledgments
- identifying links
- obvious identifying text revealed by active mode

## 4. Compliance Sections

- checklist mention or integration
- limitations presence
- reproducibility discussion
- any method-level LLM disclosure if the paper clearly depends on LLM/agent methodology

## 5. Output

Return:
- a short summary
- high-risk items first
- then medium-risk items
- then manual-review items
