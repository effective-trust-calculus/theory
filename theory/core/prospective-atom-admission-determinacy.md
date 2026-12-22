[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Prospective Atom Admission Determinacy

## 1. Statement

Let `L` be any [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md). Fix one ordinary Atom `Atom(c)`
whose template contains a `FutureOutputRef`, a complete frame `F`, an incoming
ledger `K₀` and the root baseline `B` of the enclosing call ([Canonical Lifting Fold](canonical-lifting-fold.md)
§1). Then:

```text
L(Atom(c); F, K₀; B)
  ≃_K
fold_lift(Atom(c); F, K₀; B).
```

## 2. Proof

> **Proof**
> **Resolution is a function of the input.** [Pattern Carrier Reference](pattern-carrier-reference.md) §5.1
> computes each `FutureOutputRef` from `Published_F` and `History_F`, which are
> frame data ([Complete Admission Frame](complete-admission-frame.md) §2a.1), from `OutIndex`, also frame
> data, and from a search of `ActionContracts(K₀) \ ActionContracts(B)` that
> succeeds only with exactly one producer. Both procedures therefore compute
> the same tag (`Current`, `Planned` or `Unresolved`) and the same anchor. A
> planned anchor `ρ` was allocated by a producer already in `K₀`, so it is fixed
> data of this Atom's input, not a fresh name of this Atom.
>
> **Unresolved.** Both return the whole Atom as residual with no staged effect
> ([ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) §4).
>
> **No planned binding.** The proposal is an ordinary closed proposal, and
> [Atomic Admission Determinacy](atomic-admission-determinacy.md) applies.
>
> **Prospectively closed proposal.** Its complete modeled input is the closed
> proposal of the other slots together with, for every prospective slot, the
> `Planned` tag, producer role `(p,y)`, anchor `ρ`, type, producer locus, and
> the claim status of `ρ` in `K₀`. Every item is either proposal structure or
> part of the incoming staged reservations and claims. [Admission Determinism](admission-determinism.md)
> §2 lists both as complete modeled input, and its promotion
> clause admits the prospective items explicitly. The prospectively closed
> proposal is therefore a complete local admission proposal within that
> axiom's scope. This is a scope instance, not an amendment of the axiom.
>
> The prospective checks of [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) §4 are Boolean
> functions of those items:
>
> - the prospective locality branch;
> - the slot conditions of [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §5.1;
> - claim exclusivity;
> - the fixed policy's permission.
>
> A prospective slot has no authority-use roles, so it adds no vertex or edge
> to the aggregate eligibility graph of [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md).
> Every other slot, requirement and predicate is evaluated by the
> unchanged ordinary judgment. By [Admission Determinism](admission-determinism.md) both procedures
> reach the same rejection class, or admit with the same aggregate match,
> reservation footprint, evidence uses, resource claims and planned claims. The
> results then differ at most by freshly allocated typed names. Each planned
> claim is determined componentwise by `(ρ, τ_c, x, τ_p, y)`.
>
> Hence the results are typed admission equivalent ([Typed Admission Equivalence](typed-admission-equivalence.md)
> §§5, 7). □

## 3. Boundary

The lemma covers only the prospective binding of [ActionSpec Semantic Contract](actionspec-semantic-contract.md)
§5.1: a Borrow slot with empty structural constraints and empty authority-use
roles, bound to a same-call Fresh producer output. An authority-bearing or
structurally constrained prospective slot would need its own determinacy
argument.

## Research provenance (non-normative)



---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Admission Determinism](admission-determinism.md) · [Atomic Admission Determinacy](atomic-admission-determinacy.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Ordinary Resource Locality](ordinary-resource-locality.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Prospective Fold Canonicity](prospective-fold-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
