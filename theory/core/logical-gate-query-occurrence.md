[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Logical Gate Query Occurrence

## 1. Definition

Fix one prepared [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) in episode `η`. Write
`ε` for its episode-local identifier and `ε̂` for its scoped reference:

```text
ε : GateEvaluationId[η]
ε̂ = (η,ε) : GateEvaluationRef
```

A **Logical Gate Query
Occurrence** is the query-facing projection of that evaluation after the
bounded query is logically issued.

```text
LQOcc(ε) = (
  GateKey,
  ObligationId,
  QueryInput,
  SnapshotId,
  DeploymentSnapshotId?,
  EvidenceUseMap,
  EvalView,
  QueryState,
  GateOutcomeRole,
  FinalDisposition
)
```

`EvalView` is either derived from the declared input schema and fixed snapshots
or stored with a proof that it equals that derived view.

## 2. Identity

The dynamic occurrence anchor is the existing `GateEvaluationId`.

No second root-level query identity is introduced. Raw `ε`:

```text
is fresh within one admission/execution episode;
does not occur in QueryInput or EvalView;
grants no authority;
and is compared only under typed fresh-name correspondence.
```

A deployment realization refers to the occurrence by the same scoped
reference `ε̂`.

The episode qualification prevents collisions across concurrent or successive
lifting episodes without turning the pair into a new semantic query object.

## 3. Logical issue

A logical query issue occurs only after:

```text
both local Gate authority matches succeed;
every other pre-query structural condition succeeds;
and one complete GateEvalContract(ε̂) is prepared.
```

Logical issue requests the bounded verdict associated with the fixed declared
input and snapshots. It does not specify whether the verdict comes from local
evaluation, cache, replay, enclave, remote service, or another conforming host.

## 4. Final query state

A completed occurrence has exactly one state:

```text
Resolved(YES)
Resolved(NO)
Resolved(UNKNOWN)
DeclaredAbort(reason)
```

`Issued` is a mid-derivation state only and may not remain in a completed
logical query family.

A transport failure becomes `DeclaredAbort` or a bounded verdict only when the
query contract explicitly represents that treatment. An unrepresented crash or
ambient transport failure produces no completed semantic occurrence family.

These alternatives describe the general logical vocabulary. Only resolved states occur in completed current Core admission judgments. In the wider vocabulary a represented pre-verdict abort keeps its issued anchor, matching abort role and local `Discarded([])`, subject to enclosing discard. It supplies neither a verdict nor an ordinary current Core result.

## 5. Gate outcome and final disposition

Every completed occurrence preserves one local **Gate outcome role**:

```text
VerdictNO
VerdictUNKNOWN
GuardedBodyResidual
PostVerdictReservationInvalidation
BoundaryEnvelopeValidationFailure
GateAdmitted
DeclaredAbort(reason)
```

The six resolved roles align with the current FR vocabulary. The abort-before-verdict role has no current FR stage or stop. `PostVerdictReservationInvalidation` and
`BoundaryEnvelopeValidationFailure` project to `BoundaryTransactionAbort` where
the coarser FR role is required.

Independently, the occurrence has one **final disposition**:

```text
Retained
Discarded(EnclosingDiscardPath)
```

The path is a finite list drawn from:

```text
OrderedChoiceProbeDiscarded
ParallelCandidateDiscarded
EnclosingConstructorAbort
```

It may be empty when the Gate-local outcome itself prevents retention, as with
`VerdictNO`.

An enclosing constructor appends to the path. It never overwrites the
Gate-local outcome role.

The core floor protects the Gate outcome role and Retained / Discarded status.
A policy may coarsen the enclosing path only through a declared quotient that
preserves every protected FR distinction.

## 6. Retained and discarded

`Retained` means the corresponding Gate evaluation contract survives in the
retained admitted structure and staged ledger.

`Discarded(path)` means the logical query occurred but the corresponding Gate
contract does not survive the enclosing constructor transaction.

Discarded does not mean:

```text
the evaluator was not invoked;
no external dispatch occurred;
no one received the query;
no cost or log was created;
or the bounded verdict did not occur.
```

Those are realization questions.

## 7. Non-collapse

A Logical Gate Query Occurrence is not:

```text
a Gate crossing;
a capability;
obligation truth;
a Typed Delivery;
a committed semantic event;
or an Observe effect.
```

It records a precommit Layer K consultation and its Pattern-relative
disposition.

## 8. Scoped occurrence reference

The logical query occurrence is associated with the exact `GateEvaluationRef` of its owning Gate Evaluation Occurrence. A transport/deployment realization may encode that reference however its Gate query transport realization frame declares, but no second query identity and no cross-episode lookup from a bare `GateEvaluationId` is introduced.

---

**Declared prerequisites**

[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Episode Scope](episode-scope.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Obligation Evaluator](obligation-evaluator.md)

**Used as a prerequisite by**

[Gate Query Transport Realization](gate-query-transport-realization.md) · [Logical Gate Query Family](logical-gate-query-family.md) · [Outbound Gate Query View Boundedness](outbound-gate-query-view-boundedness.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
