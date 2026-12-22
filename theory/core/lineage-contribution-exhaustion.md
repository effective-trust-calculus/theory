[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Lineage Contribution Exhaustion

## 1. Statement

Let `τ` be a completed well-formed ordinary Action Occurrence.

Every elementary primary resource-lineage contribution of `τ` belongs to exactly
one typed summand:

```text
LS_τ ⊎ LE_τ ⊎ LC_τ.
```

No fourth elementary lineage contribution is required by the current resource
occurrence, disposition, and derivation semantics.

## 2. Output partition

For every committed output occurrence `o ∈ O_τ`, exactly one of:

```text
Pred_τ(o) = ∅
Pred_τ(o) ≠ ∅
```

holds.

If empty, `o ∈ LS_τ`.

If nonempty, every pair `(i,τ,o)` with `i ∈ Pred_τ(o)` belongs to
`LC_τ = D_τ`.

Thus every output is ancestorless or participates in at least one derivational
continuation incidence.

## 3. Retired-input partition

For every input `i` with:

```text
disp_τ(i) = Retire,
```

exactly one of:

```text
Succ_τ(i) = ∅
Succ_τ(i) ≠ ∅
```

holds.

If empty, `i ∈ LE_τ`.

If nonempty, each `(i,τ,o)` belongs to `LC_τ`.

## 4. Advanced inputs

Every lawful Advance has one exact same-identity next occurrence and matching
same-identity `D_res` incidence.

Therefore its lineage contribution belongs to `LC`. The accompanying `V` fact is
not a fourth generator coordinate.

## 5. Borrowed inputs

A borrowed input with a derivational successor participates in `LC`.

A borrowed input without a derivational successor changes no resource-lineage
carrier and contributes no lineage coordinate.

## 6. Typed disjointness

The summands have different element types:

```text
LS:
  output occurrences

LE:
  retired input occurrences

LC:
  labelled input-output incidences
```

One Action Occurrence may have nonempty members in all three families. One typed
elementary contribution belongs to only one family.

## 7. Proof

The empty/nonempty predecessor partition exhausts outputs. The empty/nonempty
successor partition exhausts retired inputs. Every derivation incidence is `LC`
by definition. Advance coherence places every version succession inside a
matching `LC` incidence. Borrowed noncontributing inputs mutate no lineage
carrier.

Hence the typed lineage contribution family is exhausted by:

```text
LS ⊎ LE ⊎ LC.
```

□

## 8. Scope

The lemma does not prove that every whole occurrence is pure, that a mixed
occurrence can be executed as separate generator micro-occurrences, or that no
new non-resource carrier can be added to ETC.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Primary Effect Projection](primary-effect-projection.md)

**Used as a prerequisite by**

[Closed-Signature Generator Role Exhaustion](closed-signature-generator-role-exhaustion.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Routing Reification](routing-reification.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
