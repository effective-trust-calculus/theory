[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Visibility Snapshot Equivalence

## 1. Purpose

Different implementations satisfying the fixed visibility interpretation and
snapshot well-formedness premises may allocate different identifiers, compress
paths differently, store different witness forms, or compute availability in a
different order while representing the same observer-relative semantics.

Visibility equivalence separates those implementation choices from the
profile-relative facts that ETC theorems preserve.

## 2. Evidence-preserving snapshot equivalence

For one lawful visibility interpretation `P`, write:

```text
VS1 ≅_P VS2
```

when there exists one many-sorted support-preserving isomorphism `phi_VS` between the two
Visibility Snapshots satisfying every clause below.

## 3. Fixed and renameable identities

The isomorphism fixes the pre-existing and structurally fixed identities required
by the underlying execution problem.

Fresh identities may be renamed only within their proper sorts, including where
applicable:

```text
fresh ResourceId or revision identities
fresh CapabilityId identities
ObservationId
GateCrossingId
DeliveryId
realization NodeId and EdgeId
implementation-local witness identifiers
```

The permitted renaming must agree with the underlying admission, realization,
and causal execution equivalences.

## 4. View preservation

If view occurrence `v` in `VS1` corresponds to view occurrence `w` in `VS2`,
then:

```text
v ≃_P w.
```

The correspondence preserves:

```text
view family
view class
disclosure metadata
subject and origin roles
locus indexing
episode scope
```

up to the profile's declared semantic equivalence.

## 5. Committed support preservation

The isomorphism preserves the typed committed semantic support:

```text
committed origins and commit-group membership
successful and declared-failure outcome roles
committed carriage items
Successful Gate Crossing references
boundary manifest or transaction-local factors
```

The actual support anchors are preserved by the surrounding realization/trace
correspondence to which `phi_VS` must conform. Let `R_VS` be the restriction of
that surrounding realization/trace comparison witness to its corresponding
committed support anchors. The identity, inverse, and composite restrictions inherit the same typed
correspondence algebra; [Committed Carriage Support](committed-carriage-support.md) supplies the support-frame
transport laws on those restricted arrows. The finite witness explaining a
corresponding anchor is typed by
[Committed Carriage Support](committed-carriage-support.md) and may vary up to:

```text
~=carry[P,R_VS].
```

The profile does not infer `R_VS` from witness similarity.

For a compact anchor, one snapshot may retain a direct compact-factor witness
while another reconstructs a carrier-exact semantic support description of that
same corresponding anchor. This is witness variation, not permission to replace
a compact realized factor by a non-isomorphic ordinary path. Such a change of
actual support-anchor shape would require a separate surrounding realization
representation theorem. Expansion Coherence prevents one compact factor from
denoting two inequivalent carrier-exact support meanings.

## 6. Base preservation

Every Base fact in `VS1` corresponds to one Base fact in `VS2` preserving:

```text
exact source_ref under the underlying typed source correspondence
exact BaseSourceClass
exact base_declaration_ref from the fixed declaration family
equivalent view
corresponding locus
same introduction-schema meaning
corresponding initial or committed origin
finite witness preserving the same introduction-schema meaning
```

For initial sources under one fixed Visibility Seed, the source/declaration
correspondence is identity on the seed/declaration roles. For committed sources,
`source_ref` follows the underlying semantic event correspondence.

The witness encoding need not be identical. The source, source class,
declaration, view/locus meaning, and origin may not be rematched merely because
two Base facts yield the same extensional availability.

## 7. Observation preservation

Produced Observation Artifacts correspond by typed identity or permitted fresh
renaming and preserve:

```text
schema and role
artifact view
payload view
classification
origin
producer locus
assurance class
episode scope
```

up to `≃_P` and the underlying typed origin isomorphism.

## 8. Delivery preservation

Every delivery commitment corresponds to one commitment preserving:

```text
source and receiving views up to ≃_P
source and receiving loci
delivery schema and contract meaning
non-amplifying transform meaning
commit origin
crossing references
support presentation up to ~=carry[P,R_VS]
```

For a historical delivered-subject reference validated under [Visibility Snapshot](visibility-snapshot.md) §§10–11, the corresponding delivery must preserve the exact established subject designation, committed origin, publisher correspondence and immutable source typing under the same underlying typed correspondence. Equal citation spelling or equal view alone is not sufficient. The associated `R_hist` evidence may vary in representation while establishing the corresponding proposition; its encoding is not an additional semantic snapshot coordinate. This is an evidence-preservation condition, not an extra condition on extensional availability equivalence.

The same semantic commitment may therefore retain the direct compact/path anchor
witness in one representation and a reconstructed `~=carry[P,R_VS]`-equivalent support
description in another, while the underlying committed anchor remains fixed by
the surrounding realization comparison.

## 9. Availability preservation

The induced correspondence preserves the least availability relation:

```text
Avail_VS1(v,λ)
  iff
Avail_VS2(w,λ')
```

for corresponding loci and equivalent views.

This clause follows from preservation of Base facts and delivery commitments,
but it is stated explicitly as the principal semantic consequence.

## 10. Extensional visibility equivalence

Write:

```text
VS1 ≈_obs,P VS2
```

when corresponding loci have equal extensional observable slices up to
`≃_P`:

```text
obs_VS1(λ) = obs_VS2(λ').
```

Evidence-preserving equivalence implies extensional visibility equivalence:

```text
VS1 ≅_P VS2
  =>
VS1 ≈_obs,P VS2.
```

The converse need not hold. Two snapshots may expose the same extensional views
while preserving different causal, origin, or delivery evidence.

## 11. Equivalence relation

Typed identity gives reflexivity, inverse support isomorphisms give symmetry,
and composition gives transitivity. For committed carriage support specifically,
the restricted frames `R_VS` use the identity, inverse, and composite arrows
supplied by the surrounding realization/trace correspondences, and the
presentation witnesses use CS-TR-ID, CS-TR-INV, and CS-TR-COMP from
[Committed Carriage Support](committed-carriage-support.md). Compact/direct versus reconstructed
carrier-exact witness presentations additionally use Expansion Coherence and the
explicit expansion/equivalence bridge.

Therefore both:

```text
≅_P
≈_obs,P
```

are equivalence relations on well-formed snapshots, at their respective levels.

## 12. Representation freedom

The following differences are semantically irrelevant when the required
isomorphism exists:

```text
map order
arena layout
allocated versus structural keys
eager versus lazy availability closure
worklist order
cached versus reconstructed indexes
direct versus reconstructed delivery-support witness presentations
one carriage-support presentation witness versus another representation-equivalent presentation witness
serialization details not declared as semantic interfaces
```

## 13. Non-equivalence

Snapshots are not evidence-preserving equivalent when they differ in any
profile-relevant fact, including:

```text
which exact Base source, source class, declaration, or view is Base-available
which observation payload was produced
which recipient received a view
whether a cross-domain delivery has a Successful Gate Crossing factor
whether a receiving view amplifies its source
which committed origin supports an availability fact
which locus owns the resulting observable slice
```

---

**Declared prerequisites**

[Committed Carriage Support](committed-carriage-support.md) · [Local View Availability](local-view-availability.md) · [Observable Slice](observable-slice.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md) · [Typed Delivery](typed-delivery.md) · [Typed FlowGraph Isomorphism](typed-flowgraph-isomorphism.md) · [Visibility Snapshot](visibility-snapshot.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Per-Locus Observable Slice Equivalence](per-locus-observable-slice-equivalence.md) · [Visibility Snapshot Invariance](visibility-snapshot-invariance.md) · [Visibility Snapshot Support-Presentation Invariance](visibility-snapshot-support-presentation-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
