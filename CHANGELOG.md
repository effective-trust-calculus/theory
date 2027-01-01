# Changelog

This page summarizes changes between editions of Effective Trust Calculus. For corrections that affect earlier work, consult [Errata](ERRATA.md) even if you use a patch release.

## 0.1.1

This maintenance edition keeps the same 210 Core notes. It corrects admission and realization arguments, revises Gate query transport conditions and updates terminology.

### Corrections

- **[E-001](ERRATA.md#e-001--ordered-choice-and-issued-evaluation-history)** Ordered Choice stops at the first full admission. Earlier queries can exhaust evaluation names even when their alternatives are discarded. The correction reaches recursive calls, theorem hypotheses and proofs. Check the history and continuation premises for the tier you use.
- **[E-002](ERRATA.md#e-002--release-and-reuse-of-plan-names)** A released plan name can be claimed again. Check the ledger at each preparation.
- **[E-003](ERRATA.md#e-003--query-issuance-and-enclosing-discard)** A pre-query refusal issues nothing. Enclosing discard preserves the local outcome of an issued query.
- **[E-004](ERRATA.md#e-004--realization-typing-and-dependency-acyclicity)** The realization proof separates typing from validation and identifies where node acyclicity is assumed.
- **[E-005](ERRATA.md#e-005--gate-query-transport-batching-and-retries)** Recheck transport conformance, including bytes ignored by the decoder. The payload conditions are stricter.

### Other changes to conditions and evidence

- [Parallel Query Evaluation Schedule](theory/core/parallel-query-evaluation-schedule.md) §3 now requires typed admission equivalence to the canonical result in place of literal equality. Exact residual syntax and the identities of issued contracts remain binding. The comparator must be established independently.
- [Lifting Termination and Decidability](theory/core/lifting-termination-and-decidability.md) §2 includes name exhaustion in the result domain. An empty eligible pool at preparation leaves the whole Gate as a residual and issues no query.
- [Query-Instrumented Layer K Judgment](theory/core/query-instrumented-layer-k-judgment.md) explicitly includes capability output-entry formation in the pre-query decision read set. Pre-query nonanticipation remains a proof target.
- [Frozen Episode Protocol](theory/core/frozen-episode-protocol.md) §2.5 clarifies what GR-ROLE supplies for a crossing record. Its grounding uses the role key alone. Import still requires independent verification of publication by the selected event and all other import checks.
- [Visibility Profile Selection Contract](theory/core/visibility-profile-selection-contract.md) §4 reports a finite check of S1–S7 for both examples. S8 fell outside that computation. [Current-Core Generator Support Realizability](theory/core/current-core-generator-support-realizability.md) reports that an earlier computation built and checked 32 ordinary graphs (§3) and 32 Gate-flat graphs (§5) at interface level. Those checks alone do not establish full graph well-formedness or replace the mathematical constructions.

### Gate query transport

If you model dispatch, retries or batching, recheck [Gate Query Transport Realization](theory/core/gate-query-transport-realization.md) §§3–10.

- Prepared Gate contracts use the [episode-scoped reference](theory/core/gate-evaluation-occurrence.md) `(η,e)`. A local name alone cannot identify an occurrence across episodes. Any repeated episode must agree with its reference.
- Each carried query and each returned or cache-resolved result binds to one occurrence. A local evaluation or dispatch attempt must cover exactly its linked occurrences. A batch may span episodes while each logical family stays within its own episode.
- Account for the entire payload under the declared framing, including shared data and any content a decoder ignores. Only query encodings and permitted declared metadata may be carried. Sharing an encoding does not expand any member's evaluator view.
- A retry attempt may fail without a verdict. Preserve the occurrence's semantic input and snapshots across attempts. All bounded results supplied for that occurrence must agree with its semantic result. A failure that resolves the query requires a declared mapping satisfying [Bounded Gate Verdict Interface](theory/core/bounded-gate-verdict-interface.md) §6.
- Equal verdict values do not make occurrence references interchangeable. Caller-side attribution alone establishes no remote receipt, processing, billing or logging fact.

Erasing transport leaves the logical family and retained admission semantics unchanged. These conditions provide no certification of a particular implementation.

### Finding terms from 0.1.0

Four indexed terms have new names. The owning notes and section numbers are unchanged.

| Earlier term | Current term | Where to look |
|---|---|---|
| `O6-COMMIT` | committed item identity preservation | [Commit Contract Event Schema](theory/core/commit-contract-event-schema.md) §3.1 |
| `P3 role privacy` | support-node exclusivity | [Realization Footprint](theory/core/realization-footprint.md) §2.3 |
| `P4 reference-node discipline` | reference-node discipline | [Layer R Realization Contract](theory/core/layer-r-realization-contract.md) §7 |
| `RS-(E)-REF` | reference realization theorem | [Reference Realization Existence](theory/core/reference-realization-existence.md) §1, **Reference realization** |

Support-node exclusivity concerns role sharing and incident dependency edges. A realization frame may select the reference-node discipline. The reference realization theorem concerns the selected reference frame.

For older citations, see [labels used in 0.1.0](docs/CONVENTIONS.md#labels-used-in-010) and the [rule label table](docs/CONVENTIONS.md#rule-labels-from-010). Some headings have changed, so a link to an old heading may no longer land on the intended passage. Cite the edition, note and section number where available. Check the [errata](ERRATA.md) before relying on the result.

## 0.1.0

This first edition introduces the Core theory of admission, realization and execution. Start with [Results at a glance](docs/RESULTS_AT_A_GLANCE.md) for examples of what the theory establishes and [Claims and limits](docs/CLAIMS_AND_LIMITS.md) for the assumptions behind those results.

The [source index](reference/README.md) and [term index](reference/TERMS.md) connect the exposition to the governing definitions and arguments. [Extended](theory/extended/README.md) has no published modules in this edition. The [research program](research/README.md) describes work beyond Core.

## Reading version numbers

The version applies to the whole theory edition. Major releases signal foundational changes, minor releases introduce substantial additions, and patches cover maintenance and corrections. A correction can narrow or invalidate a result. During the 0.x series, foundational changes may also occur between minor versions.

Cite the edition, note title and section. For an unreleased revision include the commit as well.

[Home](README.md) · [Edition status](STATUS.md)
