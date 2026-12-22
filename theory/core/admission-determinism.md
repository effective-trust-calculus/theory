[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Admission Determinism

## 1. Axiom

For one fixed complete **local or finitely coordinated admission proposal**, the
admission result is unique up to typed fresh-name isomorphism.

This axiom applies to objects such as:

```text
one closed ActionSpec application at one locus
one finite coordinated Gate-side authority proposal
one prepared Gate evaluation under one declared verdict function
```

It does not quantify over an arbitrary recursive Pattern admission procedure.
Pattern-level canonicity is a theorem proved from constructor rules.

## 2. Complete modeled admission input

A complete local or coordinated input contains every semantic item permitted to
affect that proposal, including as applicable:

```text
proposal identity and full structural contract
presenting locus or finite declared locus family
current local resource and ownership frame
derived local admission comparison views
current local capability contexts
incoming reservations and resource claims
operational restriction interpretations
fixed evidence and policy snapshots
stable structural and requirement-slot namespaces
fresh-name state or allocation namespace
canonical capability-token and slot orders
coordination and atomicity contract
declared query input and SnapshotId for a Gate evaluation
the declared extensional verdict function or equivalent fixed verdict relation
```

Evaluator implementation identity, host process, query order, retry history,
ambient files, hidden mutable services, and undeclared signals are not semantic
input fields.

An omitted implementation-local fact may not change the semantic result. If a
fact may change a semantic result, it must be promoted into the complete modeled
input or the proposal is outside this axiom's scope.

## 3. Deterministic local result

The result is one of:

```text
Rejected(reason_class)

Admitted(
  selected aggregate local matches,
  reservation and resource-claim footprints,
  evidence-use references,
  fresh typed identifiers,
  admitted local or coordinated contract
)
```

For a prepared Gate evaluation, the semantic result fields additionally include:

```text
the declared query input and snapshot
the verdict class and any reason-class field fixed by the prepared Gate's declared result schema
Accepted, Refused, or Aborted outcome
the exact evidence-use binding map retained by the evaluation contract
```

Valid implementations of the same complete modeled proposal must agree on every
semantic result field. Raw diagnostics and implementation traces may differ.

## 4. Canonical aggregate matching

A finite requirement profile may have several feasible complete matches.
Admission uses one declared canonical selector over the complete feasible-match
set.

A suitable rule is:

```text
choose the least feasible full assignment
under the fixed slot and token orders
```

provided feasibility is solved globally.

Greedy slot-by-slot selection is not canonical unless independently proved to
return that assignment.

For a finite coordinated proposal, canonical selection applies to the complete
joint family of local matches and compatibility conditions.

## 5. Typed fresh-name isomorphism

Two local results may differ in raw fresh identifiers while remaining
semantically equivalent.

A valid typed isomorphism preserves:

```text
identifier sort
source structural position
resource identity policy and revision role
requirement-slot assignment
provenance relations
planned derivation incidence
planned authority and projection roles
reservation and resource-claim footprint roles
transaction membership (Gate-flat in the current core)
evidence-use binding roles
```

Pre-existing identifiers supplied by the input remain fixed.

## 6. Determinism of rejection and non-success

For one fixed complete modeled input, valid procedures may not disagree by
returning:

```text
admitted versus rejected
Accepted versus Refused or Aborted
semantically different rejection or non-success classes
non-isomorphic aggregate footprints
non-isomorphic planned local contracts
non-isomorphic evidence-use maps
```

Diagnostic wording and internal proof-search traces are not semantic result
fields unless expressly declared otherwise.

## 7. Gate-facing consequence

When a Gate evaluation is part of the proposal, its verdict class is one of the
semantic result fields governed by this axiom. Therefore it must be a function
of the complete modeled evaluation input, including the declared query input,
SnapshotId, and declared extensional verdict function.

[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) is the current interface contract
that satisfies this requirement by demanding declared-input extensionality and
episode stability. It is not an independent source of determinism used to prove
this axiom.

[Verdict Interface Necessity](verdict-interface-necessity.md) derives the converse conformance result: an
ambient-sensitive or episode-unstable verdict channel cannot satisfy Admission
Determinism.

This axiom does not assert that a verdict is true or that an evaluator is sound.

## 8. Admission versus execution determinism

This axiom concerns admission of one local or coordinated proposal.

It does not prove:

```text
private execution determinism
scheduler confluence
FlowGraph realization uniqueness
Pattern-level fold canonicity
```

Those are separate contracts and theorems.

## 9. No collapse inference

If a preprocessing map identifies two different source contexts:

```text
Phi(Gamma_1) = Phi(Gamma_2),
```

local admission determinism does not imply that computations originally defined
on `Gamma_1` and `Gamma_2` are equal. The axiom applies only after the complete
modeled input is fixed.

## 10. Relation to evidence stability

[Positive Evidence Stability](positive-evidence-stability.md) constrains one fixed positive predicate under a
support-preserving extension.

Admission Determinism fixes the result for one fixed complete modeled input.

Neither implies whole-Pattern monotonicity or Fold Canonicity.

---

**Declared prerequisites**

[Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Local Admission Comparison View](local-admission-comparison-view.md) · [Positive Evidence Stability](positive-evidence-stability.md) · [Requirement Satisfaction](requirement-satisfaction.md)

**Used as a prerequisite by**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Atomic Admission Determinacy](atomic-admission-determinacy.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Canonical Fold Conformance](canonical-fold-conformance.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Canonical Realization Uniqueness](canonical-realization-uniqueness.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Lifting Termination and Decidability](lifting-termination-and-decidability.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Verdict Interface Necessity](verdict-interface-necessity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
