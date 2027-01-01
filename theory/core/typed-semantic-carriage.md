[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Typed Semantic Carriage

## 1. Semantic carriage item

For visibility interpretation `P`, a **semantic carriage item** is a finite typed
reference:

```text
γ : CarriageItem_P
```

with an exact carried semantic view:

```text
view_P(γ) : View_P.
```

The item may additionally name a typed subject, role, origin, slot, or assurance
reference required to interpret the view.

A carriage item is not an untyped fact label.

### 1.1 Realized typing index

In the prospective Layer R context there is **one fixed** interpretation
`P_R`, retained by the Layer R realization frame from admission
(`P_R = P_K`, [Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §5). In §§1–8 of this note,
when speaking of one realized graph `F`, `P` means exactly that `P_R`:

```text
F : FlowGraph[P_R]
Carries_F(e,γ) => γ : CarriageItem_(P_R)
Carries_F(e,γ) => view_(P_R)(γ) : View_(P_R).
```

The type index is retained even when `Carry_F` is empty. An edge kind gives
an upper bound on legal item families, not a carriage obligation. A concrete
item requires its independent exact admission/declaration/Gate license.
No subsequent profile `Q` may change `γ`, its source/receiving locus,
semantic view or meaning in this fixed `Carries_F` relation by retyping it.
A distinct `Q` may validate a later *presentation* of the same fixed semantic
core only when the applicable downstream compatibility obligations hold.
This rule makes no new commitment, availability or cross-profile theorem.

### 1.2 Exact output check versus static input formation

`CarriageChecked(F,P_R,w_F)` is an **output judgment**: for every actual `(e,γ)∈Carries_F`, independently validate its `CarriageItem_(P_R)` and view typing, exact admitted or Gate-source contract, per-kind upper bound, and any required separate nonempty carriage license. It also checks exact mandatory planned descriptors (not actual future payloads). A caller may not use `CarriageChecked` as a precondition to constructing its own `F`. A successful result must establish it; an unsuccessful or untyped candidate is rejected. **Field fidelity.** For an item whose source contract fixes reference fields, the check also compares the item's complete field vector with the retained declaration: for a `LocalDeliverySupportPlan` item, origin `(τ,π,δ)`, source view family, destination schema, transform, recipient policy, required support role and locus must equal those of the retained `LocalDeliveryRef(τ,π,δ)` declaration, and the support role and its edge must carry that same item (F-WF8a, F-WF14). A view is only the item's type-level semantic view; it neither identifies the item nor erases its fields. For a validly admitted result the typing, bound and license clauses hold by Lemma CR-TYPE (Canonical Realization §1), and field fidelity holds because the constructor copies each declaration. `VStatic(P_R,w_K)` is the separate upstream static formation witness and does not establish `CarriageChecked`.

The finite source-owned license matrix and the mandatory-versus-empty-permitted distinction are in [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) §3.5. For empty carriage, the universal check is vacuous **but the profile identity and `RTypingCert` remain mandatory** for pipeline-derived execution. No generic `DeclLicense` predicate may replace the heterogeneous source contracts by an unverified Boolean.

**Gate field fidelity.** The `CarriageChecked` output check compares every Gate support item's transaction, evaluation, declaration, slot, exact closed source, ordered loci, support role, and four typing fields with the retained admitted Gate delivery plan under Boundary Transaction Realization §7.1. Its single support role and factor edge carry that exact item. A correct slot with a corrupted view or step value is rejected. The checker may read the source plan; the eventual `CarrySuppCore` readout may read only the `F`-resident fields.

### 1.3 Ingress of mandatory item views

The views of the mandatory items that canonical realization emits are fixed by
the static signature of the selected profile, not chosen by the realizer:

```text
resource-input item of a slot of type T      view ResView_(P_R)(T)
local-delivery-support item (τ,π,δ)          view ItemView_(P_R)(LocalDeliverySupport,
                                               destschema_a(π,δ), classification of π)
Boundary Transaction item of key k           view ItemView_(P_R)(k)
```

([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §2.2; Canonical Realization §1.)
Each item has exactly one view. Identities and declaration contents that the
item preserves, such as `(τ,π,δ)`, the source view family, the transform and the
destination schema of a local delivery, are its reference fields under §1, not
its view. Admission checks that each such view is defined (`RTypeOK`, Canonical Lifting
Fold §3.1). The empty-permitted kinds carry no item in current Core.

**Ingress of reference fields.** A Gate support item's source typing identity, source and receiving view values, and declared steps are reference fields, not its `ItemView` descriptor and not new presentation or carriage permissions.

## 2. Profile-relative carriage vocabulary

A lawful profile may provide carriage items concerning, for example:

```text
resource identity, lifecycle, content, or lineage
capability identity, scope, or provenance
Observation Artifacts
version or derivation facts
boundary manifest items
bounded boundary records
attestations
declared facts or control facts
```

This is not one universal closed Rust sum.

Every supported item must identify an exact view family and view meaning under
`P`.

## 3. Carries relation

For FlowGraph edge `e` and carriage item `γ`, write:

```text
Carries_F(e,γ)
```

when the realized semantic relation represented by `e` is permitted to carry
exactly `γ` from its tail-side role to its head-side role if the relevant commit
support succeeds.

An edge may carry finitely many typed items.

Define:

```text
Carry_F(e) = { γ | Carries_F(e,γ) }.
```

## 4. Planned carriage

A FlowGraph precedes execution.

Therefore:

```text
Carries_F(e,γ)
```

means:

```text
e is a declared possible carriage step for γ in the realized plan
```

not:

```text
γ has committed
γ has been delivered
view_P(γ) is available to either endpoint locus
```

## 5. Information-active edge

An edge is information-active exactly when:

```text
Carry_F(e) ≠ ∅.
```

Thus:

```text
E_info = { e | exists γ . Carries_F(e,γ) }.
```

This replaces any untyped claim that every directed or causal edge is an
information channel.

## 6. Carriage and dependency

Every information-active edge is a semantic dependency:

```text
E_info ⊆ E_dep.
```

The converse is false. Commit ordering, support, or control readiness may
constrain execution without carrying a semantic view.

## 7. Commit boundary

This note owns planned typed carriage only.

It does not decide whether a planned carriage role actually committed. The
committed support interface is owned by [Committed Carriage Support](committed-carriage-support.md), which
combines the prospective `Carries_F` structure here with finite typed commit
evidence supplied by a downstream semantic handoff.

Thus:

```text
Carries_F(e,gamma)
```

is necessary planned support for later committed carriage, but is not itself a
commit fact.

## 8. Carrier-exact planned path

A finite directed path:

```text
e1, ..., en
```

is **carrier-exact** from source view `v0` to receiving view `vn` when there is a
finite view sequence:

```text
v0, v1, ..., vn
```

and carriage items `gamma1, ..., gamman` such that every step:

```text
Carries_F(ej,gammaj)
```

carries the declared step view and any change from `v(j-1)` to `vj` is justified
by one explicit profile transformation compatible with that edge or the
prospective delivery schema.

Carrier-exactness is prospective. A carrier-exact planned path may later be
named by a `PathSupportRef_F` and receive semantic commit grounding under
[Committed Carriage Support](committed-carriage-support.md).

Bare reachability in `F_info` is not carrier-exact reachability.

## 9. Carriage is not delivery

A committed path support anchor may later admit profile-relative finite support
presentations and be cited by a delivery commitment. The prospective path
described here does not itself create either a commit or a delivery.

A valid delivery additionally requires:

```text
a declared delivery or transfer contract
source and destination loci
recipient and classification compatibility
an exact receiving view
a committed Gate factor for every cross-domain segment
```

## 10. Carriage is not visibility

Neither planned carriage nor a later committed support anchor implies:

```text
every observer sees the edge
every endpoint locus receives the carried view
private content becomes public
the semantic trace event is an Observation Artifact
```

Observer-relative availability is derived only by [Local View Availability](local-view-availability.md).

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Capability Token](capability-token.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Canonical Realization](canonical-realization.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Committed Carriage Support](committed-carriage-support.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [FlowGraph](flowgraph.md) · [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [Gate-Mediated Path Factorization](gate-mediated-path-factorization.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Pattern Substitution Interface](pattern-substitution-interface.md) · [Realization Footprint](realization-footprint.md) · [Realization Soundness](realization-soundness.md) · [Reference Realization Existence](reference-realization-existence.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Typed Delivery](typed-delivery.md) · [Visibility Snapshot](visibility-snapshot.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
