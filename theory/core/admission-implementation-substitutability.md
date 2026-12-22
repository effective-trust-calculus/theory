[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Admission Implementation Substitutability

## 1. Statement

Let `L₁` and `L₂` be ETC-valid admission procedures on the same fixed finite lawful root input `OrdIn(F,K₀)`. **The following equivalence is asserted only in a certified comparison domain:**

```text
L₁(P;F,K₀) ≃_K L₂(P;F,K₀).
```

For a **Parallel-free** Pattern, the aligned-traversal comparison (AV) establishes this conclusion **between two already-lawful procedures**, using ENTRY/ENTRY-PROV, reachable history configurations, HLC/HLC-π, SNE-G-ELIG, ACC eligible-remainder correspondence and all applicable AV source reader-transport premises, including the actual reached assignment feasibility and selected-successor conditions, and Gate post-body formation where applicable. It does not, by itself, establish that the native canonical fold meets issued-name exclusion at multiple reachable Gate positions.

In any other Pattern domain, substitutability is conditional on **each** procedure separately satisfying the same certified Fold Canonicity tier and all of that tier's family/issuance premises. Unrestricted Gate-bearing Parallel substitutability is not certified.

## 2. Proof

> **Proof**
> **Parallel-free comparison.** Apply AV's source-relative aligned-traversal induction directly to the two lawful procedures, maintaining the input identity, the issued-history pairing (including discarded queries), and the selected-branch ledger correspondence, with independently established actual allocation and successor transport at every relevant reached comparison and the applicable Gate formation premises. Typed composition gives equivalence of the complete retained triples, without requiring canonical-fold conformance.
>
> **Other separately certified tiers.** Only if both comparison procedures are proved canonically conformant on this very domain may one form the triangle:
>
> ```text
> L₁(P;F,K₀) ≃_K fold_lift(P;F,K₀)
> L₂(P;F,K₀) ≃_K fold_lift(P;F,K₀).
> ```
>
> Symmetry and transitivity of [Typed Admission Equivalence](typed-admission-equivalence.md) yield the claimed relation. No such triangle is asserted in held tiers. □

## 3. Practical consequence

Within the certified comparison domain, a reference interpreter, optimized kernel, symbolic verifier, and distributed admission service may use different internal methods while remaining mutually substitutable at the Layer K boundary.

They must agree on:

```text
admitted source coverage
actual selected pre-existing capability footprints
resource claims
Gate query and transaction-plan semantics
exact residual
all preserved provenance and abort obligations
```

## 4. Verification qualification

The corollary does not make conformance testing trivial.

An implementation must still prove or validate every ETC-validity clause. Once that proof and the applicable comparison-tier premises are established, no additional independent search for an alternative Layer K semantics is required within that tier.

The corollary says nothing about equivalence of:

```text
internal logs
performance
failure diagnostics
realization strategy
execution scheduling
```

---

**Declared prerequisites**

[Canonical Fold Conformance](canonical-fold-conformance.md) · [Fold Canonicity](fold-canonicity.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
