[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Consume Adequacy

## 1. Statement

Every well-formed completed ordinary Action Occurrence `τ` pure for `LE` is a
finite Consume generator instance preserving its complete occurrence envelope.

## 2. Consequences of purity

Purity gives:

```text
LE_τ ≠ ∅
LS_τ = LC_τ = DA_τ = PO_τ = DC_τ = ∅.
```

No committed output can exist: every output would either be ancestorless and add
`LS`, or have a predecessor and add `LC`.

No input may Advance because every Advance requires a same-identity derivation
incidence.

Every retired input has no successor and belongs to `LE`. Borrowed inputs may be
present only as neutral declared participants.

## 3. Direct witness

Use the completed occurrence envelope itself as the Consume instance, preserving:

```text
all input identities
Retire and Borrow dispositions
authority assignment
locus
private deterministic semantics
failure boundary
structural and provenance records
```

No resource output or derivation is invented.

## 4. Proof

The occurrence is finite, well formed, and has primary support exactly
`{Consume}`. The role certificate names its existing `LE` family while retaining
the full occurrence contract. Therefore it is the required Consume generator
instance. □

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Primary Effect Projection](primary-effect-projection.md)

**Used as a prerequisite by**

[Pure-Role Generator Adequacy](pure-role-generator-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
