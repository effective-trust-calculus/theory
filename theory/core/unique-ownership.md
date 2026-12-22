[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Unique Ownership

## 1. Axiom

In every committed ETC semantic state, each live internally represented ownable
object has exactly one owner locus.

The ownable objects are:

```text
live resource identities at their current occurrences
live capability tokens that are Available or Reserved
```

Write:

```text
owns_Σ(λ,x)
```

for the ownership relation.

Then:

```text
∀x ∈ Ownable(Σ) . ∃! λ . owns_Σ(λ,x)
```

## 2. Resources

Ownership applies to the stable live resource identity at its current occurrence.

Earlier historical occurrences are not separately live ownable copies.

A version advance replaces the current occurrence associated with the same owned
identity. It does not duplicate ownership.

## 3. Capabilities

One live capability token has one owner locus.

Copying token metadata does not copy the capability.

Two independently usable tokens require two distinct `CapId`s with separately
valid provenance.

## 4. Reservation does not change ownership

A capability may move from:

```text
Available
```

to:

```text
Reserved(reservation_id)
```

while remaining owned by the same locus during staging.

Reservation creates an exclusive use claim. It does not create another owner.

## 5. Atomic transitions

A later semantic transition may move ownership or replace one ownable object with
another.

The transition must map one valid committed state to another valid committed
state.

Implementation-internal transient representations do not license two committed
owners.

## 6. External objects

An object outside the represented ETC state need not have an internal owner.

When it is provisioned or received into ETC state, the admission or boundary rule
must assign exactly one internal owner locus.

## 7. Consequences

Unique ownership forbids:

```text
simultaneous conflicting resource mutation
capability-token cloning
one live object being independently controlled from several loci
ownership inferred from mere visibility or ancestry
```

It does not forbid:

```text
several observations about one object
several descendants of one resource occurrence
several historical revisions of one ResourceId
several loci knowing that one object exists
```

---

**Declared prerequisites**

[Capability Token](capability-token.md) · [Locus](locus.md) · [Resource Identity](resource-identity.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md)

**Used as a prerequisite by**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Committed Admission State Capability Separation](committed-admission-state-capability-separation.md) · [ETC-Valid Executor](etc-valid-executor.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Linear Use Discipline](linear-use-discipline.md) · [Local Capability Context](local-capability-context.md) · [Ordinary Resource Locality](ordinary-resource-locality.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Routing Reification](routing-reification.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
