[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Create Adequacy

## 1. Statement

Every well-formed completed ordinary Action Occurrence `τ` pure for `LS` is a
finite Create generator instance preserving its complete occurrence envelope.

## 2. Consequences of purity

Purity gives:

```text
LS_τ ≠ ∅
LE_τ = LC_τ = DA_τ = PO_τ = DC_τ = ∅.
```

Since `LC_τ = ∅`, every output has no `D_res` predecessor and every input has no
derivational successor.

Since `LE_τ = ∅`, no input may be retired. Since a lawful Advance requires a
same-identity `D_res` incidence, no input may Advance.

Thus every resource input, if any, is Borrowed, and every committed output is an
ancestorless output occurrence.

## 3. Direct witness

Use the completed occurrence envelope itself as the Create instance.

Retain:

```text
ActionOccurrenceId
source position and locus
input bindings and Borrow dispositions
output identities and contents
aggregate authority match
private deterministic semantics
failure boundary and structural records
```

The role certificate records exactly `LS_τ`.

## 4. No hidden Transform

An output whose content semantically derives from a bound resource input must
carry the declared `D_res` incidence. Such an output would belong to `LC`, so it
is outside the pure Create premise.

## 5. Proof

The primary support of the completed occurrence is exactly `{Create}`. Its full
contract is already well formed and finite. Attaching the Create role certificate
changes no effect or boundary fact. Therefore the occurrence itself is the
matching Create generator instance. □

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Primary Effect Projection](primary-effect-projection.md)

**Used as a prerequisite by**

[Pure-Role Generator Adequacy](pure-role-generator-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
