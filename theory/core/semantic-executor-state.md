[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Semantic Executor State

## 1. State

A semantic executor state for `X` is:

```text
S_E = (Sigma, Status, ReservationState, EventStore, BlockingRecords)
```

`ReservationState` is the current-episode **staged claim state**. It records the
outstanding claim instances named by the staged-claim footprints in `Theta`; it
is an execution overlay, not a second committed capability/resource world. Claim
existence does not itself create authority, ownership, resource state, or a
committed effect.

Each executable group has exactly one status:

```text
Pending | Succeeded | Failed(FailureClass) | Blocked
```

`Blocked` is a monotone terminal status. It does not contain one privileged
cause.

## 1.1 Canonical initial state

For one fixed `X = (F,Sigma_0,Theta,Phi_fail)`, the **canonical initial executor
state** is:

```text
Start_E(X) = (
  Sigma_0,
  Pending_X,
  InitialClaims_X,
  empty current-episode EventStore,
  empty BlockingRecords
),
```

where every executable group is `Pending` and `InitialClaims_X` is the disjoint
union of the staged-claim footprints carried by `Theta(q)`, with every claim
marked outstanding and owned by that exact group.

Prior committed history, if represented in the execution base, remains in
`Sigma_0`; it is not copied into the current episode's `EventStore`. `Start_E`
commits nothing and may not invent a reservation, transfer claim, resource claim,
fresh name, event, or blocking record absent from `X`.

## 2. Causal blocking records

All causal explanation lives in a source-indexed family:

```text
BlockingRecords subseteq CommitGroupId x FailureSource x BlockReason
```

where a `FailureSource` identifies an ultimate Failed group and records may also
name the immediate Failed-or-Blocked predecessor through which the cause
reached the blocked group. Distinct incomparable failures may contribute
distinct record events for one blocked descendant. No separate semantic event
records which source happened to block the group first. Record accumulation is set union;
it is monotone, idempotent, and scheduler-order independent.

## 3. State discipline

```text
Pending -> Succeeded | Failed
Pending -> Blocked
```

Whenever a group becomes terminal, its `ReservationState` entry is updated by the corresponding fixed staged-claim finalization in `Theta(q)`. In particular, `Pending -> Blocked` applies `BlockedNoncommitClaimFinalization(q)` and leaves no outstanding staged claim owned by that blocked group.

`Ready_X(S_E,q)` is a derived eligibility predicate over a Pending group; it is
not another value of `Status(q)`. Likewise, selection or in-flight execution
creates no stored `Running` semantic status. The normative Layer E step is
atomic: until the commit boundary, `q` remains Pending; at the boundary it
becomes Succeeded or Failed, or an upstream committed failure may place it in
Blocked before it commits.

No terminal status reverts.

## 4. Semantic versus implementation state

Worker assignment, queue position, selection/in-flight markers, retries, locks,
temporary buffers, and raw log order are implementation state. They are absent from `S_E` unless promoted
into a declared semantic event by the commit contract.

---

**Declared prerequisites**

[Capability Token](capability-token.md) · [Classified Projection Observation](classified-projection-observation.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Realized Execution Problem](realized-execution-problem.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Successful Gate Crossing](successful-gate-crossing.md)

**Used as a prerequisite by**

[Aggregate Generator Projection](aggregate-generator-projection.md) · [ETC-Valid Executor](etc-valid-executor.md) · [Execution Completeness Conditions](execution-completeness-conditions.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [Execution Strategy](execution-strategy.md) · [Failure Closure Determinacy](failure-closure-determinacy.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Independent Commit Outcome Stability](independent-commit-outcome-stability.md) · [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Pipeline Readiness Completeness](pipeline-readiness-completeness.md) · [Ready Commit Group](ready-commit-group.md) · [Routing Reification](routing-reification.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Typed Semantic Executor State Equivalence](typed-semantic-executor-state-equivalence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
