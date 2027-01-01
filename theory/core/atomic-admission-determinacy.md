[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Atomic Admission Determinacy

## 1. Statement

Let `L` be any [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md). For one fixed ordinary Atom
`Atom(c)` and fixed `(F,K₀)`:

```text
L(Atom(c);F,K₀)
  ≃_K
fold_lift(Atom(c);F,K₀).
```



For one fixed lawful `OrdIn` or `TxnIn_g` Atom input and two ETC-valid admission procedures satisfying the same source-owned step and binding requirements, the decision, literal residual, typed retained contract and claims agree up to the ordinary identical-input typed admission equivalence. Structural-origin pairing of genuinely new names and their corresponding remaining availability follow from Typed Admission Equivalence §4 and ACC. An isomorphism of different input frames is the separate Fold Fresh-Name Equivariance domain, not an additional assumption of this theorem.
## 2. Proof

> **Proof**
> The Atom's structural contract, local frame, current resource bindings,
> requirement profile, evidence predicates, planned effect shape, and incoming
> claims are fixed.
>
> By grounded ordinary Atom admission, both procedures admit exactly when the
> same [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) judgment succeeds, including the complete source-legal name feasibility and other applicable publication checks on the fixed input. No heterogeneous continuation is used.
>
> If it fails, both return the whole Atom, no admitted occurrence, and unchanged
> ledger.
>
> If it succeeds, [Admission Determinism](admission-determinism.md) fixes the complete aggregate
> capability assignment, reservation footprint, evidence references, planned
> resource and authority incidence, and rejection/success class. Both procedures
> must publish the same occurrence contract and ledger roles. Only freshly
> allocated typed names may differ, and those differences are exactly quotiented
> by [Typed Admission Equivalence](typed-admission-equivalence.md).
>
> Therefore the results are typed admission equivalent. □

**Identical-input allocation scope.** The fixed input includes all applicable allocation rules and the source-legal complete assignment problem, not merely the aggregate capability match. Both lawful procedures must obey the same source feasibility and local semantic selection contract; successful publication uses actual legal assignments, with the distinct newly retained identities paired by origin. This establishes immediate typed result agreement only. It does not show that independently permitted assignments remain interchangeable in a later continuation, nor require the heterogeneous [Canonical Lifting Fold](canonical-lifting-fold.md) §3 comparison theorem for this fixed input.

## 3. Important strengthening

The theorem does not say merely that both procedures return “admitted.” It fixes:

```text
the actual pre-existing capability footprint
the requirement-slot assignment
the resource claims
the planned effect incidence
the exact residual
the abort and success obligations
```

Raw fresh identifier spelling is the only permitted semantic-name variation.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Fold Canonicity](fold-canonicity.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
