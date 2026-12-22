[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Gate Adequacy

## 1. Statement

Every [Successful Gate Crossing](successful-gate-crossing.md) `χ` is a finite Gate generator instance for
its `DC` contribution.

## 2. Crossing-object purity

By Primary Effect Projection:

```text
Π_primary(χ)
  = (∅, ∅, ∅, ∅, ∅, {Disc(χ)}).
```

The crossing object therefore has support exactly `{Gate}`.

## 3. Direct witness

Use the Successful Gate Crossing object itself as the Gate instance, retaining:

```text
GateCrossingId
BoundaryTxnPlanId
GateKey and exact GateEvaluationRef
presenting and receiving loci
ObligationId and bounded verdict reference
snapshot reference
exact committed transfer manifest
bounded provenance fields
```

## 4. Transaction separation

The containing Boundary Transaction may also commit resource, authority, and
projection effects.

Those effects are separate objects with `LS`, `LE`, `LC`, `DA`, or `PO`
coordinates. They do not make the crossing object mixed.

## 5. Failed evaluations

A refused, rejected, unknown, or aborted Gate evaluation creates no Successful
Gate Crossing and therefore no Gate generator instance.

## 6. Proof

A Successful Gate Crossing is finite, committed, and has the unique nonempty
coordinate `DC = {Disc(χ)}`. The crossing object already retains the complete
boundary identity and manifest contract. It is therefore the direct Gate
generator instance. □

---

**Declared prerequisites**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Gate Schema](gate-schema.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Primary Effect Projection](primary-effect-projection.md) · [Successful Gate Crossing](successful-gate-crossing.md)

**Used as a prerequisite by**

[Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Pure-Role Generator Adequacy](pure-role-generator-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
