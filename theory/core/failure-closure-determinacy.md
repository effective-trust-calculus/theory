[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Failure Closure Determinacy

## Statement

For one fixed well-formed realized execution problem `X`, the blocked-group
set, complete causal blocking-record family, and blocked-group staged-claim
cleanup family depend only on the committed set of failure facts, not on
discovery or scheduler order.

## Proof

> **Proof**
> Blocking completeness fixes `B` as the union of strict descendant cones.
> `E_block` is a fixed source-indexed family on pairs `(failure fact, blocked
> descendant)`. [Failure Propagation Contract](failure-propagation-contract.md) §8 fixes
> `Cleanup_D(S_fail)` from that same `B`, instantiated by the fixed
> `BlockedNoncommitClaimFinalization` carried by `Theta` for each blocked group. Set dependence therefore
> fixes all three families. Monotonicity makes incremental publication a union of
> record and newly-blocked deltas; cleanup is groupwise and idempotent because it
> only removes still-outstanding claims owned by the blocked group. Therefore
> every ordering of the same final failure facts reaches the same blocked statuses,
> equivalent causal records, and the same terminal staged-claim state. □

---

**Declared prerequisites**

[Failure Propagation Contract](failure-propagation-contract.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Executor State](semantic-executor-state.md)

**Used as a prerequisite by**

[Execution Confluence](execution-confluence.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Independent Commit Outcome Stability](independent-commit-outcome-stability.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Terminal Outcome Partition Invariance](terminal-outcome-partition-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
