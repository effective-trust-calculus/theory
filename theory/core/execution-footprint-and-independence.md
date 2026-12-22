[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Execution Footprint and Independence

## 1. Execution footprint

For executable group `q`:

```text
EFoot_X(q) = (Read_q, Write_q, Cap_q, Produce_q, Deliver_q, FailScope_q).
```

`Read` and `Write` are the local normative semantic locations of `Theta(q)`;
`Cap` is its capability-disposition footprint (also called its linear disposition
footprint); `Produce` is fresh typed support;
`Deliver` is the finite family of committed carriage-support,
carrier-presentation, Base-support, and DeliveryCommitment records published by
`q`; and `FailScope` is the strict descendant cone that a declared failure of
`q` blocks. The commit-event roles and event identities follow
[Commit Contract Event Schema](commit-contract-event-schema.md); the failure cone follows
[Failure Propagation Contract](failure-propagation-contract.md) under the fixed quotient.

`Deliver_q` does not contain derived `EffectiveDelivery`, `Avail`, or
observable-slice caches. Those are deterministic consequences of the committed
support under a fixed visibility interpretation.

Closure-generated status changes and blocking records for descendants are
represented through `FailScope` and `Phi_fail`, not folded into local `Write_q`.
This separation permits two failures with overlapping descendant cones to be
analyzed by the set-based failure contract.

## 2. Independence

Distinct groups satisfy `Ind_X(q,r)` when:

```text
IND-1  q and r are incomparable in F_cg, i.e. neither q <_cg r nor r <_cg q;
IND-2  Write_q ∩ Write_r = empty;
IND-3  Write_q ∩ Read_r = empty and Write_r ∩ Read_q = empty;
IND-4  Cap_q ∩ Cap_r = empty;
IND-5  Produce_q and Produce_r have disjoint typed fresh support;
IND-6  Deliver_q and Deliver_r have disjoint publication identities and no
         recipient/source contract conflict;
IND-7  neither FailScope contains the other group;
IND-8  no delivery, presentation, provenance, or authority obligation of one uses the
         other's outcome.
```

Failure-scope membership entails strict quotient descent by §1, so IND-1
implies IND-7: neither incomparable group belongs to the other's failure scope.
This does not require the two failure scopes to be disjoint. IND-7 is retained
explicitly as part of the existing contract.

IND-6 requires both disjoint publication identities and absence of a
recipient/source contract conflict. Disjoint identities alone do not discharge
the latter test. IND-8 concerns an obligation of a group using another group's
outcome, not the mere dependence of a derived visibility readout on the union
of committed support. A DeliveryCommitment can be present without being
effective: effectiveness additionally depends on availability of its exact
source view in the lawful snapshot. Neither this distinction nor the identity
scheme replaces either conjunct.

If a later group consumes a view whose effective availability depends on a
record published by `q`, that consumption belongs to its normative `Read` family
and realization supplies the corresponding quotient dependency. It is therefore
not hidden inside fixed-point evaluation.

Shared immutable reads and overlapping descendant failure cones are permitted.
The latter do not make the groups mutually dependent; their closure updates
commute only because the Failure Propagation Contract is set-based and monotone
on lawful committed failure families.

## 3. Conflict completeness is downstream

Graph incomparability alone is insufficient for an arbitrary raw problem:
hidden shared writes or ambient reads can violate `Ind_X`. The canonicity scope
therefore adds conflict completeness in [Execution Completeness Conditions](execution-completeness-conditions.md),
and [Pipeline Independence Completeness](pipeline-independence-completeness.md) discharges that condition for every
pipeline-derived problem. `Ind_X` remains the underlying semantic definition.

## 4. Joint execution

A finite family is jointly executable when every member is Ready and every pair
is independent. Parallel implementation is sound only for such a family and
must admit a serialization into semantic commit steps.

---

**Declared prerequisites**

[Commit Contract Event Schema](commit-contract-event-schema.md) · [Commit Group Quotient](commit-group-quotient.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Linear Use Discipline](linear-use-discipline.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Executor State](semantic-executor-state.md) · [Typed Delivery](typed-delivery.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

**Used as a prerequisite by**

[ETC-Valid Executor](etc-valid-executor.md) · [Execution Completeness Conditions](execution-completeness-conditions.md) · [Execution Strategy](execution-strategy.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Independent Commit Outcome Stability](independent-commit-outcome-stability.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
