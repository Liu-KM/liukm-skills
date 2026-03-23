# Writing Guidance

This skill is calibrated to mainstream CS/ML paper-writing advice, especially NeurIPS-style empirical papers.

## Keep The Narrative Primary

Compress the paper into one memorable technical story:
- what is claimed
- why the reader should care
- what evidence supports it

If the contribution cannot be stated in one sentence, refine the message before drafting.

## Write The Abstract Like A Compression Layer

Use a five-part progression:
1. problem
2. gap
3. key idea
4. strongest evidence
5. takeaway

Delete opening sentences that could fit almost any ML paper.

## Use The Introduction To Position The Contribution

- Establish the problem and why it matters now.
- State what prior work fails to provide.
- Introduce the core insight before low-level detail.
- Give a short, falsifiable contribution list.

Do not turn the introduction into a second related-work section.

## Use The Method To Explain Causally

For each design element, answer:
- what it is
- why it exists
- how it addresses the gap

If a module name cannot be paraphrased into plain language, the explanation is incomplete.

## Use The Experiments As A Validation Chain

Structure experiments as support for claims, not as a result warehouse.

For each major experiment, make explicit:
- what claim it tests
- why the setup is appropriate
- what the result shows
- what remains unsupported

## Write Sentences For Reader Load

Apply these sentence-level rules:
- keep subject and verb close
- place old information early and new information late
- put the sentence payoff near the end
- prefer active verbs over nominalized nouns
- define terms once, then stay consistent

## Stay Conservative

- Do not inflate "works in this setting" into "general solution".
- Do not turn one ablation into a universal causal claim.
- Do not hide negative or mixed evidence if it affects the main claim.

## Useful Sources

- Neel Nanda, "Highly Opinionated Advice on How to Write ML Papers"
  https://www.alignmentforum.org/posts/eJGptPbbFPZGLpjsp/highly-opinionated-advice-on-how-to-write-ml-papers
- Sebastian Farquhar, "How to Write ML Papers"
  https://sebastianfarquhar.com/on-research/2024/11/04/how_to_write_ml_papers/
- Gopen and Swan, "The Science of Scientific Writing"
  https://cseweb.ucsd.edu/~swanson/papers/science-of-writing.pdf
- Ethan Perez, "Easy Paper Writing Tips"
  https://ethanperez.net/easy-paper-writing-tips/
- Zachary Lipton, "Heuristics for Scientific Writing"
  https://www.approximatelycorrect.com/2018/01/29/heuristics-technical-scientific-writing-machine-learning-perspective/
