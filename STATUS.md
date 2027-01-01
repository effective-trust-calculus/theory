# What belongs in this edition?

**Core edition · 0.1.1** This edition contains 210 mathematical notes, including eight axioms. It offers mathematical arguments in prose. The demonstrations illustrate finite calculations. Lean proof coverage and conformance of a particular implementation are separate questions.

**Review status.** Review to date has relied primarily on AI collaborators, with human direction and selection. We claim no external peer review or machine-checked proofs for this edition. Lean 4 formalization is planned. See [how the work was reviewed](DEVELOPMENT.md).

**Core edition** names the collection of notes. **Current Core** inside those notes refers to the semantic rules in scope. A theorem may cover only part of that profile. [How to read a restricted theorem](docs/CONVENTIONS.md#reading-limits)

## Why separate Core and Extended?

Imagine you want to understand a workflow, then replace it with a faster one. To understand the workflow you need the rules for admission, execution, failure and disclosure. To justify the replacement you also need a comparison between two workflows, a choice of what must be preserved and a proof that the particular change preserves it.

| Collection | What belongs here | How to use it |
|---|---|---|
| [Core](theory/core/README.md) | Shared definitions, axioms and foundational results | Start here for the meaning of a computation and the claims this edition makes. |
| [Extended](theory/extended/README.md) | Additional constructions, comparisons and applications | Use each published module with its stated baseline and extra premises. No modules ship in this edition. |
| [Research](research/README.md) | Investigations, examples, proposed constructions and open questions | Check the status and assumptions of each result. These summaries describe work beyond this edition. |

Core and Extended describe the role of the mathematics. A theorem in either can have a complete proof and restrictive hypotheses. A research investigation can also contain a finished argument before it has a place in a published module.

## Which text should I rely on?

For a historical citation, identify the edition, note and section. Check the [latest errata](https://github.com/effective-trust-calculus/theory/blob/main/ERRATA.md) for corrections affecting that edition. For example, [Fold Canonicity](theory/core/fold-canonicity.md) §1 distinguishes agreement between procedures from agreement with the canonical fold. Check the applicable tier and the history of queries already issued.

Use the formal statements and their hypotheses in the [source index](reference/README.md). Reading guides summarize them. References marked outside Core give context beyond the included material. Please [report discrepancies](CONTRIBUTING.md) if a summary goes further than its source.

[Home](README.md) · [Licensing](LICENSE.md) · [Claims and limits](docs/CLAIMS_AND_LIMITS.md) · [How ETC is developed](DEVELOPMENT.md)
