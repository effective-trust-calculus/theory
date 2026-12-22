[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Visibility Snapshot Support-Presentation Invariance

## 1. Statement

Fix one lawful visibility profile `P`.

Let:

```text
H_1 = (F_1,A_1)
H_2 = (F_2,A_2)
```

be committed carriage handoffs satisfying [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md).
Let `R` be one carriage-support representation frame supplied by the surrounding
realization/execution representation theory and satisfying the hypotheses of
[Committed Carriage Support](committed-carriage-support.md), with a bijective correspondence on
the committed support anchors used by the two snapshots.

Let:

```text
W_1(a_1) : CarrySuppPres_P(F_1,a_1)
W_2(a_2) : CarrySuppPres_P(F_2,a_2)
```

be finite support-presentation assignments. For every matched anchor arrow:

```text
r : (F_1,a_1) -> (F_2,a_2)
```

assume the selected presentations are related by the transport of
[Committed Carriage Support](committed-carriage-support.md):

```text
W_1(a_1) ~=carry[P,R] W_2(a_2).
```

Let `K_1` and `K_2` be the remaining committed visibility-handoff data. Supply the fixed or exactly corresponding `VisSeed_i` and `D_vis_i`, and `R_hist_i` under [Visibility Snapshot](visibility-snapshot.md) §§10–11 (empty where unused). Each construction must meet its applicable source-formation and reference-validation conditions. For every corresponding historical delivered-subject citation, the supplied evidence establishes the corresponding exact historical subject, origin, publisher and immutable source typing under the same typed correspondence; no particular evidence encoding is fixed. Assume
that every non-support clause required by [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md) is
already satisfied by the surrounding typed correspondence, and that corresponding
DeliveryCommitments preserve their semantic delivery records while using the
matched support presentations for their corresponding committed anchors.

Then:

```text
BuildVisibility_P(VisSeed_1,D_vis_1,H_1,K_1;W_1,R_hist_1)
  ≅_P
BuildVisibility_P(VisSeed_2,D_vis_2,H_2,K_2;W_2,R_hist_2).
```

The profile does not manufacture `R`; the theorem consumes a representation
frame already licensed by the surrounding semantic comparison.

## 2. Committed carriage projection

For every matched anchor arrow in `R`, the frame preserves:

```text
support-anchor kind and realized incidence up to the permitted typed
  realization correspondence;
CarrySuppCore(F_1,a_1) as the same semantic support core as
  CarrySuppCore(F_2,a_2);
the complete protected support-kind payload.
```

Therefore the committed-information projections:

```text
X_i = union { Inc_Fi(a) | a in A_i }
```

correspond under the already-supplied realization representation.

A compact support anchor is not replaced by a hidden ordinary path merely because
one presentation uses a carrier-exact semantic description. Any change of actual
support-anchor shape must already be licensed by `R`; presentation similarity
alone cannot create it.

## 3. Delivery support

For every matched DeliveryCommitment pair, all semantic delivery fields are
preserved by hypothesis. Their selected finite carriage-support presentation witnesses satisfy:

```text
support_ref_P,VS1(d_1)
  ~=carry[P,R]
support_ref_P,VS2(d_2).
```

The transport preserves the fixed support core and every protected support-kind
payload. If a compact presentation admits more than one carrier-exact semantic
description, Expansion Coherence guarantees that those descriptions remain
compatible with the same support core.

Thus support-witness representation cannot alter which committed support the
delivery cites. The independently supplied historical reference propositions, where required, correspond by the non-support input hypothesis, not by support-witness similarity. No new historical origin is inferred from a presentation transport.

## 4. Base and observation components

Base facts and produced Observation Artifacts are governed by the assumed
non-support snapshot correspondence. Replacing a carriage-support presentation
creates no new Base source, Observation Artifact, delivery record, or committed
support anchor.

## 5. Availability

By [Local View Availability](local-view-availability.md), the least availability relation depends on:

```text
Base facts;
DeliveryCommitments and their source/receiving views and loci;
delivery transforms satisfying `DeliveryTransform_P`;
source availability.
```

A support-presentation transport preserves the semantic support core of the
corresponding DeliveryCommitment and changes none of those availability-rule
premises. Therefore the same Delivery rules apply along corresponding finite
availability witnesses, and the least availability relations correspond up to
`≃_P`.

## 6. Boundary and protected support meaning

The theorem does not restate downstream support-kind semantics. It uses the
generic S10 requirement that `~=carry[P,R]` preserve the complete
`CarrySuppCore`, including the protected payload supplied by each support kind.
Consequently presentation replacement cannot erase or invent any protected
boundary, origin, locus, transformation, or other support-kind fact already
present in that core.

## 7. Conclusion

The support-specific clauses of evidence-preserving Visibility Snapshot
equivalence hold, while every non-support clause holds by hypothesis. Therefore:

```text
VS_1 ≅_P VS_2.
```

The extensional observable slices are consequently equal up to `≃_P`.

## 8. Scope

This theorem proves naturality of Visibility Snapshot construction under a
carriage-support representation frame satisfying the theorem's stated premises.

It does not:

```text
infer a representation frame from presentation similarity;
assert that arbitrary compact and expanded FlowGraphs are realization-isomorphic;
materialize a carrier-exact path absent from the realized graph;
compare different visibility profiles;
settle the cross-pattern disclosure-support relation of S9.
```

For one literally fixed handoff and anchor family with fixed non-support inputs and corresponding validated historical evidence, take `R` to be the identity
frame; the theorem then reduces to pure carriage-support-presentation witness replacement.

---

**Declared prerequisites**

[Committed Carriage Support](committed-carriage-support.md) · [Local View Availability](local-view-availability.md) · [Typed Delivery](typed-delivery.md) · [Visibility Snapshot](visibility-snapshot.md) · [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md)

**Used as a prerequisite by**

[Visibility Snapshot Invariance](visibility-snapshot-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
