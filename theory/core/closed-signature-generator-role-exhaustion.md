[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Closed-Signature Generator Role Exhaustion

## 1. Statement

Assume the [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md).

Then every elementary committed primary contribution in ETC Core has exactly one
generator role among:

```text
Create
Consume
Transform
Delegate
Observe
Gate.
```

Every pure-role completed object has a matching generator instance.

## 2. Resource contribution case

By [Lineage Contribution Exhaustion](lineage-contribution-exhaustion.md), every elementary resource-lineage
contribution belongs to:

```text
LS ⊎ LE ⊎ LC,
```

and therefore has Create, Consume, or Transform role.

## 3. Non-lineage cases

By the closed primary signature, every other elementary primary contribution is
one of:

```text
DA:
  Delegate role

PO:
  Observe role

DC:
  Gate role.
```

No seventh primary summand is admitted inside the declared ETC Core scope.

## 4. Typed uniqueness

The six families form a typed disjoint sum. A capability relocation appearing in
both a `Disc` manifest and `DA` yields two related typed contributions:

```text
the boundary crossing fact
and
the capability-state mutation fact.
```

It is not one elementary fact assigned two roles.

## 5. Pure-object adequacy

When a completed object has support containing exactly one role, [Pure-Role Generator Adequacy](pure-role-generator-adequacy.md) supplies the matching generator instance.

## 6. Mixed objects

For mixed object `x`:

```text
Π_primary(x)
```

is a finite multiplicity-preserving role signature. The theorem classifies every
primary contribution.

It does not construct a replacement micro-Pattern of pure generator instances.

## 7. Proof

Closure limits primary contributions to the six typed coordinates. Lineage
Contribution Exhaustion supplies the complete resource-coordinate partition.
The remaining three coordinates are already typed by their primary carrier
contracts. Typed disjointness gives unique role classification. Pure-role
adequacy supplies instance-level witnesses in the singleton-support case. □

## 8. Relativity

The theorem is relative to the declared closed signature. [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) proves that this relativity cannot be silently
removed.

---

**Declared prerequisites**

[Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Lineage Contribution Exhaustion](lineage-contribution-exhaustion.md) · [Primary Effect Projection](primary-effect-projection.md) · [Pure-Role Generator Adequacy](pure-role-generator-adequacy.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md)

**Used as a prerequisite by**

[Generator Theory Boundary](generator-theory-boundary.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
