[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Episode Scope

## 1. Definition

An **episode** is one represented admission/execution episode whose dynamic names are allocated inside one fixed nominal scope.

Each such episode has one semantic identity:

```text
η : EpisodeId.
```

`EpisodeId` is a nominal identity. It is not a timestamp, sequence number, authority token, trust root, visibility fact, or capability.

## 2. Equality and separation

Within one represented semantic history, distinct represented episodes have distinct `EpisodeId`s. No global namespace or cross-deployment uniqueness is required.

Equality of raw local identifiers from two distinct episodes has no cross-episode identity force.

## 3. Episode-local identifiers

A dynamic identifier declared episode-local is interpreted in the fiber of its owning episode. In particular, a Gate evaluation local name has the form:

```text
e : GateEvaluationId[η]
```

when its episode is `η`.

Persistent cross-episode designation carries the episode scope together with the local name; the scope is never reconstructed from the bare local spelling.

## 4. Non-authority and non-disclosure

Episode identity creates no authority, evidence, Gate verdict, committed fact, delivery, Base fact, local availability, or source-context disclosure.

## 5. Representation transport

A lawful typed representation correspondence may rename raw `EpisodeId` spellings provided it preserves episode incidence, separation, and every scoped dynamic reference. It may not fuse or split represented episodes.

## 6. No implicit temporal order

`EpisodeId` carries no global order. Any well-founded earlier/later relation is owned by the protocol or theorem that supplies it, such as the concrete episode positions of a fixed [Frozen Episode Protocol](frozen-episode-protocol.md).

---

**Declared prerequisites**

None declared

**Used as a prerequisite by**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Bounded Boundary Record](bounded-boundary-record.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Canonical Realization](canonical-realization.md) · [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) · [Complete Admission Frame](complete-admission-frame.md) · [Declared Admission Evidence Support](declared-admission-evidence-support.md) · [Declared Episode Carry](declared-episode-carry.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Gate Attestation](gate-attestation.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Query Transport Realization](gate-query-transport-realization.md) · [Logical Gate Query Family](logical-gate-query-family.md) · [Logical Gate Query Occurrence](logical-gate-query-occurrence.md) · [Obligation Truth Layers](obligation-truth-layers.md) · [Query Instrumentation Finiteness and Canonicity](query-instrumentation-finiteness-and-canonicity.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Admission Equivalence](typed-admission-equivalence.md) · [Typed Attestation Requirement](typed-attestation-requirement.md) · [Typed Semantic Executor State Equivalence](typed-semantic-executor-state-equivalence.md) · [Within-Episode Attestation Independence](within-episode-attestation-independence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
