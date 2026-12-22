[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Resource Identity

## 1. Definition

A **resource** is a typed semantic object identified by a stable, opaque:

```text
ResourceId
```

For every resource identity `r`, the theory records a fixed resource type:

```text
type(r) ∈ ResourceType
```

unless a later explicit extension introduces identity-preserving type change.
The current theory introduces no such extension.

## 2. Identity stability

`ResourceId` answers:

```text
which semantic resource is this?
```

It does not answer:

```text
which revision is current?
who owns it?
where is it located?
what is its private content?
which occurrence produced it?
which observations mention it?
```

Those facts belong to separate objects.

A resource retains the same identity through identity-preserving revision
advances. A new `ResourceId` denotes a distinct resource even when the new
resource derives from an older one.

## 3. Kernel-visible structure and private content

The foundational resource object exposes only declared structural metadata such
as:

```text
identity
type
lifecycle state
revision metadata
```

Private resource content is not part of the root resource-identity record.

A system may execute private content transformations. ETC does not thereby make
the content globally visible or structurally inspectable.

## 4. Fresh identity

A new internal resource identity must be fresh in the current semantic episode:

```text
r_new ∉ Reg(Σ^-)
```

Freshness is typed. A fresh resource identity is not interchangeable with a fresh
capability, action occurrence, Gate occurrence, or observation identifier.

## 5. Identity is not ancestry

The following are independent questions:

```text
Does an output use a fresh ResourceId?
Does the output semantically derive from an input occurrence?
```

A fresh resource may have derivational predecessors.

An identity-preserving revision may have same-identity and cross-identity
predecessors.

Identity policy alone does not classify Create or Transform contribution.

## 6. Identity is not ownership

A `ResourceId` does not encode its owner.

Ownership is a state relation between a live resource identity and a locus.
Changing ownership does not change the resource identity.

Historical revisions of one identity are not separately live ownable resources.

## 7. Non-goals

This definition does not define:

```text
resource occurrence
revision succession
semantic ancestry
lifecycle transitions
ownership
locus
observation
resource authority requirements
```

Those are separate current-theory notes.

---

**Declared prerequisites**

None declared

**Used as a prerequisite by**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Unique Ownership](unique-ownership.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
