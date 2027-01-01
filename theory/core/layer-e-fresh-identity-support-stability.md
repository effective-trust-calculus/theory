[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Layer E Fresh-Identity Support Stability

## 1. Purpose

Current Layer E permits representation-level variation in some fresh identifier
spellings, but it does not permit the scheduler to create new semantic identity
roles or to decide which protected identity a successful or failed commit means.

This lemma derives that fact from the reconstructed contract pipeline rather than
adding a new executor extensionality premise.

## 2. Statement

Fix one well-formed pipeline-derived realized execution problem:

```text
X = (F, Sigma_0, Theta, Phi_fail)
```

and one executable group `q`. For either declared outcome of `Theta(q)`, the
typed **semantic identity-support family** that Layer E may publish is fixed by
`X`, the admitted/realized origin of `q`, and the selected outcome.

Consequently, two valid semantic realizations of that one fixed commit may differ
in raw fresh spelling only where the fixed contract already permits a
support-preserving typed renaming. They may not differ in:

```text
identity sort;
publication role;
admitted or realized origin;
resource-lineage incidence;
capability-provenance incidence;
BoundaryTxnPlan / Gate-crossing binding;
Observation Artifact or delivery binding;
event-role identity support;
failure / blocking source support;
cardinality of independently usable semantic identities.
```

In particular, scheduler history, worker identity, queue order, batching,
wall-clock timing, retry history, or raw allocation order cannot select a
different semantic identity-support family.

## 3. Identity channels fixed before or by the commit contract

For pipeline-derived `X`, every executable group has one admitted/realized
origin and `Theta(q)` agrees exactly with that origin and its realization
footprint.

The current identity channels are therefore fixed as follows.

### 3.1 Ordinary Action Occurrence identities

Admission creates the `ActionOccurrenceId` and instantiates the occurrence
contract before Layer E. Planned resource outputs, planned authority mutations,
projection plans, auxiliary plans, and their typed incidence belong to that
retained contract.

Fresh output identities may be allocated during admission, but planning them
does not make them live. Layer E only publishes the already planned semantic
role on Success.

### 3.2 Boundary identities

A `BoundaryTxnPlanId` and its complete Gate-native prospective identity family
`GateProspectiveIds(b)` ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §10.4) are staged
during successful Gate admission: the crossing-name claim, each structural-record
identity, each Gate delivery identity and each boundary capability-output
`CapId`. Successful atomic commitment publishes each reserved value through its
one source-owned success role, the crossing claim as the transaction's
`GateCrossingId`. Layer E does not choose a different identity from scheduler
context. Identities of contained ordinary occurrences belong to §3.1.

### 3.3 Auxiliary-record identities

For every admitted auxiliary slot `z`:

```text
AuxRef(tau,z) = (tau,z).
```

The record identity is structural and fixed before execution.

### 3.4 Semantic event identities

[Commit Contract Event Schema](commit-contract-event-schema.md) fixes one finite role-key family for `q`.
Committed semantic event identities are keyed by:

```text
(q, RoleKey)
```

plus only typed fresh support explicitly declared by the contract. Runtime log
order, worker identity, or batching does not create a second semantic event
identity scheme.

### 3.5 Any remaining permitted fresh support

[Realized Execution Problem](realized-execution-problem.md) requires `Theta(q)` to fix the fresh-name and
identity-publication policy. [Semantic Commit Step](semantic-commit-step.md) permits any otherwise
execution-created auxiliary identifier only when it is structurally determined
or explicitly support-preserving under typed alpha-equivalence; it may not be
scheduler-derived.

Thus an implementation-level allocator may choose a different raw spelling only
inside an equivalence already authorized by the fixed semantic contract.

## 4. Proof

> **Proof**
> `X` is pipeline-derived, so the executable-group origin and `Theta(q)` are
> inherited from one admitted Layer K result through a realization-sound Layer R
> construction. `Realized Execution Problem` makes `Theta(q)` complete for
> fresh-name and identity-publication policy and forbids an executor from adding
> undeclared semantic inputs, effects, failures, or publications.
>
> For an ordinary group, `Action Occurrence` fixes the dynamic occurrence and
> admitted planned identity-bearing effects before Layer E. For an Atomic Gate
> group, `Boundary Transaction Envelope` fixes the transaction identity and
> its complete prospective identity family `GateProspectiveIds(b)` before Layer E. `Semantic Commit Step` then
> publishes exactly the selected fixed success or declared-failure envelope and
> explicitly forbids scheduler-derived execution-created identifiers. Finally,
> `Commit Contract Event Schema` fixes the semantic publication-event identity
> by `(q,RoleKey)` plus only contract-declared typed fresh support.
>
> [Realization Commit Groups](realization-commit-groups.md) gives the current executable-origin exhaustion: Independent groups arise from one unenclosed Action Occurrence and Atomic groups from one Boundary Transaction Envelope, under the scope rider of section 5. Together with the fixed `Phi_fail` record channel, these cases exhaust the current executable-origin and semantic-publication
> channels. Therefore scheduler or implementation history has no remaining
> semantic identity channel through which it could change the typed support
> family. Where the contract permits raw fresh spelling variation, only the
> stipulated support-preserving typed renaming remains. □

## 5. Scope rider on origin exhaustion

Commit-group origin exhaustion is scoped to canonical realization under the
current Pattern grammar, in the same terms as
[Aggregate Generator Projection](aggregate-generator-projection.md) section 2.1:

> A later extension introducing a third executable-group origin must revise this
> reconstruction explicitly; it may not reinterpret one of the two present
> clauses.

The identity-channel census of section 3 is complete only relative to that
scope. A third executable-group origin would require a fresh census before this
lemma could be reasserted.

## 6. Consequences and limits

The result proves a scheduler-independence property of **identity support**. It
does not claim that arbitrary alpha-isomorphic executor states automatically
have the same readiness or private semantic outcome. Such a stronger transition
equivariance theorem would require an explicit extensionality premise and is not
asserted here.

This is the identity-side fact used when commuting independent steps: adjacent independent
serialization cannot acquire a new semantic distinction merely because raw
fresh names were allocated in a different implementation order.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Realization Commit Groups](realization-commit-groups.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Commit Step](semantic-commit-step.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
