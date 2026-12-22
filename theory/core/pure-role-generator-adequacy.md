[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Pure-Role Generator Adequacy

## 1. Statement

For every well-formed completed semantic object `x` whose primary support is
exactly one current generator role `G`, there exists a matching generator
instance for `G` preserving the complete semantic envelope of `x`.

## 2. Proof

Proceed by the unique nonempty coordinate of `Π_primary(x)`.

```text
LS:
  Create Adequacy

LE:
  Consume Adequacy

LC:
  Transform Adequacy

DA:
  Delegate Adequacy

PO:
  Observe Adequacy

DC:
  Gate Adequacy
```

In each case, the completed semantic object itself, together with its pure-role
certificate, is the canonical generator instance.

The cases are disjoint because the primary coordinates are typed summands.

Therefore every pure-role object has a matching generator instance. □

## 3. What the theorem does not prove

It does not prove that a mixed semantic object can be replaced by a sequential or
parallel Pattern of pure instances while preserving:

```text
atomicity
failure behavior
capability reservation and discharge
intermediate resource states
observation timing
Structural Observation multiplicity
```

---

**Declared prerequisites**

[Consume Adequacy](consume-adequacy.md) · [Create Adequacy](create-adequacy.md) · [Delegate Adequacy](delegate-adequacy.md) · [Gate Adequacy](gate-adequacy.md) · [Observe Adequacy](observe-adequacy.md) · [Transform Adequacy](transform-adequacy.md)

**Used as a prerequisite by**

[Closed-Signature Generator Role Exhaustion](closed-signature-generator-role-exhaustion.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Generator Theory Boundary](generator-theory-boundary.md) · [Six-Coordinate Irredundancy](six-coordinate-irredundancy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
