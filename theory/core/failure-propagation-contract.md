[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Failure Propagation Contract

## 1. Failure fact

A declared semantic failure is a committed outcome allowed by one executable
contract:

```text
f = FailureFact(q, FailureClass, bounded details).
```

It is distinct from Layer K rejection, Gate refusal, operational abort, or
unexplained absence of success.

## 2. Contract

A failure-propagation contract is a total function:

```text
Phi_fail(F_cg,S_fail) = (B,E_block)
```

on finite families of committed failure facts of the fixed execution problem. The closure formula and pair-key construction below can be calculated on any finite family of well-typed facts with at most one fact per source and antichain source support. This structural calculation requires no reachability test.
The operational input is a failure family accumulated in a lawful semantic
execution prefix, not an arbitrary proposed set of failure facts. In particular,
there is at most one committed failure fact per group, and the source groups
are pairwise quotient-incomparable: a commit requires all strict predecessors
to have Succeeded, and terminal group status cannot revert. This is a domain
property of lawful execution, not an additional failure-selection rule.

## 3. Locality and blocking completeness

For failure fact `f` produced by `q`, let `Desc_cg(q)` be the strict quotient
descendants of `q`. The blocked set is exactly:

```text
B(S_fail) = (union { Desc_cg(q_f) | f in S_fail }) \ { q_f | f in S_fail }.
```

Thus no group is blocked by a failure fact whose source is incomparable to it.
Failed and Blocked remain disjoint terminal classes, and no success-dependent
descendant of a Failed or Blocked predecessor remains Pending. On the lawful
committed domain the failed source set is an antichain, so it is disjoint from
the union of its strict descendant cones. The displayed formula then equals
that union.

## 4. Causal blocking records

For every pair `(f,r)` with `r ∈ B(S_fail)` and `r ∈ Desc_cg(q_f)`, `E_block` contains one bounded
causal record keyed by that pair:

```text
BlockRecord(
  blocked group r,
  ultimate failure fact f,
  fixed quotient-path or immediate-predecessor witness,
  bounded disposition details
).
```

A group with several failed ancestors may have several causal records. This is
deliberate: it makes the final explanatory event family independent of which
failure was discovered first.

## 5. Set dependence and monotone publication

`B` and `E_block` depend only on the set of failure facts and the fixed contract.
For nested committed failure families `S ⊆ S'` in one fixed problem, with the
source groups of `S'` forming an antichain, we have:

```text
B(S) ⊆ B(S')
E_block(S) ⊆ E_block(S').
```

Indeed, on this domain the blocked sets are unions of strict descendant cones;
each earlier source–descendant pair retains its key. For the complete record, this contract additionally requires retention of the fixed bounded witness and disposition details for that key. Key inclusion alone would allow a rewritten witness.
The monotonicity statement is not asserted on arbitrary syntactic failure
sets. For example, if `q <_cg r`, the set with source `q` blocks `r`, while
adding a hypothetical failure fact of `r` removes `r` from the displayed set
formula. Such a larger set cannot be a committed failure family of lawful
execution.

A semantic failure step publishes only the newly required record delta. Earlier
blocking records are never retracted or rewritten to name a different cause.

## 6. Idempotence and group closure

Reapplying the contract to the same failure set changes nothing. Blocking always
classifies complete executable groups, never part of one Atomic group.

## 7. Positive representation

Every blocked group has at least one causal blocking-record event. The record names an
ultimate committed failure source and enough quotient structure to justify the
blocking relation. `Blocked` status is derived from this nonempty record family; no singular
first-cause classification event is published. Non-execution is not inferred
from a missing success event.

## 8. Blocked-noncommit staged-claim finalization

A consuming execution problem carries one fixed noncommit staged-claim
finalization `BlockedNoncommitClaimFinalization(r)` for every executable group `r`. It
is not an independent parameter of that problem: its content is determined by
`r`'s staged-claim footprint, because it releases exactly the still-outstanding
claims of that footprint and does nothing else. For one failure set, the
**blocked-group staged-claim cleanup** induced by that supplied family is:

```text
Cleanup_D(S_fail)
  = { BlockedNoncommitClaimFinalization(r) | r in B(S_fail) }.
```

Each `BlockedNoncommitClaimFinalization(r)` ranges over the exact staged-claim footprint owned by `r` and
releases every still-outstanding authority reservation, ownable capability
transfer claim, resource claim, planned resource claim, and fresh-name claim of
`r` without publishing any successful effect. A directly Failed group's own declared failure
claim finalization remains separate from this descendant-blockage cleanup.

For one fixed supplied blocked-noncommit finalization family, `Cleanup_D` is determined by
`B(S_fail)`. Its application is groupwise, order-independent, and idempotent:
each finalization only removes still-outstanding claims owned by that group, so
reapplying the same cleanup changes nothing and overlapping failure cones cannot
double-spend, double-release, relocate, or publish a claim. Thus blocking never
spends authority, relocates an ownable carrier, publishes a fresh identity,
duplicates a claim, or silently retains staging exclusivity. The cleanup does
not alter `B` or `E_block`.

## 9. Current dependency semantics

Every current `F_cg` edge is success-required. Failure-tolerant dependencies
would require a typed distinction such as success-required versus
completion-required edges and are outside current Core.

## 10. Structural freedom

The exact blocked set and causal record keys are fixed by §§3–5. A system may
still choose declared failure classes, bounded record details, and witness paths
within the fixed semantic contracts. Direct-failure staged-claim finalizations are
not scheduler freedom: ordinary groups inherit them from the admitted
ActionSpec/occurrence failure contract, while Atomic groups inherit them from the
fixed Atomic closure contract. Blocked-group noncommit cleanup itself is fixed
groupwise by the realized problem and is not an additional scheduler choice.

---

**Declared prerequisites**

[Commit Group Quotient](commit-group-quotient.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md) · [Linear Use Discipline](linear-use-discipline.md)

**Used as a prerequisite by**

[Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) · [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Execution Completeness Conditions](execution-completeness-conditions.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [Failure Closure Determinacy](failure-closure-determinacy.md) · [Fair Termination for Total Problems](fair-termination-for-total-problems.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Independent Commit Outcome Stability](independent-commit-outcome-stability.md) · [Layer E Fresh-Identity Support Stability](layer-e-fresh-identity-support-stability.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Pipeline Execution Preparedness](pipeline-execution-preparedness.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Prospective Binding Execution Adequacy](prospective-binding-execution-adequacy.md) · [Ready Commit Group](ready-commit-group.md) · [Realized Execution Problem](realized-execution-problem.md) · [Routing Reification](routing-reification.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Executor State](semantic-executor-state.md) · [Terminal Outcome Partition Invariance](terminal-outcome-partition-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
