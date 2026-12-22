[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Aggregate Generator Projection

## 1. Subject

For one terminating execution, fix:

```text
X = (F, Sigma_0, Theta, Phi_fail)

S_f = the final Semantic Executor State of the run

T_sem = (E, prec, kind, group, origin, locus, role, carrier)
```

The three objects play different roles:

```text
X       fixes the realized executable groups, their commit contracts, and their
        admitted/realized origins;

S_f     fixes which executable groups actually reached Succeeded;

T_sem   fixes the committed semantic event history, causal grounding, and the
        published identities carried by successful commits.
```

No one of the three is silently substituted for another.

### 1.1 Why the Layer E trace is required

The execution history must be pinned before an aggregate primary projection can
have a determinate subject. [Semantic Execution Trace](semantic-execution-trace.md) supplies a finite typed
committed event family with total `group` and `origin` maps, exact per-group
bundles from `Theta(q)`, source-indexed blocking records from `Phi_fail`, and a
closed normative event vocabulary.

Consider instead a finite causally ordered family of completed
ordinary Action Occurrences, Successful Gate Crossings, and “other separately
typed committed effect objects.” That description leaves the event list open and specifies neither a group map nor an origin map.

### 1.2 Why the trace is not the summation domain

`Semantic Execution Trace` events are finer-grained than the objects
[Primary Effect Projection](primary-effect-projection.md) classifies. One Action Occurrence may publish
several semantic events: resource lifecycle facts, `V` and `D_res` facts,
capability mutations, projection production, carriage, delivery, and assurance
records.

`Pi_primary` is defined for:

```text
tau                 one completed ordinary Action Occurrence
chi                 one Successful Gate Crossing
BTxnCommit(b,chi)   one committed Boundary Transaction
```

not for arbitrary events of `T_sem`. Summing `Pi_primary` over trace events would
therefore be ill-typed and would break the transaction-level anti-double-counting
rule. The trace determines and grounds the summation domain; it is not that
domain.

### 1.3 Why final group status is separate

The final semantic executor state carries the authoritative group-status map:

```text
Pending | Succeeded | Failed(c) | Blocked.
```

A successful commit transition is semantically definite, but the current
[Commit Contract Event Schema](commit-contract-event-schema.md) permits success roles rather than requiring one
dedicated success-marker event for every successful group. Therefore this
definition does **not** infer `Succeeded` from the mere presence or absence of a
particular trace event.

This is a deliberate non-collapse:

```text
terminal group status  !=  semantic event vocabulary.
```

## 2. Committed primary-effect object family

Let `Groups(X)` be the executable commit groups of `X`. Define
`CommittedPrimaryObjects_X(S_f,T_sem)` by the final status and realized origin of
each group.

```text
q Independent, Status_f(q) = Succeeded
  ↦ tau_q, the completed ordinary Action Occurrence whose admitted origin is the
    unique unenclosed Action Occurrence origin of q;

q Atomic, Status_f(q) = Succeeded
  ↦ BTxnCommit(b_q, chi_q), where b_q is the unique Boundary Transaction
    Envelope origin of q and chi_q is the one Successful Gate Crossing identity
    published by that successful atomic commit and recorded in T_sem;

Status_f(q) != Succeeded
  ↦ no member.
```

The last clause includes declared failure, blockage, and any nonterminal group
left by a terminating run that is not execution-complete. Such a group has not
produced a completed successful primary-effect object.

### 2.1 Well-definedness

[Realization Commit Groups](realization-commit-groups.md) §4.4 states that, in canonical realization under
the current Pattern grammar, every `Independent` CommitGroupId originates from
exactly one unenclosed Action Occurrence and every `Atomic` CommitGroupId from
exactly one Boundary Transaction Envelope. §4.3 separates distinct origins.
Therefore the origin map above is total on executable groups and injective across
distinct independent occurrences and distinct envelopes.

[Semantic Commit Step](semantic-commit-step.md) §2 makes a successful Independent group commit exactly
the admitted successful envelope of its Action Occurrence. §3 makes a successful
Atomic group commit the complete Boundary Transaction together with exactly one
Successful Gate Crossing. §4 states that declared failure commits none of the
group's successful effects.

Thus every member reconstructed above is an object in the existing domain of
`Pi_primary`.

**Scope rider.** Commit-group origin exhaustion is scoped to canonical
realization under the current grammar. A later extension introducing a third
executable-group origin must revise this reconstruction explicitly; it may not
reinterpret one of the two present clauses.

### 2.2 No double counting

An `Atomic` group contributes exactly one `BTxnCommit(b_q,chi_q)` member.
Occurrences enclosed by the Boundary Transaction retain distinct
`ActionOccurrenceId`s but inherit the transaction's Atomic group, so they are not
also enumerated as Independent members.

`Primary Effect Projection` then expands the one transaction object into the
Successful Gate Crossing, the completed local occurrence family, and any direct
boundary capability-mutation family exactly once.

### 2.3 Groundedness

The following is a stated clause of this definition:

> **Groundedness.** Every committed primary contribution arising in the episode
> is the contribution of a member of
> `CommittedPrimaryObjects_X(S_f,T_sem)`, and every such contribution is
> represented in `T_sem` with a group in `X` and an origin in the admitted
> result.

It must be stated rather than absorbed into the definition. Defining the subject
as only those contributions already known to be grounded would erase precisely
the executor-violation case a support-preservation theorem is meant to exclude.

For pipeline-derived problems, [Realized Execution Problem](realized-execution-problem.md) §3 forbids an
executor from adding a semantic effect or publication not declared by `Theta`
and represented in `F`, while [Semantic Execution Trace](semantic-execution-trace.md) records the exact
committed event bundles and total group/origin attribution. Raw realized problems
need not be pipeline-derived, so the clause remains explicit at this level.

## 3. Generator-relevant committed trace

Associate to the run a finite **generator-relevant committed trace** `T_gen`:

```text
Events(T_gen) = CommittedPrimaryObjects_X(S_f,T_sem).
```

Each member inherits its unique executable `CommitGroupId`. Define the object
order by the commit-group quotient order restricted to those successful groups:

```text
x prec_gen y
  iff
Group(x) <_cg Group(y).
```

The order is causal, not scheduler append order. Independent successful groups
remain incomparable. The aggregate projection below depends only on the event
family, but retaining the induced order preserves the trace-level reading used by
downstream generator results.

Where no ambiguity arises, write this derived object simply as `T`.

## 4. Aggregate projection

Define:

```text
Pi_gen(T)
  = disjoint_union_{x in Events(T)} Pi_primary(x).
```

The union is typed, object-labelled, and multiplicity preserving.

It is not endpoint subtraction.

## 5. Coordinate projection

For generator role `G`, write:

```text
Pi_G(T)
```

for the corresponding coordinate of the aggregate projection.

## 6. G-free trace

A generator-relevant committed trace is **G-free** when:

```text
for every x in Events(T), Pi_G(x) = empty.
```

This definition permits mixed objects containing several non-`G` coordinates. It
does not require every object to be pure for one other generator.

## 7. Trace completeness

The aggregate projection retains every committed primary contribution even when
a later object reverses its endpoint effect.

Therefore:

```text
Create ; Consume
```

still contains one `LS` and one `LE` contribution, and a capability relocation
followed by return contains two `DA` contributions.

## 8. Coordinate-preserving contraction

A contraction or comparison map is **coordinate preserving** when it may erase or
rename only representation detail while preserving each typed primary family up
to permitted isomorphism.

It may quotient:

```text
fresh internal names
raw node packaging
independent interleavings
redundant Structural Observations
implementation logs
```

It may not erase, merge into another coordinate, or invent:

```text
LS, LE, LC, DA, PO, or DC.
```

## 9. Relation to visibility

Aggregate generator projection records committed primary effects whether or not
a particular observer can see them.

Observer-relative availability is computed separately through a
[Visibility Snapshot](visibility-snapshot.md). Generator minimality must not depend on accidental
global disclosure.

## 10. Scope of the projection

`Pi_gen` uses canonical Layer E execution objects. The projection leaves the
definitions of `Pi_G`, G-freeness, trace completeness and coordinate-preserving
contraction intact.
For well-grounded terminating executions already described by these canonical
objects, making the domain explicit preserves the assigned projection value.

Exclusive-Component Closure uses the finite typed union of empty coordinate
families over `Events(T)`. Six-Coordinate Irredundancy requires both that closure
and its coordinate-nondegeneracy premise.

The choice of summation domain alone establishes no further coordinate
semantics, adequacy, role exhaustion or executable factorization result.

---

**Declared prerequisites**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Commit Group Quotient](commit-group-quotient.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Primary Effect Projection](primary-effect-projection.md) · [Realization Commit Groups](realization-commit-groups.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Semantic Executor State](semantic-executor-state.md) · [Visibility Snapshot](visibility-snapshot.md)

**Used as a prerequisite by**

[Exclusive-Component Closure](exclusive-component-closure.md) · [Six-Coordinate Irredundancy](six-coordinate-irredundancy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
