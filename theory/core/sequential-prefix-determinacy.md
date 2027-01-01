[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Sequential Prefix Determinacy

## 1. Statement

Compare an ETC-valid procedure `L` and the canonical fold at the same desugared `Sequence(P₁,...,Pₙ)` under corresponding lawful inputs and inherited call baselines. Assume both traversals complete. Starting with the established input map, require at each jointly reached child typed equivalence of the actual child triples extending the correspondence carried by the preceding retained prefix. Each call uses its own current ledger and issued history. Require the applicable [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) §2 premises at those comparisons, including actual successor compatibility whenever a further child is visited.

Then `L` and the canonical fold:

```text
admit the same exact left prefix;
retain equivalent staged ledgers after every admitted child;
stop at the same first nonempty residual if one occurs, otherwise both fully admit;
preserve the same unvisited suffix verbatim.
```

Hence they return typed admission equivalent Sequence results.

## 2. Proof

> **Proof**
> Sequence discipline forces both procedures to begin with `P₁` and forbids
> inspection of `Pᵢ₊₁` until `Pᵢ` fully admits.
>
> By the reached-child assumption of §1, the two results for `P₁` are equivalent. If its
> residual is nonempty, both procedures must stop and exact residual semantics
> fixes the same residual Sequence.
>
> On full admission both advance. Carry the input-extending map of the retained prefix into the next two actual calls. By hypothesis their child map agrees on every established identity and preserves the exact residual. Typed composition under [Typed Admission Equivalence](typed-admission-equivalence.md) extends the correspondence through that child, including a partial result when it stops the Sequence. Iterate over the finite visited prefix.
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



**Staged continuation.** For each completely admitted visited child, extend the currently established-name isomorphism by the child's newly retained identities, paired by exact structural origin. The next child's comparison uses the newly related staged ledgers, not a permanently frozen map of unused supply names. ACC preserves eligible remaining capacities, while all ledger, linearity, policy and source constraints continue to transport. Where Gate evaluations issue, source-owned non-reuse excludes previous issues including discarded probes; ordinary retained comparison does not reconstruct their issue history.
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
