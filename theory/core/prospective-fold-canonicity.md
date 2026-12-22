[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Prospective Fold Canonicity

## 1. Statement

Let `L` be any [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md). For every finite Gate-free
surface Pattern `P`, which may contain `FutureOutputRef`, every complete
admission frame `F` and every coherent incoming ledger `K₀`, with root baseline
`B := K₀`, under the applicable reached-input and complete-family comparison premises of [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md), Sequential Prefix Determinacy and Parallel Bundle Determinacy:

```text
L(Desugar(P); F, K₀)
  ≃_K
fold_lift(Desugar(P); F, K₀).
```

Typed admission equivalence includes the `Current`/`Planned` tag, producer role
and planned occurrence of every binding, and every planned resource claim
([Typed Admission Equivalence](typed-admission-equivalence.md) §§5, 7).

## 2. Lemma — no orphan planned claim

In every retained result, the producer of every planned claim is retained, so
the result ledger satisfies NO ORPHAN PLANNED CLAIM ([Staged Admission Ledger](staged-admission-ledger.md)
§1.1).

> **Proof**
> At admission the consumer's producer lies in the consumer's current
> transactional ledger `K` ([Pattern Carrier Reference](pattern-carrier-reference.md) §5.1). Sequence never
> removes a retained contract. Parallel and Ordered Choice discard only whole
> probes ([Canonical Lifting Fold](canonical-lifting-fold.md) §§5–6).
>
> - If the producer was admitted inside a discarded probe, then so was every
>   consumer whose `K` contained it. The producer is visible only inside that
>   probe, since a sibling Parallel branch or another Choice branch starts from
>   the common pre-constructor snapshot. All of those consumers are discarded
>   with it.
> - If the producer was admitted before the constructor, it is in that common
>   snapshot and survives every selection. □

## 3. Proof

> **Proof**
> Structural induction on the desugared Pattern ([Bounded Repeat Desugaring](bounded-repeat-desugaring.md)
>keeps copy positions stable, and `FutureOutputRef` follows the Repeat renaming
> of [Pattern Carrier Reference](pattern-carrier-reference.md) §7). Every recursive call inherits the same
> `B` ([Canonical Lifting Fold](canonical-lifting-fold.md) §1), so the two procedures are compared with
> the same baseline at every node.
>
> **Empty.** Empty neutrality.
>
> **Atom.** [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) when the Atom has a
> `FutureOutputRef`. Otherwise [Atomic Admission Determinacy](atomic-admission-determinacy.md).
>
> **Sequence.** [Sequential Prefix Determinacy](sequential-prefix-determinacy.md). A later child sees exactly
> the retained prefix ledger, which now includes earlier contracts and planned
> claims. The argument depends only on this threading, which is unchanged.
>
> **Parallel.** [Parallel Bundle Determinacy](parallel-bundle-determinacy.md). Its feasible-family set
> includes pairwise-disjoint planned claims. A planned claim names one fixed
> occurrence and offers no allocation choice. The canonical least family is
> therefore still determined.
>
> **Ordered Choice.** [Ordered Choice Determinacy](ordered-choice-determinacy.md). Unchosen and failed probes
> leave no planned claim.
>
> **Residual.** [Exact Residual Uniqueness](exact-residual-uniqueness.md). Residual syntax depends only on
> the admitted structure, never on binding tags.
>
> **Names.** [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) §9 transports every planned
> occurrence by the map of the producer allocation that created it. Compatible
> child maps amalgamate by its §3 argument.
>
> §2 makes every retained ledger coherent. Hence `L` and `fold_lift` are typed
> admission equivalent. □

## 4. Conditional depth-collapse corollary

Let `A_0, …, A_d` be Atoms in one Gate-free Sequence in a namespace where
none of the chain's producer output roles has already published. For each
`k ≥ 1`, `A_k` Borrows the Fresh output of `A_{k-1}` through a
`FutureOutputRef` meeting [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §5.1.

**Joint staged-feasibility hypothesis.** There is one complete compatible
prefix plan `K_0 ⊆ K_1 ⊆ … ⊆ K_{d+1}` under the fixed admission frame such
that, for each `k`:

1. every non-prospective input and admission predicate is lawful in the actual
   incoming staged ledger `K_k`, not merely when inspected separately against
   the initial frame;
2. the aggregate current-resource claims, prospective claims, capability
   reservations, evidence uses, operational restrictions and fresh supports
   of the prefix through `A_k` are jointly compatible under the canonical
   admission rules;
3. all prospective producer references in `A_k` name exact Fresh output roles
   retained earlier in the same Sequence prefix, and the remaining canonical
   Atom tests succeed against that prefix ledger.

Here `K_{k+1}` is the actual retained successor of the canonical Atom at `K_k`, or a corresponding successor justified by an independently established transport preserving the remaining prefix witness. Existence of a different legal prefix allocation with a viable suffix does not suffice.

Equivalently, this is a finite, checkable joint feasibility witness for the
entire candidate prefix, **not** a postulated success of execution. Merely
passing separate initial-frame tests does not supply this witness. In
particular, `A_0` and `A_1` may each separately Borrow one initially live
resource `z`, yet their two exclusive staged Borrow claims conflict and the
second Atom stays residual.

Then left-to-right Atom induction using [Canonical Lifting Fold](canonical-lifting-fold.md) §§3–4 gives:

```text
with FutureOutputRef: all d+1 Atoms admit in one lifting call.
```

For the analogous chain using only `PatternOutputRef`, **if** a successful
staged route exists in this initially unpublished namespace, and every
producer's output is first created by its stated Action, admission of all
`d+1` Atoms requires at least `d+1` distinct lifting episodes. This follows
inductively from [Pattern Carrier Reference](pattern-carrier-reference.md) §3, which does not resolve a
producer's output during that producer's episode. It is a lower bound on a
successful staged route, not a guarantee that such a route completes.

Neither conclusion reduces the number of semantic commits or equates the
failure histories of the one-lift and staged routes. No claim is made under
changing authority, evidence, policy, or admission frames.

## 5. Scope and non-claims

This theorem covers Gate-free Patterns. Patterns without `FutureOutputRef`, including Gate-bearing ones, are covered by [Fold Canonicity](fold-canonicity.md) **only on the explicitly certified fold tier and its lawful root/issuer premises**; their absence of prospective references is not sufficient by itself.

Not covered:

```text
prospective slots with authority roles or structural constraints;
Preserve or Advance consumption of a planned occurrence;
several claimants of one planned occurrence;
capability outputs used before commit;
cross-locus supply;
Gate-enclosed producers or consumers.
```



**Fold Canonicity boundary.** The absence of `FutureOutputRef` alone no longer places every Gate-bearing Pattern inside an unconditional Fold Canonicity theorem. A Gate-bearing, nonprospective Pattern obtains the Fold Canonicity conclusion only if its current fold tier premises are met. The original Gate-free prospective theorem is otherwise unchanged; this note does not promote held Gate-bearing Parallel results.
## Research provenance (non-normative)



---

**Declared prerequisites**

[Atomic Admission Determinacy](atomic-admission-determinacy.md) · [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Residual Uniqueness](exact-residual-uniqueness.md) · [Fold Canonicity](fold-canonicity.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Ordered Choice Determinacy](ordered-choice-determinacy.md) · [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Prospective Atom Admission Determinacy](prospective-atom-admission-determinacy.md) · [Sequential Prefix Determinacy](sequential-prefix-determinacy.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

**Used as a prerequisite by**

[Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Prospective Binding Execution Adequacy](prospective-binding-execution-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
