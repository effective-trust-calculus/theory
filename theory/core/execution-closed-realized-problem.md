[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Execution-Closed Realized Problem

## 1. Execution closure

A raw well-formed realized execution problem `X` is **execution closed** when every
fact allowed to affect one commit-group outcome is contained in:

```text
Sigma_0
the group's Theta contract
the committed effects of quotient predecessors
a fixed explicitly named external semantic input already included in X
```

No outcome may depend on:

```text
scheduler history
worker identity
wall-clock time not represented in X
retry count
mutable hidden service state
queue order
memory address
ambient files or network responses
```

## 2. Semantic representation closure

Execution closure includes **representation closure**. For every executable group
`q`, the complete outcome-bearing portion of `Theta(q)` declares an exact
semantic representation system and is representation-natural in the sense of
[Semantic Representation Naturality](semantic-representation-naturality.md).

Thus, when two complete represented input capsules differ only by a permitted
support-preserving typed representation correspondence:

```text
definedness is the same;
Success corresponds only to Success;
DeclaredFailure(c) corresponds only to the same DeclaredFailure(c);
value-bearing result roles correspond;
new permitted fresh support admits an extension of the input correspondence.
```

In particular, an outcome may not branch on representation-only fresh-name
spelling, serialization order, pointer identity, map iteration order, or another
field erased by the declared quotient. If such a value is intended to influence
semantics, it must instead be declared as semantic input and is not renamed away.

For an ordinary Action group, a well-formed [ActionSpec Semantic Contract](actionspec-semantic-contract.md)
supplies this law for its private semantics and the closed commit contract must
preserve it.

For an Atomic Boundary group, naturality is a property of the **complete
group-level `Theta(q)`**, including any value-dependent transaction checks,
failure resolver, success assembler, and boundary-private fixed inputs.
Naturality of contained ActionSpecs alone does not discharge this obligation. A
static [Boundary Transaction Envelope](boundary-transaction-envelope.md) may remain agnostic about the private
coordinator, but an execution problem is not execution closed until the assembled
Atomic contract carries the required group-level witness.

Every represented value-bearing producer-to-consumer binding in `X` is also
representation compatible in the sense of [Semantic Representation Naturality](semantic-representation-naturality.md). Thus a support/value correspondence published by one group remains
a valid correspondence when that value enters the outcome-relevant capsule of a
later group. A binding that needs an erased representation detail must promote
that detail to declared semantic data instead of consuming it through the
quotient.

This clause does not expose opaque private values. It constrains only which
representation distinctions an opaque contract may treat as semantically
meaningful.

## 3. Determinate outcome

For every reachable semantic executor state in which group `q` is ready,
`Theta(q)` determines at most one of:

```text
Success(success envelope)
DeclaredFailure(failure class, bounded failure envelope)
```

up to the exact result representation equivalence declared by the contract,
including its typed fresh-name support correspondence.

An opaque internal computation whose outcome is not fixed by explicit semantic
inputs and their declared representation classes is outside execution closure.

## 4. Totality

A commit contract is **total** when its normative transition terminates in finite
time with Success or DeclaredFailure for every reachable ready state.

An execution-closed problem is **execution total** when every executable group
has a total commit contract.

## 5. Gate boundary

Gate evaluation is already fixed upstream. A Boundary Transaction may still fail
its declared atomic commit checks, but may not acquire a new obligation verdict
from undeclared execution-time state. Its complete group-level outcome semantics
must satisfy the representation-closure clause of section 2.

## 6. Opaque systems

Opaque computation may participate in a current execution problem only through:

```text
an explicit fixed input
an already accepted bounded boundary result
a deterministic representation-natural contract over represented inputs
```

Execution closure does not claim canonicity for the hidden interior of an opaque
service. It requires only that the represented semantic boundary be a function of
its declared semantic inputs rather than of representation detail that ETC has
chosen to quotient.

---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Admission Determinism](admission-determinism.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Representation Naturality](semantic-representation-naturality.md)

**Used as a prerequisite by**

[ETC-Valid Executor](etc-valid-executor.md) · [Execution Confluence](execution-confluence.md) · [Fair Termination for Total Problems](fair-termination-for-total-problems.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Independent Commit Outcome Stability](independent-commit-outcome-stability.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Pipeline Execution Preparedness](pipeline-execution-preparedness.md) · [Pipeline Readiness Completeness](pipeline-readiness-completeness.md) · [Prospective Binding Execution Adequacy](prospective-binding-execution-adequacy.md) · [Routing Reification](routing-reification.md) · [Terminal Outcome Partition Invariance](terminal-outcome-partition-invariance.md) · [Typed Semantic Executor State Equivalence](typed-semantic-executor-state-equivalence.md) · [Within-Episode Attestation Independence](within-episode-attestation-independence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
