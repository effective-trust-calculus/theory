[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Typed Semantic Executor State Equivalence

## 1. Purpose

Layer E needs an intermediate-state quotient, not only a final trace quotient.
Independent commits may reach states that differ in permitted fresh spelling,
yet later semantic execution must be able to continue from either presentation.

This definition fixes the exact same-problem relation used by local commutation
and transition equivariance.

## 2. Outcome-relevant execution capsule

Fix one execution-closed realized execution problem:

```text
X = (F, Sigma_0, Theta, Phi_fail).
```

For a reachable semantic executor state `S_E` and a Pending executable group
`q`, write:

```text
Cap_X(S_E,q)
```

for the complete represented value-bearing input capsule that `Theta(q)` is
permitted to consult. By execution closure it is assembled only from:

```text
Sigma_0;
the fixed Theta(q) contract and immutable parameters;
committed effects of strict quotient predecessors as presented in S_E;
fixed explicitly named external semantic inputs already included in X.
```

The capsule includes the exact typed semantic roles and representation systems
through which those values are presented. It contains no scheduler, worker,
queue, memory-address, retry, or undeclared ambient input.

## 3. Typed state correspondence

For two reachable semantic executor states of the same fixed `X`, write:

```text
S_E ~=_state[rho] S_E'
```

when `rho` is one support-preserving many-sorted typed correspondence satisfying
all clauses below.

### 3.1 Fixed problem structure

`rho` fixes every identity literally fixed by `X`, including:

```text
CommitGroupIds;
ActionOccurrenceIds;
BoundaryTxnPlanIds;
Pattern positions;
GateKeys and GateEvaluationIds;
pre-existing ResourceIds and CapabilityIds fixed by X;
any admission/realization-reserved identity that Theta names literally.
```

Only representation-permitted support not fixed by the problem may be renamed.

### 3.2 Status, reservation, and claim structure

For every executable group `q`, the two states have the same semantic status,
with the same declared failure class where applicable. Reservation ownership,
capability assignment, resource claims, and prospective-name claims correspond
under `rho`.

### 3.3 Semantic state relations

`rho` preserves every represented semantic relation currently present, including
as applicable:

```text
resource liveness, revision, ownership, V and D_res incidence;
committed occurrence-indexed private content Sigma_C(rho) and its exact output
  source identity, preserving its declared typed representation equivalence;
capability state, authority, provenance, and locus incidence;
projection, observation, carriage, delivery, crossing, record, and attestation roles;
committed event roles and causal incidence;
source-indexed failure and blocking records.
```

Implementation-only worker, queue, cache, memory, retry, and log identities are
not members of the relation.

### 3.4 Pending-capsule compatibility

For every Pending group `q`, the extracted capsules correspond under the exact
representation system declared by the complete `Theta(q)` contract:

```text
Cap_X(S_E,q) ~=_Cap_q Cap_X(S_E',q).
```

This clause is where execution closure's representation-compatible binding law
becomes operational. Corresponding producer results must remain corresponding
when they enter a later consumer capsule. For a prospective Fresh-to-Borrow
binding, the unresolved typed predecessor reference is part of the fixed
contract before producer Success; upon successful publication, any presented
value is the exact committed `Sigma_C(rho)` at that source occurrence. Two
states cannot be considered equivalent if those values fail the corresponding
semantic representation equivalence. The correspondence may rename only
representation-permitted value support; it may never rematch a different
producer occurrence or change a pending/committed source into the other.

## 4. Equivalence laws

For one fixed execution-closed `X`, forgetting the witness index yields an
equivalence relation on reachable semantic executor states.

Reflexivity uses identity correspondences. Symmetry uses inverse typed support
maps and symmetry of each declared semantic representation equivalence.
Transitivity composes the support maps; representation-compatible bindings and
transitivity of the declared value equivalences preserve every Pending capsule.

Raw equality implies typed state equivalence, but the converse need not hold.

## 5. Anti-collapse boundary

Typed semantic executor-state equivalence may not rename or erase:

```text
a protected identity fixed by X;
a CommitGroupId or semantic origin;
a semantic status or failure class;
resource lineage or authority provenance;
a Gate/boundary binding;
a disclosure, delivery, or observation role;
a value distinction that a downstream semantic contract declares meaningful.
```

It quotients only exact representation differences already declared irrelevant
by the semantic interfaces of `X`.

## 6. Role in execution theory

[Independent Commit Commutation](independent-commit-commutation.md) closes its local square in this relation.
[Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) proves that this relation is a
congruence for subsequent semantic commits. Together those results justify
whole-schedule adjacent exchange without requiring literal raw-state equality.

## 7. Fixed scoped-identity fields

The fixed problem structure includes every `GateEvaluationRef`, prospective `GateCrossingId`, `GateAttestationPlanRef`, and `GateAttestationObsIdPlan` supplied by the realized problem, and every other member of each `GateProspectiveIds(b)` (Boundary Transaction Envelope §10.4). Executor-state equivalence cannot reallocate, fuse, split, or rebind those protected identities/references.

A pending/committed event role may have its own event identity, but publication of a Gate-attestation Observation role must use the exact pre-owned prospective Observation identity fixed in the problem.

---

**Declared prerequisites**

[Episode Scope](episode-scope.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Realized Execution Problem](realized-execution-problem.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Semantic Executor State](semantic-executor-state.md) · [Semantic Representation Naturality](semantic-representation-naturality.md)

**Used as a prerequisite by**

[Independent Commit Commutation](independent-commit-commutation.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Prospective Binding Execution Adequacy](prospective-binding-execution-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
