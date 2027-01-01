# Errata

If you find a possible error, [report the result and the affected edition](CONTRIBUTING.md).

An open notice can appear before a repair is available. A gap in a proof may leave the claim unresolved. A counterexample can establish that the claim itself fails. We distinguish both cases from a valid result superseded by a more useful formulation.

## Corrections to 0.1.0

These notices affect [0.1.0](https://github.com/effective-trust-calculus/theory/tree/v0.1.0). The links below lead to the corrected passages in this edition. See also the [transport conformance changes](CHANGELOG.md#gate-query-transport).

### E-001 — Ordered Choice and issued evaluation history

**Corrected in 0.1.1.** [Ordered Choice Determinacy](theory/core/ordered-choice-determinacy.md) §§1–2, [Canonical Lifting Fold](theory/core/canonical-lifting-fold.md) §§1, 1.1, 3.1, 6 and 11, and [Fold Canonicity](theory/core/fold-canonicity.md) §§1–2 and 7.

The earlier rule text and proofs treated alternatives as independently probeable from the same initial state. In Canonical Lifting Fold, §6 conflicted with the exclusion in §7.1 and with the visitation and issued-name rules already given in [ETC-Valid Admission Procedure](theory/core/etc-valid-admission-procedure.md) §9.

Ordered Choice stops at the first fully admitting alternative. After an unsuccessful alternative, the saved ledger is restored. Every evaluation name actually issued remains spent throughout the episode.

For example, suppose only one evaluation name is available. The first Gate uses it and receives `NO`. A second Gate that would fully admit in isolation cannot prepare a query. If the third alternative is `Empty`, it wins. Restoring the evaluation name would incorrectly select the second alternative. Probing past a winner can also issue an extra query even when the retained result stays the same.

The first-full-admission rule survives. Canonical Lifting Fold §1 governs every recursive call, including the calls in §4 for Sequence. Each call must exclude earlier issues in the episode. Equal retained ledgers alone cannot establish equal future admission behavior.

**Where to recheck earlier arguments**

- **Visitation and rollback.** See [Pattern Grammar](theory/core/pattern-grammar.md) §6, [ETC-Valid Admission Procedure](theory/core/etc-valid-admission-procedure.md) §§8–9 and the local-delivery passages at the ends of Canonical Lifting Fold, [Action Occurrence](theory/core/action-occurrence.md) and [Staged Admission Ledger](theory/core/staged-admission-ledger.md). Rollback cannot restore a spent evaluation name.
- **Reached probes and continuations.** Check the history and eligibility hypotheses in [Sequential Prefix Determinacy](theory/core/sequential-prefix-determinacy.md) §1, [Fold Fresh-Name Equivariance](theory/core/fold-fresh-name-equivariance.md) §2 and [Lifting Termination and Decidability](theory/core/lifting-termination-and-decidability.md) §2.
- **Schedules, failure and erasure.** Recheck [Parallel Query Evaluation Schedule](theory/core/parallel-query-evaluation-schedule.md) §§3 and 5, [Query-Instrumented Layer K Judgment](theory/core/query-instrumented-layer-k-judgment.md) §9, [Layer K Failure and Residual Projection](theory/core/layer-k-failure-and-residual-projection.md) §§2, 4 and 7 and the statement and proof of [Evaluator Erasure at Layer K](theory/core/evaluator-erasure-at-layer-k.md). Erasing one derivation's query instrumentation cannot establish agreement across schedules.

**Fold Canonicity** now makes additional history and evaluation-name conditions explicit at higher tiers. Condition (N) asks whether both sides have an eligible evaluation name or neither does. For the two actual Parallel-free traversals, Lemma AV derives (N) from the corresponding earlier issues before each paired preparation. Tier 0a and AV retain their scope. Apply the Tier 0a limit of one static Gate position after desugaring. ETC-Valid Admission Procedure §11 makes cross-procedure agreement conditional on the applicable Fold Canonicity premises. Tier 0b-F still requires independent canonical conformance and lawful designation across multiple Gates. Justify auxiliary comparisons separately under §1.1. Tiers 1-GF and 1-G still require (N) and their respective continuation or family conditions. Unrestricted agreement remains open.

### E-002 — Release and reuse of plan names

**Corrected in 0.1.1.** [Sortwise Fresh-Name Eligibility](theory/core/sortwise-fresh-name-eligibility.md) §4, clause 5.

The claim that a released plan name is absent from every later incoming ledger is false. One Gate can release a plan name, a second can reuse and retain it, and a third can then find it unavailable.

Terminal discard releases the discarded probe's own claim. Apply clause 2 to each later preparation's incoming ledger. Recheck any inference of continuing availability from a past release. Clauses 1–4 and Fold Canonicity §7 (Lemma AV) retain their scope. Issued evaluation names remain subject to E-001.

### E-003 — Query issuance and enclosing discard

**Proof corrected in 0.1.1.** [Canonical Fold Conformance](theory/core/canonical-fold-conformance.md) §1, independent proof sketch, and Proposition Q0.

The sketch implies that every unsuccessful probe leaves an issued query. A Gate refused before issuance contributes zero occurrences. An unsuccessful Gate drops its own tentative ledger changes. An admitted prefix of a surrounding Sequence can survive.

Q0's proof also treats enclosing discard as mutually exclusive with the local outcome. When counting queries, distinguish pre-query refusal, issue without local admission, and issue with local admission. Apply enclosing disposition separately to an issued occurrence, preserving its local outcome. The bounded retained-conformance statement and Q0's zero-or-one bound keep their stated scope.

### E-004 — Realization typing and dependency acyclicity

**Proof corrected in 0.1.1.** [Realization Soundness](theory/core/realization-soundness.md) §2.

The proof conflates construction-time typing rejection with validation of emitted carriage. It also overstates the node-level acyclicity result of [Planned Supply Order Redundancy](theory/core/planned-supply-order-redundancy.md).

Check completed-graph validation separately from construction-time typing. In the applicable Gate-free case the supply argument preserves commit-group order and quotient acyclicity. It establishes node-level dependency acyclicity for the reference frame. For other frames, (P) relies on well-formedness of the completed graph. The induction does not independently establish commit-group schedulability or all remaining well-formedness conditions. Apply those checks to the completed graph. Recheck any inference of node acyclicity from quotient acyclicity alone. The hypotheses and conclusions of (T) and (P) stand.

### E-005 — Gate query transport, batching and retries

**Corrected in 0.1.1.** [Gate Query Transport Realization](theory/core/gate-query-transport-realization.md) §§3–4 and 7–10.

In 0.1.0, §7 required a payload to decode to one occurrence's view, while §9 allowed batches whose members could have different views. Section 8 could also be read to require a result from every retry attempt. A failed attempt can supply no verdict and a later attempt can resolve the same occurrence.

Equal inputs alone never justify swapping responses. Two episodes can resolve the same obligation identifier differently. Even when declared inputs, snapshots, obligation resolution and the declared verdict function agree, equal verdict values do not authorize exchanging occurrence-specific references or dropping bindings.

**Recheck transport conformance.** Each query must decode to its own view. The whole-payload rule is stricter than in 0.1.0. An undeclared attachment violates it even if the decoder silently discards the attachment. See the [transport changes](CHANGELOG.md#gate-query-transport) for binding and retry requirements. Logical query families and retained admission semantics are unchanged.

## Reading a notice

Each notice keeps a permanent identifier such as E-001. It names the affected editions, note and section, describes the defect and states what remains established. It identifies known consequences for dependent results and flags any that still need review.

When a repair or withdrawal becomes available, the same notice records the outcome and links to the relevant edition. Closed notices remain here for readers working with older versions. For a historical citation, check the latest copy of this page.

[Changelog](CHANGELOG.md) · [Home](README.md)
