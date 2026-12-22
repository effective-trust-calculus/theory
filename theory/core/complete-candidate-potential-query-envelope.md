[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Complete-Candidate Potential Query Envelope

## 1. Complete allocation candidates

For:

```text
P = Parallel(P1,...,Pn)
```

fix one complete admission frame `F`, incoming ledger `K0`, and extensional
verdict behavior `V`.

Let:

```text
Alloc(P;F,K0)
```

be the finite semantic set of globally complete allocation candidates used by
current Parallel feasibility semantics. Each candidate supplies every branch
with a complete branch-local view of capability tokens, resource claims,
evidence bindings, transaction roles, and fixed shared-frame data.

Candidate identity depends on semantic positions and pre-existing identities,
not raw solver state or fresh spelling.

## 2. Complete-candidate query support

Define `CompleteSupport(P;F,K,V)` recursively.

Outside Parallel, it is the exact constructor-semantic query family. At a
nested Parallel, it is that nested constructor's complete-candidate envelope
`PotQ` rather than one schedule-indexed exact history.

For complete candidate `a`, let:

```text
Q(a) = ||_Q[i=1..n]
         CompleteSupport(Pi; F_i^a, K0_i^a, V).
```

This recursive envelope is schedule-independent. It preserves internal
constructor precedence and adds no arbitrary order between independent branches.

## 3. Definition

The **Complete-Candidate Potential Query Envelope** is:

```text
PotQ(P;F,K0,V)
  = ||_Q[a in Alloc(P;F,K0)] Tag_a(Q(a)).
```

Candidate tags preserve occurrences from incompatible alternative candidates as
distinct semantic possibilities.

Here **envelope** means exactly this finite tagged union over globally complete
allocation candidates. It aggregates candidate-relative possibilities without
asserting that they coexist in one query history, and it is unrelated to
Capability Envelope or Boundary Transaction Envelope semantics.

## 4. Meaning

`PotQ` answers:

> Which logical query occurrences arise while evaluating some globally complete
> Parallel allocation candidate?

It is an envelope of alternative candidate-local possibilities, not one
coexisting admission history.

## 5. Scope

`PotQ` supports:

```text
complete-candidate feasibility analysis;
selected-family comparison;
and the relationship among globally complete candidate families.
```

It does not bound every query an ETC-valid backtracking solver may issue. A
solver may query a branch under a branch-local allocation that cannot be
extended to a globally complete candidate. [Local Potential Query Envelope](local-potential-query-envelope.md) ranges over these local views. Its §3 compares occurrence supports relative to a witness for actual reached calls.

## 6. Non-authorization

Membership in `PotQ` does not require or authorize emission of every member. It
states semantic possibility inside a complete candidate only.

---

**Declared prerequisites**

[Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [Logical Gate Query Family](logical-gate-query-family.md)

**Used as a prerequisite by**

[Local Potential Query Envelope](local-potential-query-envelope.md) · [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) · [Query Instrumentation Finiteness and Canonicity](query-instrumentation-finiteness-and-canonicity.md) · [Selected-Family Query Support](selected-family-query-support.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
