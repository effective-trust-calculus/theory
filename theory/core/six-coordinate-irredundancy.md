[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Six-Coordinate Irredundancy

## 1. Nondegeneracy premise

A model is **coordinate-nondegenerate** when, for every current generator role
`G`, it admits at least one valid completed pure `G` instance with:

```text
Π_G(x_G) ≠ ∅.
```

This is a model-existence premise. The signature definition alone does not force
every model to exercise every coordinate.

## 2. Equivalence boundary

Let comparison use trace equivalence that preserves each primary coordinate up to
typed isomorphism.

Such equivalence may abstract implementation packaging but may not erase or rename
one primary coordinate as another.

## 3. Statement

In every coordinate-nondegenerate model, no five of the current six generator
roles can express the omitted sixth while preserving trace-complete primary
projection.

Thus the six-coordinate signature is irredundant relative to the declared
coordinate semantics.

## 4. Proof

Fix role `G` and its nonempty pure witness `x_G`.

Assume a finite trace `T` using no `G` contribution is equivalent to `x_G` under
a coordinate-preserving trace equivalence.

By [Exclusive-Component Closure](exclusive-component-closure.md):

```text
Π_G(T) = ∅.
```

But:

```text
Π_G(x_G) ≠ ∅.
```

Coordinate preservation therefore forbids `T` from being equivalent to `x_G`, a
contradiction.

Since `G` was arbitrary, no coordinate is removable. □

## 5. Precise strength

The theorem proves:

```text
coordinate irredundancy.
```

It does not prove:

```text
ontology closure from roots
uniqueness of the six as an algebraic basis
impossibility of an alternative basis whose primitives mix coordinates
minimal instruction count
executable decomposition of mixed occurrences
```

---

**Declared prerequisites**

[Aggregate Generator Projection](aggregate-generator-projection.md) · [Exclusive-Component Closure](exclusive-component-closure.md) · [Pure-Role Generator Adequacy](pure-role-generator-adequacy.md)

**Used as a prerequisite by**

[Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Generator Theory Boundary](generator-theory-boundary.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
