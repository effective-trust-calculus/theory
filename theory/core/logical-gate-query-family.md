[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Logical Gate Query Family

## 1. Definition

A **Logical Gate Query Family** is:

```text
Q = (E_Q, ≺_Q, lab_Q)
```

where:

```text
E_Q
  is a finite set of dynamic query-occurrence anchors;

≺_Q
  is a strict finite partial order of constructor-forced precedence;

lab_Q
  maps every anchor to one completed Logical Gate Query Occurrence.
```

The occurrence label already contains the Gate-local outcome role and final
Retained / Discarded disposition.

## 2. Multiplicity

Distinct events remain distinct even when they have equal:

```text
GateKey;
QueryInput;
SnapshotId;
DeploymentSnapshotId;
and bounded verdict.
```

A query family is therefore not a set of query values.

## 3. Precedence

`≺_Q` contains only order forced by Pattern admission semantics, including:

```text
earlier visited Sequence children before later visited children;
earlier Ordered Choice probes before later probes;
a guarding Gate query before any permitted query in its guarded body;
and inherited precedence inside every child family.
```

It does not include:

```text
wall-clock order;
thread order;
transport retry order;
or an arbitrary order between independent Parallel branches.
```

## 4. Empty family

```text
0_Q
```

contains no events.

## 5. Ordered sum

For disjoint families `Q1` and `Q2`:

```text
Q1 ;_Q Q2
```

is their union with every event of `Q1` preceding every event of `Q2`.

## 6. Parallel sum

```text
Q1 ||_Q Q2
```

is their disjoint union with inherited internal precedence and no new
cross-family order.

## 7. Enclosing discard transport

For a bounded reason `r`:

```text
Discard_r(Q)
```

preserves every event, query value, verdict, and precedence edge while appending `r` to each event's `EnclosingDiscardPath` where the enclosing
constructor discards the whole child probe.

The operation never replaces the Gate-local outcome role. A query resolved
`NO` remains `VerdictNO` even when its branch is also discarded by Ordered
Choice.

## 8. Typed isomorphism

Two logical Gate query families are **typed-isomorphic** when there is a bijection on their dynamic anchors that preserves constructor position, query precedence, final query state, retained/discarded status, and Gate outcome, and that transports every scoped Gate evaluation reference componentwise:

```text
(η,e)  ↦  (η',e').
```

The isomorphism may rename raw `EpisodeId` and local `GateEvaluationId` spellings only under the corresponding typed admission correspondence. It may not fuse, split, or change episode/evaluation incidence.

## 9. Well-formedness

A completed family is well formed only when:

```text
every label is resolved or declared-abort;
every event has one final disposition;
all precedence edges are acyclic;
every query satisfies authority-before-query and QI-No-Fresh;
and every occurrence belongs to the fixed admission episode represented by the judgment.
```

---

**Declared prerequisites**

[Episode Scope](episode-scope.md) · [Logical Gate Query Occurrence](logical-gate-query-occurrence.md) · [Pattern Structural Identity](pattern-structural-identity.md)

**Used as a prerequisite by**

[Complete-Candidate Potential Query Envelope](complete-candidate-potential-query-envelope.md) · [Gate Query Transport Realization](gate-query-transport-realization.md) · [Local Potential Query Envelope](local-potential-query-envelope.md) · [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) · [Query Observation Policy](query-observation-policy.md) · [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md) · [Selected-Family Query Support](selected-family-query-support.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
