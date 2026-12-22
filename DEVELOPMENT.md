# How ETC is developed

Nick Ernst (metavore) conceived and directs ETC. He develops the calculus in sustained collaboration with OpenAI’s ChatGPT and Anthropic’s Claude. AI collaborators have contributed mathematical constructions, proofs, counterexamples, implementation work, independent critiques and exposition. Nick decides which changes to accept and takes responsibility for publication.

## How claims are tested

A typical investigation starts with a proposed statement and a search for the smallest example that could break it. Separate review sessions examine definitions, proof steps and assumptions. Some reviews withhold earlier conclusions so the reviewer can approach the problem afresh. Finite checks help expose missing cases and test examples.

For instance, consider a claim that a computational replacement is safe because both versions eventually produce the same values. Ask whether one version can publish a partial result that the other cannot. That question changes which histories a proof must compare.

Agreement between reviewers can miss shared assumptions. An exhaustive check of a finite example establishes only what was checked. Readers can examine the [mathematical sources](reference/README.md) and [challenge a step](CONTRIBUTING.md).

## Project structure

This repository brings together the mathematical theory, reader guides, demonstrations and selected research. The plan is to develop Lean 4 formalizations alongside the corresponding mathematical statements. The Rust reference implementation follows a separate development and release schedule. Each implementation claim needs an identified revision, a supported setting and evidence for the claimed correspondence.

[Home](README.md) · [Edition status](STATUS.md)
