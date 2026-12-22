[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Gate Non-Success and Non-Commitment

## 1. Statement

For every Gate schema and evaluation attempt, any of the following outcomes is a
**non-crossing outcome**:

```text
presenting-side authority failure
receiving-side authority failure
pre-query structural rejection
verdict NO
verdict UNKNOWN
transaction abort before commit
```

A non-crossing outcome produces:

```text
no GateCrossingId
no Disc contribution
no boundary payload transfer
no receiving-side ownership or authority gain
no successful crossing record
```

All provisional reservations and fresh names are released under their declared
abort policy. After query issue, the Gate evaluation's own `GateEvaluationId`
is not such a provisional name: it remains the episode-local anchor of the
logical query occurrence ([Gate Evaluation Occurrence](gate-evaluation-occurrence.md) §§12, 15) and is not
reused within the episode.

**O2 disposition clarification.** A post-YES K-time source-closure, G1, G2 or envelope failure takes `BoundaryEnvelopeValidationFailure` and discards the probe without committing a Gate crossing. It is distinct from an E-layer Atomic failure class.

The current Core transaction abort here follows YES. Absence of a bounded verdict does not derive a completed refusal or residual. Nonpublication alone cannot supply a missing admission step.

## 2. Proof

By [Gate Evaluation Occurrence](gate-evaluation-occurrence.md), authority failure prevents preparation and
query.

`NO` and `UNKNOWN` enter `Refused`, which creates no crossing identity and commits
no transfer.

An abort occurs before successful transaction commitment and therefore publishes
no successful boundary effect.

Hence every listed outcome is non-crossing and non-committing. □

## 3. Bounded non-success records

A Gate schema may declare a bounded rejection or refusal record for exact
residualization, audit, or diagnostics.

Such a record:

```text
is not Disc;
is not a Gate crossing;
is not authority;
is not automatically P-Obs;
does not license payload movement.
```

## 4. Pattern consequence deferred

A later Pattern and lifting theory will define whether a non-crossing Gate:

```text
residualizes
blocks a guarded body
returns a typed failure
remains available for a later episode
```

This proposition fixes only the semantic non-commitment boundary.

## 5. Query-history qualification

A non-crossing outcome after logical query issue may leave one discarded
[Logical Gate Query Occurrence](logical-gate-query-occurrence.md) in the companion instrumented Layer K history.

That history records the bounded consultation, its Gate-local outcome role, and
its final enclosing discard path. It
does not retain the Gate contract, consume the released reservations, create a
crossing identity, move payload, or grant receiving-side authority.

Pre-query authority or structural rejection still produces no logical query
occurrence.

---

**Declared prerequisites**

[Gate Evaluation Occurrence](gate-evaluation-occurrence.md)

**Used as a prerequisite by**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Successful Gate Crossing](successful-gate-crossing.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
