[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Exclusive-Component Closure

## 1. Statement

For every generator role `G` and every finite committed `G`-free semantic trace
`T`:

```text
Π_G(T) = ∅.
```

Equivalently, a finite trace containing no `G` contribution cannot acquire one
merely through composition of other effects.

## 2. Proof

By definition:

```text
Π_G(T)
  = ⊎_{x ∈ Events(T)} Π_G(x).
```

Since `T` is `G`-free, every summand is empty. The finite typed disjoint union of
empty families is empty.

Therefore:

```text
Π_G(T) = ∅.
```

□

## 3. Constructor reading

The result applies regardless of whether the trace arose from Sequence,
Parallel, Ordered Choice, a Gate transaction, or repeated execution. Constructor
semantics can select and order events, but cannot cause an event with empty
`G` coordinate to write that coordinate retroactively.

## 4. Non-identification obligations

The theorem relies on the current typed projection rules:

```text
admission-cost discharge is not DA
Structural Observation is not PO
Gate Attestation is not PO
ordinary Action Occurrence is not DC
control-flow sequencing does not create D_res
version succession has matching LC support
fresh derived output is not LS
retired contributing input is not LE
```

These are definition-level separations, not pairwise empirical guesses.

## 5. Endpoint cancellation

A later inverse-looking event does not erase the earlier coordinate member from
the trace-complete projection.

Therefore endpoint cancellation cannot defeat the lemma.

## 6. Scope

The lemma says nothing about a new seventh coordinate, alternative bases that mix
coordinates, or equivalences allowed to erase primary event history.

---

**Declared prerequisites**

[Aggregate Generator Projection](aggregate-generator-projection.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md)

**Used as a prerequisite by**

[Six-Coordinate Irredundancy](six-coordinate-irredundancy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
