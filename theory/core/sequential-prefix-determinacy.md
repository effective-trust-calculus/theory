[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Sequential Prefix Determinacy

## 1. Statement

Assume an ETC-valid procedure `L` is typed admission equivalent to the canonical
fold on every strict child of:

```text
Sequence(P₁,...,Pₙ).
```

Assume also that the heterogeneous comparisons invoked by the proof satisfy the applicable [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) §2 premises at each actually reached strict-child input, including actual retained successor compatibility when another child is visited. The child-agreement assumption applies to the child's own lawful input, not merely the root ledger.

Then `L` and the canonical fold:

```text
admit the same exact left prefix;
retain equivalent staged ledgers after every admitted child;
stop at the same first nonempty residual;
preserve the same unvisited suffix verbatim.
```

Hence they return typed admission equivalent Sequence results.

## 2. Proof

> **Proof**
> Sequence discipline forces both procedures to begin with `P₁` and forbids
> inspection of `Pᵢ₊₁` until `Pᵢ` fully admits.
>
> By the induction hypothesis, the two results for `P₁` are equivalent. If its
> residual is nonempty, both procedures must stop and exact residual semantics
> fixes the same residual Sequence.
>
> If `P₁` fully admits, its two results are related by an input-extending
> typed isomorphism. The induction hypothesis compares `L` and the fold at
> `L`'s own continuation ledger; [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) transports
> the canonical continuation across that isomorphism; typed composition in
> [Typed Admission Equivalence](typed-admission-equivalence.md) closes the child step. Repeat finitely.
>
> Let `j` be the least child index with nonempty residual, if one exists. Both
> procedures reach the same `j`, retain equivalent results through `Pⱼ`, and
> return:
>
> ```text
> Sequence(Rⱼ,Pⱼ₊₁,...,Pₙ)
> ```
>
> with the suffix unvisited. If no such `j` exists, both fully admit the same
> child family.
>
> Therefore the complete Sequence results are typed admission equivalent. □



**S29 staged continuation.** For each completely admitted visited child, extend the currently established-name isomorphism by the child's newly retained identities, paired by exact structural origin. The next child's comparison uses the newly related staged ledgers, not a permanently frozen map of unused supply names. ACC preserves eligible remaining capacities, while all ledger, linearity, policy and source constraints continue to transport. Where Gate evaluations issue, source-owned non-reuse excludes previous issues including discarded probes; ordinary retained comparison does not reconstruct their issue history.
## 3. Seriality claimed here

The seriality is admission seriality:

```text
later child admission depends on the prefix ledger
```

It is not a claim that the fold executes earlier planned effects or makes their
outputs live. Ordinary planned-output dependence remains outside the foundational
fold, except for the prospective Fresh–Borrow binding of [Pattern Carrier Reference](pattern-carrier-reference.md)
§5.1. Under that binding a later child binds an earlier child's
planned output as a tagged declaration, and the fold still makes no planned
output live.

---

**Declared prerequisites**

[Canonical Lifting Fold](canonical-lifting-fold.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Fold Canonicity](fold-canonicity.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
