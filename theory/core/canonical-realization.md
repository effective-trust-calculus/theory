[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Canonical Realization

## 1. Definition

The **canonical realizer** recursively compiles one admitted Pattern structure and
its staged ledger into one FlowGraph.

Write:

```text
realize_R(K, KLedger; RFrame) = Success(F, Entry_K, Exit_K, RF)  OR  Reject(reason)
```

The notation keeps its existing arity. It is defined for one fixed
well-formed realization frame `RFrame[P_R]` that is profile-continuous:
`VProfileRef(P_R) = VProfileRef(P_K)` for the admission frame that produced
`(K,KLedger)` ([Layer R Realization Contract](layer-r-realization-contract.md) §2.1). It does not choose `P_R`
recursively, per Atom, per Gate, or for any edge. Every child and every
constructor attachment belongs to that same typing context. A distinct frame
`RFrame[Q]` defines a separately fixed realization input, not the same
invocation of this function.

**Typing rejection.**

```text
realize_R(K, KLedger; RFrame[P_R]) = Reject(r) on typing grounds
  iff  not RTypeOK(K, KLedger, P_R)      (Canonical Lifting Fold §3.1)
```

The reason `r` names the first failing obligation in a fixed static order:
Atoms and Gates in the structural-position order of `K`, contained Atoms of a
Gate body before its `G1` check, and within one Atom the order V1, V2, V3 of
[ActionSpec Semantic Contract](actionspec-semantic-contract.md) §13. The decision is taken before any node is
constructed. Otherwise the realizer constructs `F` by §§2–9.1.

This rule defines when realization rejects for typing reasons. It is not by
itself a proof that construction succeeds with a well-formed graph. For the
reference realization frame `RFrame_ref[P_R]` ([Layer R Realization Contract](layer-r-realization-contract.md)
§7), that claim is supplied by [Reference Realization Existence](reference-realization-existence.md) for the
selected reference frame, under its stated finite Gate-flat current-Core
quantifiers. This does not extend construction existence to another frame. For another well-formed frame, satisfiability of its representation
rules for every admitted input is the open all-frame obligation of S30
(formerly S20 SQ5, SQ12).

**Carriage emission rule.** The realizer emits a nonempty carriage item only
where a source contract makes the item mandatory. Every emitted item has exactly
one view:

```text
kind                         item                        view
ResourceAvailability,        ActionSpec input view of    ResView_{P_R}(T) for the
input-form                   the slot (Action Occurrence slot type T
ResourceDerivationPlan       Realization §§3, 6)
PlannedResourceSupply        consumer slot's input view  ResView_{P_R}(T_x)
                             (§9.1)
LocalDeliverySupportPlan     local-delivery-support      ItemView_{P_R}(LocalDeliverySupport,
                             item (Action Occurrence       destschema_a(π,δ), classification of π)
                             Realization §7)
BoundaryInput, BoundaryOutput, transfer item fixed by the ItemView_{P_R}(BoundaryTransfer, ...)
BoundaryPayload              admitted transfer contract,
                             where it fixes one
AttestationDependency        record-plan item            ItemView_{P_R}(GateRecord, ...)
GateDeliveryFactorPlan       Gate-delivery-support item  ItemView_{P_R}(GateDeliverySupport, ...)
                             (Boundary Transaction Realization §§3, 4, 7)
```

The identities and declaration contents an item preserves (occurrence and
declaration keys, the source view family, transform and destination schema of
a local delivery, transaction and slot identities, exact source, ordered loci, support role and four admitted typing fields of a Gate item) are its
reference fields, not its view ([Typed Semantic Carriage](typed-semantic-carriage.md) §1). A view is a
type-level semantic view: items sharing a view stay distinct by their
reference fields, and the support-descriptor view of a local-delivery-support
item is not the view of any observation it may later deliver.

On every other kind and source, including the empty-permitted and
license-conditional kinds of [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §3.5.1 and the
Gate-side `CapabilityAvailability` and `AuthorityUse` incidences of
Boundary Transaction Realization §2.1, it emits carriage only under a separate
exact carriage license admitted with the contract. Current Core defines no such
license constructor, so canonical carriage on those kinds is empty. The license
of each emitted item is its emitting source contract or plan.

**Lemma CR-TYPE.** If `RTypeOK(K,KLedger,P_R)`, then every item the realizer
emits is a `CarriageItem_(P_R)` with one defined `view_(P_R)`, within its kind's
upper bound and licensed by its emitting source contract. Hence the typing,
upper-bound and license clauses of `CarriageChecked(F,P_R)` hold for every
carried item of the constructed `F`; the field-fidelity clause holds because
the constructor copies each item's reference fields from its declaration.

*Proof.* By the emission rule, each emitted item is one of the listed mandatory
items. A resource-input item for slot `x` of type `T` has view `ResView_{P_R}(T)`,
defined by V3 for the Atom owning `x`; for `PlannedResourceSupply` that is the
consumer Atom. A local-delivery-support item for `(π,δ)` has view
`ItemView_{P_R}(LocalDeliverySupport, destschema_a(π,δ), classification of π)`,
defined by the last clause of V2. A Boundary Transaction item of key `k` has view
`ItemView_{P_R}(k)`, defined by `G1`. Each item is emitted only from its own
admitted contract or plan, which is its source license under
[FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §3.5.1, and each lies within its kind's upper bound
of §3.5 there. Empty-permitted kinds carry nothing. □

For a validly admitted `(K,KLedger)` under `AFrame[P_K]`, `RTypeOK` holds by
Lemma ADM-RTYPE of [Canonical Lifting Fold](canonical-lifting-fold.md) §3.1, so the realizer never rejects
on typing grounds. Field fidelity of each item to its source declaration is a
separate clause of `CarriageChecked` ([Typed Semantic Carriage](typed-semantic-carriage.md) §1.2), which
the constructor meets by copying the declaration. `RTypeOK` is strictly stronger than typability of the emitted
items, since V1 and the record-schema clause of `G1` type commit-time artifact
fields that Layer R does not carry; checking the whole predicate keeps the
typing rejection exact and independent of the realizer's construction order.
The output check `CarriageChecked` is still performed on the completed `F` and
is never an input to its construction. Changing to an alternative profile is
not an implicit repair.

## 2. Empty

```text
realize_R(KEmpty)
```

returns the empty graph and empty frontiers.

The Empty case introduces no node and no dependency edge.

## 3. Atom

For:

```text
KAtom(p, OccContract(τ))
```

use [Action Occurrence Realization](action-occurrence-realization.md).

The source position annotation is exactly `p`.

## 4. Sequence

For:

```text
KSequence(K1,...,Kn)
```

realize every admitted child.

Take their typed disjoint union.

Let `i_1 < ... < i_k` be exactly the child indices whose realizations have
nonempty frontiers. For each `j < k`, add `ControlDependency` edges:

```text
u -> v
for every u ∈ Exit_{K_i_j} and every v ∈ Entry_{K_i_(j+1)}
```

The attached family is complete bipartite between the two frontiers.

These edges enforce ordered execution of already admitted children.

They carry no semantic carrier unless a separate admitted dependency says so.

A child whose realization has empty frontiers contributes no nodes and is
skipped for attachment. Skipping is an attachment rule only: the child position
is retained for structural identity, source correspondence, and exact residual
reconstruction. In particular an admitted `KEmpty` child does not sever the
control order between the children surrounding it.

The Sequence entry frontier is the first nonempty child entry frontier. The exit
frontier is the last nonempty child exit frontier.

## 5. Parallel

For:

```text
KParallel(K1,...,Kn)
```

realize every branch and take their typed disjoint union.

The Parallel case introduces no dependency edge. In particular it introduces no
inter-branch dependency, whether or not the branches share a locus.

A non-committing structural grouping node may preserve constructor
correspondence.

Entry and exit frontiers are the unions of branch frontiers.

## 6. Ordered Choice

For:

```text
KChoice(p, selected=i, Ki)
```

realize only the selected admitted branch.

Preserve the Choice position and selected index as structural annotation.

The Choice frontiers are those of the selected branch:

```text
Entry(KChoice(p, selected=i, Ki)) = Entry(Ki)
Exit(KChoice(p, selected=i, Ki))  = Exit(Ki)
```

If the selected branch has empty frontiers, so does the Choice, and §4 skips it
for attachment.

Unchosen branches produce no nodes or edges.

The Ordered Choice case introduces no dependency edge beyond those realized
within the selected branch.

## 7. Gate

For:

```text
KGate(p, GateEvalContract(ε), BTxnPlan(b), Kbody)
```

use [Boundary Transaction Realization](boundary-transaction-realization.md).

The body realization is included inside the same atomic Boundary Transaction
footprint according to the admitted plan.

The canonical boundary node supplies the Gate control frontier.

## 8. Structural identities

All source positions, GateKeys, requirement-slot instances, ActionOccurrenceIds,
GateEvaluationIds, and BoundaryTxnPlanIds are preserved exactly.

Only Layer R representation names are freshly allocated.

## 9. Edge derivation

Every dependency edge arises from exactly one admitted source:

```text
Pattern-constructor attachment
one admitted Action Occurrence contract
one admitted Boundary Transaction plan
```

No other dependency source exists in the current grammar.

Carrier, effect, and support are roles within one of these three sources. They
are not sources and do not license an edge on their own.

The prospective supply edge of §9.1 is sourced by one admitted Action
Occurrence contract, the consumer's. It is not a fourth source.

Ordinary support-shaped representations are housed under the Action Occurrence
source by [Action Occurrence Realization](action-occurrence-realization.md) §7. Boundary-local interface,
capability or resource plan, and record-plan support is housed under the
Boundary Transaction source by [Boundary Transaction Realization](boundary-transaction-realization.md) §§3-8.

A later extension introducing a fourth dependency source must declare:

```text
the typed source object
its permitted endpoints and orientation
its realization constructor
its Dep and carriage classifications
its commit-group relation
its interaction with Parallel
```

and must re-establish [Canonical Realization Uniqueness](canonical-realization-uniqueness.md) §2 together with any
constructor-conservativity result depending on source exhaustion.

Describing an edge as support does not admit an extension.

No graph edge is justified by accidental list adjacency, runtime scheduling, or
implementation convenience.

## 9.1 Prospective supply attachment

After every admitted occurrence and constructor attachment is realized, the
canonical realizer adds, for every retained planned claim
`(τ_c, x, τ_p, y)` on `ρ` ([Staged Admission Ledger](staged-admission-ledger.md) §3.1), exactly one edge:

```text
Supply(τ_c, x; τ_p, y, ρ) : PlannedResourceSupply
  tail     the resource-output role of (τ_p, y): the head of its
           PlannedResourceOutput edge (Action Occurrence Realization §5)
  head     the resource-input role of (τ_c, x): the tail of its
           ResourceAvailability edge (Action Occurrence Realization §3)
  origin   ActionContract(τ_c)
  carries  the exact ActionSpec input view of x: ResView_{P_R}(T_x) for the
           required resource type T_x of x (ActionSpec Semantic Contract §4)
```

Both roles are nodes in every valid realization. Each is an endpoint of a
mandatory edge (F-WF2), and neither can be the Action-plan node itself
(F-WF11). A representation that refines a role into several nodes selects the
endpoint by its role key `(τ,y)` or `(τ,x)`.

The edge belongs to neither `RFoot(τ_p)` nor `RFoot(τ_c)`. Each endpoint
stays in its own occurrence footprint and Independent group ([Realization Commit Groups](realization-commit-groups.md)
§4.2). The edge does not replace the producer's
`PlannedResourceOutput` edge or the consumer's `ResourceAvailability` edge. The
complete carriage path is

```text
act_R(τ_p) -> output role -> Supply -> input role -> act_R(τ_c).
```

This attachment introduces no node, no commit group and no order absent from
§4 ([Planned Supply Order Redundancy](planned-supply-order-redundancy.md)). Its interaction with Parallel is
empty: `FutureOutputRef` well-formedness forbids a producer in a sibling
branch.

## 10. Finiteness

The admitted Pattern structure, staged ledger, occurrence contracts, and
Boundary Transaction plans are finite.

Every constructor creates finitely many nodes and edges.

Therefore canonical realization terminates and produces a finite FlowGraph.

## 11. No execution

The canonical realizer does not query new evidence, rematch capabilities, run
private ActionSpec semantics, or commit any semantic effect.

## 12. Structural-identity preservation

Canonical realization preserves exactly the scoped `GateEvaluationRef` carried by each admitted Gate/Boundary contract and every `GateAttestationPlanRef` / `GateAttestationObsIdPlan` pair contained in a boundary transaction's structural-record plan, and every other member of that transaction's prospective identity family `GateProspectiveIds(b)` (Boundary Transaction Envelope §10.4).

Realization does not allocate a replacement episode scope, Gate evaluation identity, Gate-attestation Observation identity, or source provenance. These remain fixed prospective identities/references until the corresponding atomic commit either publishes them or publishes nothing.

---

**Declared prerequisites**

[Action Occurrence Realization](action-occurrence-realization.md) · [Admitted Pattern Structure](admitted-pattern-structure.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Episode Scope](episode-scope.md) · [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Pattern Grammar](pattern-grammar.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Semantic Carriage](typed-semantic-carriage.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Canonical Realization Uniqueness](canonical-realization-uniqueness.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Frozen Episode Structure](frozen-episode-structure.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Realization Soundness](realization-soundness.md) · [Reference Realization Existence](reference-realization-existence.md) · [Runtime Structure Generation Obstruction](runtime-structure-generation-obstruction.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
