[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# ETC-Valid Executor

An executor is **ETC valid** for a fixed execution-prepared and execution-closed `X` when every semantic run
satisfies the following requirements.

## E1 — Fixed-problem fidelity

The executor consumes the same `F`, `Sigma_0`, `Theta`, and `Phi_fail` throughout
the run.

It does not alter the realized problem in response to scheduler history.

## E2 — Commit-group discipline

The executor selects and semantically commits executable CommitGroupIds.

It never treats an internal FlowGraph node as an independently committing action
unless its group mode permits that unit.

## E3 — Readiness discipline

Every selected group satisfies [Ready Commit Group](ready-commit-group.md).

## E4 — Contract fidelity

Every selected group applies exactly its fixed `Theta(q)` transition.

The executor may not replace a declared failure with success, omit a successful
effect, or invent an undeclared effect.

## E5 — Atomic publication

Every Independent group publishes one complete semantic outcome.

Every Atomic group publishes all successful effects or none.

## E6 — Linear authority discipline

Reservation, discharge, release, relocation, and derivation preserve
[Linear Use Discipline](linear-use-discipline.md), [Unique Ownership](unique-ownership.md), and [Authority Conservation](authority-conservation.md).

## E7 — Resource discipline

Resource occurrence, revision, lifecycle, and derivation effects agree exactly
with the admitted Action Occurrences and their realization footprints.

## E8 — Gate discipline

The executor does not re-evaluate the bounded Gate verdict.

A Boundary Transaction success creates exactly one Successful Gate Crossing and
its declared payload effects. Failure creates none.

## E9 — Failure discipline

Declared failures and blocked groups are represented exactly according to
`Theta` and `Phi_fail`.

Independent regions are not blocked by implementation accident.

## E10 — Trace discipline

The executor emits exactly the normative [Semantic Execution Trace](semantic-execution-trace.md). Scheduler
order is not added as causal order between independent events.

## E11 — Fresh-name discipline

Fresh execution identities are structurally determined or support-preserving
under [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md).

## E12 — Implementation non-interference

`Sigma_impl` may not change readiness, success/failure result, semantic payload,
failure closure, or trace meaning unless the relevant datum is explicitly part
of `X`.

## E13 — Parallel soundness

Groups executed in implementation parallel form a jointly executable family.
Their semantic result admits a serialization into valid commit steps.

## E14 — Progress discipline

For termination claims, the executor is progress-fair: it does not perform
infinite implementation-only activity while a group remains continuously ready.

## E15 — Log discipline

If the executor exposes an implementation log as evidence of execution, it
supplies a trace-faithful checked projection.

## Scope

Validity does not require identical algorithms, queues, storage layouts, or
parallel protocols. It requires one semantic execution meaning over the fixed
problem.

---

**Declared prerequisites**

[Authority Conservation](authority-conservation.md) · [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Execution Completeness Conditions](execution-completeness-conditions.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [Execution Strategy](execution-strategy.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Implementation Trace Boundary](implementation-trace-boundary.md) · [Linear Use Discipline](linear-use-discipline.md) · [Ready Commit Group](ready-commit-group.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Semantic Executor State](semantic-executor-state.md) · [Unique Ownership](unique-ownership.md)

**Used as a prerequisite by**

[Execution Confluence](execution-confluence.md) · [Fair Termination for Total Problems](fair-termination-for-total-problems.md) · [Terminal Outcome Partition Invariance](terminal-outcome-partition-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
