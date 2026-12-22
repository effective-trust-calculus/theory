[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Independent Commit Outcome Stability

## 1. Purpose

[Local Commit Determinacy](local-commit-determinacy.md) fixes the outcome of one Ready group at one fixed
semantic executor state. [Independent Commit Commutation](independent-commit-commutation.md) requires the
stronger fact that committing one independent Ready group does not change the
other group's outcome.

This lemma supplies that missing bridge directly. It does not infer outcome
stability from the conclusion of the commutation theorem and therefore removes
the circularity in the older three-case commutation proof.

**Scope.** The hypothesis is execution closure alone. That matches the scope of
[Local Commit Determinacy](local-commit-determinacy.md) and of the downstream consumers
[Terminal Outcome Partition Invariance](terminal-outcome-partition-invariance.md) and [Execution Confluence](execution-confluence.md), which
quantify over execution-prepared and execution-closed problems that need not be
pipeline-derived. This lemma therefore does not consume
[Layer E Fresh-Identity Support Stability](layer-e-fresh-identity-support-stability.md), which is stated over
pipeline-derived problems only and would narrow the result.

The result is deliberately about the group's **local terminal result**. When a
declared failure commits, the newly contributed `Phi_fail` blocking delta may be
smaller or differently partitioned if another failure has already committed.
That context-dependent closure delta is handled separately by
[Failure Closure Determinacy](failure-closure-determinacy.md) and is not part of the local outcome claimed
stable here.

## 2. Statement

Fix one execution-closed realized execution problem:

```text
X = (F, Sigma_0, Theta, Phi_fail),
```

one reachable semantic executor state `S_E`, and distinct executable groups
`q,r` such that:

```text
Ready_X(S_E,q);
Ready_X(S_E,r);
Ind_X(q,r).
```

Suppose `r` has one terminal semantic commit:

```text
S_E --r:o_r--> S_E^r,
```

where:

```text
o_r in { Success, DeclaredFailure(c_r) }.
```

Then:

### 2.1 Independent readiness persistence

```text
Ready_X(S_E^r,q).
```

### 2.2 Local terminal-result stability

There is a terminal semantic commit of `q` from `S_E` iff there is a terminal
semantic commit of `q` from `S_E^r`.

When these commits exist, they have the same local outcome:

```text
Success                 <-> Success
DeclaredFailure(c_q)    <-> DeclaredFailure(c_q)
```

with the same fixed success envelope or the same bounded local failure envelope
selected by `Theta(q)`, up to the support-preserving typed fresh-name variation
permitted by `X`.

The statement is symmetric in `q` and `r`.

## 3. Why `q` remains Ready

The commit of `r` cannot invalidate any clause of `Ready_X(S_E,q)`.

### 3.1 Pending status and failure closure

Before either commit, `q` is Pending because it is Ready.

A successful commit of `r` changes only `r` to Succeeded.

If `r` instead commits `DeclaredFailure`, `Phi_fail` may mark strict descendants
of `r` Blocked. Independence requires:

```text
q notin FailScope_r.
```

Therefore the failure step does not make `q` Failed or Blocked. `q` remains
Pending.

### 3.2 Quotient predecessors

Every strict quotient predecessor of `q` was Succeeded before `r` committed.
Since `q` and `r` are incomparable, `r` is not such a predecessor.
Terminal predecessor statuses do not revert, so the predecessor clause remains
satisfied.

### 3.3 Resource, capability, and carrier validity

`Read_q` contains the normative semantic locations used by `Theta(q)` and by the
fixed validity checks of the group. Independence gives:

```text
Write_r intersect Read_q = empty;
Cap_r intersect Cap_q = empty.
```

Hence `r` cannot overwrite a resource or semantic location required by `q`, nor
consume or relocate one of `q`'s reserved capability lines.

Fresh publication supports are disjoint. Delivery and presentation publications
have no recipient/source contract conflict, and the final independence clause
forbids a delivery, presentation, provenance, or authority obligation of `q`
from using `r`'s outcome.

Thus a carrier or support fact needed for `q` cannot be invalidated by the
independent commit. Any genuine use of a consequence produced by `r` would
instead be a normative read with a realized quotient dependency and the pair
would not satisfy `Ind_X`.

### 3.4 Atomic completeness

For an Atomic group, the represented all-or-nothing envelope required by
`Ready_X` is part of the same fixed contract/carrier support. An independent
commit cannot remove a required member without violating one of the read,
capability, delivery, or outcome-use exclusions above.

Therefore every readiness clause remains true and:

```text
Ready_X(S_E^r,q).
```

## 4. Why the local outcome is unchanged

Because `X` is execution closed, every fact permitted to affect `q`'s local
commit outcome is contained in:

```text
Sigma_0;
Theta(q);
the committed effects of strict quotient predecessors of q;
one fixed explicitly named external semantic input already included in X.
```

The commit of incomparable `r` changes none of those inputs:

```text
Sigma_0 is fixed;
Theta(q) is fixed;
external semantic inputs named by X are fixed;
r is not a quotient predecessor of q;
all previously committed predecessor effects remain committed.
```

The footprint clauses provide the local noninterference witness: `r` cannot
silently alter a mutable semantic location, capability line, fresh support,
carrier support, delivery obligation, or outcome-dependent fact that `q` is
permitted to consult.

Consequently `Theta(q)` receives the same complete represented outcome input at
`S_E` and at `S_E^r`.

[Local Commit Determinacy](local-commit-determinacy.md) makes the terminal result unique on those fixed
inputs. The private Action semantics is deterministic partial semantics, and the
Gate verdict and transaction binding were fixed upstream; therefore definedness
is stable as well as the terminal label. If the attempt terminates at one of the
two states, it terminates at the other with the same Success or
`DeclaredFailure(c_q)` result. If it has no terminal semantic result at one, the
unchanged fixed represented input cannot make it acquire a different terminal
result at the other.

Both commits are of the same group `q` under the same fixed `Theta(q)` on the
same represented input, so the comparison is covered by the typed fresh-name
quotient already supplied by [Local Commit Determinacy](local-commit-determinacy.md). Any remaining
spelling difference is only the support-preserving renaming already admitted by
the fixed contract. No separate scheduler-independence premise is required
here. □

## 5. Failure-closure boundary

For `DeclaredFailure(c_q)`, the theorem preserves:

```text
the failure class c_q;
the bounded local failure event family fixed by Theta(q);
the q-local capability and prospective-name disposition;
the failure-source identity of q.
```

It does **not** claim that the incremental blocking-record delta published by
`q` is byte-for-byte identical before and after an independent failure `r`.
For example, a shared descendant may already be Blocked when the second failure
commits.

The invariant object is the final source-indexed closure for the failure-source
set. Set-dependence, monotonicity, idempotence, and source preservation are the
job of [Failure Propagation Contract](failure-propagation-contract.md) and [Failure Closure Determinacy](failure-closure-determinacy.md).

This separation is why outcome stability is logically prior to, but narrower
than, full independent-commit commutation.

## 6. Corollaries

### 6.1 Success stability

If `q` has a terminal Success commit in either of the two states, it has Success
in the other.

### 6.2 Declared-failure stability

If `q` has terminal `DeclaredFailure(c)` in either state, it has the same
`DeclaredFailure(c)` in the other.

### 6.3 Adjacent-swap applicability

Suppose one serialization exists:

```text
S_E --q:o_q--> S_E^q --r:o_r--> S_E^{qr}
```

with `q` and `r` simultaneously Ready and independent at `S_E`.

Applying this lemma first backward to `r` across the `q` commit and then forward
to `q` across the `r` commit proves that the opposite serialization has the same
per-group local outcomes:

```text
S_E --r:o_r--> S_E^r --q:o_q--> S_E^{rq}.
```

No execution-totality premise is required. Full equality of the final semantic
state and causal event structure is then exactly the remaining content of
[Independent Commit Commutation](independent-commit-commutation.md).

## 7. Non-results

This lemma does not prove:

```text
that every Ready group terminates;
that arbitrary incomparable groups are independent;
that independent failures have identical incremental blocking deltas;
that implementation logs are equal;
that derived visibility availability is mutable execution state;
that arbitrary alpha-isomorphic executor states have equal outcomes.
```

It proves only the local stability needed for lawful independent serialization:
once two Ready groups satisfy the complete `Ind_X` contract, committing either
one cannot change whether the other succeeds, fails with a particular declared
failure, or lacks a terminal semantic result.

---

**Declared prerequisites**

[Execution Footprint and Independence](execution-footprint-and-independence.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Failure Closure Determinacy](failure-closure-determinacy.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Ready Commit Group](ready-commit-group.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Executor State](semantic-executor-state.md)

**Used as a prerequisite by**

[Independent Commit Commutation](independent-commit-commutation.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
