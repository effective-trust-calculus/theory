[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Primary Effect Projection

## 1. Purpose

One completed semantic occurrence or boundary transaction may contribute several
distinct primary effects.

The correct question is not:

```text
Which single generator is this object?
```

but:

```text
Which finite primary contribution families committed?
```

This definition classifies committed effects without yet claiming ontology
closure, generator adequacy, executable decomposition, or basis uniqueness.

## 2. Ordinary Action Occurrence domain

Let `τ` be a successfully completed ordinary [Action Occurrence](action-occurrence.md).

Its committed effect envelope supplies:

```text
I_τ
  bound input occurrence family

O_τ
  successfully committed output occurrence family

disp_τ
  input disposition map

D_τ
  committed event-labelled resource derivation

AuthPrimary_τ
  committed primary capability-state mutations

ProjPrimary_τ
  committed classified projection artifacts
```

Planned but uncommitted effects are absent from this projection.

## 3. Local predecessor and successor sets

For output `o ∈ O_τ`:

```text
Pred_τ(o)
  = { i ∈ I_τ | (i,τ,o) ∈ D_res }
```

For input `i ∈ I_τ`:

```text
Succ_τ(i)
  = { o ∈ O_τ | (i,τ,o) ∈ D_res }
```

These sets encode action-local derivational incidence, not ownership, authority,
private content, or minimal causal sufficiency.

## 4. Ordinary primary projection

Define:

```text
Π_primary(τ)
  = (
      LS_τ,
      LE_τ,
      LC_τ,
      DA_τ,
      PO_τ,
      ∅
    )
```

Each coordinate is a finite typed family preserving multiplicity and occurrence
identity.

## 5. LinStart coordinate

```text
LS_τ
  = { o ∈ O_τ | Pred_τ(o) = ∅ }
```

Fresh identity alone does not imply membership in `LS_τ`.

## 6. LinEnd coordinate

```text
LE_τ
  = { i ∈ I_τ |
      disp_τ(i) = Retire
      and
      Succ_τ(i) = ∅
    }
```

Retirement alone does not imply membership in `LE_τ`.

## 7. LinCont coordinate

```text
LC_τ = D_τ
```

Each event-labelled incidence is one derivational-continuity contribution.

For a same-identity Advance, the committed pair ordinarily carries both:

```text
V:
  version succession

D_res:
  semantic derivation
```

## 8. Primary authority coordinate

```text
DA_τ = AuthPrimary_τ
```

This family includes only committed primary capability-state changes. For an ordinary Action occurrence, current Core `DA` is an output-producing local authority transformation: every ordinary `AuthMut` contribution is anchored by one fresh output capability created under its Authority-Conservation envelope, including attenuation or provenance-preserving derivation shapes. The source token's terminal disposition belongs to that same transformation envelope and is not a second primary contribution.

Bare spend/retirement with no created output capability is not ordinary `DA`; ordinary reservation and admission-cost discharge already own that authority disposition. Cross-locus capability relocation is not an ordinary Action mutation. It is transaction-native `CapabilityPlan_b` structure and, when a Boundary Transaction commits, appears in `DA^boundary_b` together with the corresponding `DC` crossing fact.

It excludes reservation, admission-cost discharge, every noncommit or declared-failure release of a reservation, evidence use, and provenance recording without capability change.

## 9. Classified projection coordinate

```text
PO_τ = ProjPrimary_τ
```

This family contains only explicitly committed classified projection artifacts.

It excludes automatic structural records, resource derivation records,
capability provenance records, identifiers, implementation logs, diagnostics,
and bounded Gate records by default.

## 10. Ordinary boundary coordinate

For every ordinary Action Occurrence:

```text
DC_τ = ∅
```

An ActionSpec cannot manufacture a boundary crossing inside an ordinary Atom.

## 11. Successful Gate Crossing projection

For a [Successful Gate Crossing](successful-gate-crossing.md) `χ`:

```text
Π_primary(χ)
  = (
      ∅,
      ∅,
      ∅,
      ∅,
      ∅,
      {Disc(χ)}
    )
```

where `Disc(χ)` includes the typed boundary endpoints and committed transfer
manifest.

The crossing object itself contributes `DC` only.

Any capability mutation, classified projection creation, or local resource
effect committed in the same transaction belongs to its separately typed effect
object.

## 12. Boundary Transaction Envelope projection

Let admitted [Boundary Transaction Envelope](boundary-transaction-envelope.md) plan:

```text
BTxnPlan(b)
```

commit atomically and publish:

```text
χ : GateCrossingId.
```

Define:

```text
CompletedLocal_b
  = the completed occurrence family corresponding exactly to
    LocalOccurrencePlanSet_b.
```

Atomic commitment implies that every required member of the planned family
completes together or none does.

The committed transaction projection is:

```text
Π_primary(BTxnCommit(b,χ))
  =
Π_primary(χ)
  ⊎
⊎_{τ ∈ CompletedLocal_b} Π_primary(τ)
  ⊎
(
  ∅,
  ∅,
  ∅,
  DA^boundary_b,
  ∅,
  ∅
)
```

where:

```text
DA^boundary_b
  contains direct capability relocation, attenuation, or derivation committed
  by CapabilityPlan_b outside ordinary Action Occurrences.
```

For each statically formed direct output-producing entry `e` and every
`i ∈ Index(Out_e)`, the **output-position contribution** of
`DA^boundary_b` is indexed by `(s_e,CapOutputEntryKind(e),i)`. It is
exactly the published contribution of
`BoundaryDARoleKey(b,s_e,CapOutputEntryKind(e),i)` (Commit Contract Event Schema §3.0). Its new token uses the unique
`CapOut^plan_b(s_e,CapOutputEntryKind(e),i)` `CapId` claim value and the
K-fixed output record plus exact source/disposition witness. Relocate
contributes its identity-preserving owner-change effect without an output
position or fresh-name claim. Source-retirement-only dispositions remain
part of the complete planned authority effect and mint no output role.
There is no second boundary DA publisher for an output position and no
independent semantic commit for a disposition.

There is no separate `PO^boundary_b` family in the current envelope.
[Boundary Transaction Envelope](boundary-transaction-envelope.md) §4.1 establishes exhaustiveness of the
successful semantic-effect channels and provides no direct boundary-level
projection-creation component.
Every classified projection artifact created by the transaction is therefore
declared by an enclosed Action Occurrence and is already counted in the
`CompletedLocal_b` summand. `GateDeliveryPlanSet_b` closes statically declared
Deliver slots against already-declared exact sources and may later support
committed informational delivery; it creates no source artifact and contributes
no `PO` merely by carrying or delivering that source.

A future Gate-contract extension may add a direct boundary projection-creation
channel. If it does, this definition must be revised explicitly; the current
formula may not silently treat availability, delivery, a verdict, or a structural
record as projection creation.

Before commit, `b` and its prospective crossing-name claim have no primary
projection. A non-committing envelope produces no `χ`, no `Disc`, and no payload
contribution.

## 13. Cross-boundary relocation

Relocation of an existing resource occurrence or delivery of an existing
artifact across the boundary is represented inside the typed `Disc(χ)` manifest.

It does not invent an ordinary local `D_res` incidence across loci.

If a local lifecycle, derivation, or projection-creation effect also occurs, that
effect appears in `LS`, `LE`, `LC`, or `PO` through its own declared object. Under
the current Boundary Transaction Envelope, projection creation is always of this
local-occurrence form.

Capability relocation changes the primary authority state and therefore appears
both:

```text
inside the Disc transfer manifest as a boundary carrier movement
and
inside DA as a capability-state mutation
```

These are distinct typed facts, not accidental double counting.

## 14. Mixed and pure objects

A semantic object is **mixed** when more than one coordinate is nonempty.

An ordinary Action Occurrence is **projection-pure** for coordinate `C` when
exactly that coordinate is nonempty.

A successful Gate Crossing is pure `DC` at the crossing-object level.

A committed Boundary Transaction is ordinarily mixed because it may include Gate,
authority, resource, and projection effects.

Mixedness does not imply executable decomposability into a sequence of pure
micro-occurrences.

## 15. Multiplicity

Coordinates are finite families, not Booleans.

One transaction may contain:

```text
several ancestorless outputs
several terminal inputs
many derivation incidences
several authority mutations
several projection artifacts
one or more separately identified Gate crossings where a later compound form permits
```

The present envelope definition contains exactly one crossing `χ`.

## 16. Trace-sensitive meaning

The projection records committed contribution events, not merely endpoint
subtraction.

A resource created and later retired still contributed `LS` and `LE` events. A
capability relocated and later returned still contributed `DA` events. A carrier
crossing and later returning still contributes two distinct `Disc` events.

## 17. Auxiliary-effect obligation

If a committed object contains an auxiliary record with an independent primary
semantic postcondition not represented above, then one of the following is true:

```text
the contract was not well-formed;
the primary-effect signature must be extended;
the item was incorrectly classified as auxiliary.
```

This definition does not silently force a new effect into an existing coordinate.

## 18. Generator-theory boundary

Later generator theory may associate:

```text
LS -> Create
LE -> Consume
LC -> Transform
DA -> Delegate
PO -> Observe
DC -> Gate
```

That association is not needed to define `Π_primary`.

Classification, adequacy, exhaustion, forcing, minimality, and basis uniqueness
remain distinct claims.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Authority Conservation](authority-conservation.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Linear Use Discipline](linear-use-discipline.md) · [Successful Gate Crossing](successful-gate-crossing.md)

**Used as a prerequisite by**

[Action Occurrence Realization](action-occurrence-realization.md) · [Aggregate Generator Projection](aggregate-generator-projection.md) · [Classified Projection Observation](classified-projection-observation.md) · [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Closed-Signature Generator Role Exhaustion](closed-signature-generator-role-exhaustion.md) · [Consume Adequacy](consume-adequacy.md) · [Create Adequacy](create-adequacy.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Delegate Adequacy](delegate-adequacy.md) · [Gate Adequacy](gate-adequacy.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Lineage Contribution Exhaustion](lineage-contribution-exhaustion.md) · [Observe Adequacy](observe-adequacy.md) · [Pattern Substitution Interface](pattern-substitution-interface.md) · [Primary Declaration Lifecycle](primary-declaration-lifecycle.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Routing Reification](routing-reification.md) · [Semantic Commit Step](semantic-commit-step.md) · [Transform Adequacy](transform-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
