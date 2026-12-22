[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Terminal Outcome Partition Invariance

## Statement

Fix one execution-prepared, execution-closed realized execution problem `X`.
Any two terminating semantic runs of ETC-valid executors for `X` have the same:

```text
Succeeded set;
Failed set with failure classes;
Blocked set;
complete source-indexed causal blocking-record family.
```

This compares terminating runs only. It asserts neither existence of a
terminating run nor termination of every run.

## Proof

> **Proof**
> Induct over the finite quotient layers. Every Ready group in one layer is
> quotient-incomparable with the others and hence independent by conflict
> completeness. The same-outcome construction inside [Independent Commit Commutation](independent-commit-commutation.md)
> preserves each group's local terminal result under adjacent independent
> exchange.
>
> Take any exhibited serialization of the current Ready layer. For an adjacent
> incomparable pair, [Independent Commit Commutation](independent-commit-commutation.md) supplies the opposite
> two-step serialization with the same per-group outcomes and a post-pair state
> corresponding under the permitted typed fresh-name map. [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) transports the rest of the exhibited
> layer serialization across that correspondence. Finite adjacent-transposition
> induction therefore permits every layer order without assuming literal
> post-swap state equality.
>
> The failure contract computes one set-dependent, monotone, idempotent blocking
> closure and accumulates every causal source, so overlapping failure cones do
> not privilege the first discovered failure.
>
> Remove terminal groups and repeat. Blocking completeness prevents a group with
> a Failed or Blocked predecessor from remaining Pending; readiness completeness
> makes every other minimal Pending group Ready. Therefore a terminating state
> has exactly the invariant terminal partition and causal record family. □

---

**Declared prerequisites**

[Commit Group Quotient](commit-group-quotient.md) · [ETC-Valid Executor](etc-valid-executor.md) · [Execution Completeness Conditions](execution-completeness-conditions.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Failure Closure Determinacy](failure-closure-determinacy.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Local Commit Determinacy](local-commit-determinacy.md)

**Used as a prerequisite by**

[Execution Confluence](execution-confluence.md) · [Fair Termination for Total Problems](fair-termination-for-total-problems.md) · [Final Semantic State Equivalence](final-semantic-state-equivalence.md) · [Prospective Binding Execution Adequacy](prospective-binding-execution-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
