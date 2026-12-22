[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Locus

## 1. Definition

A **locus** is a stable semantic position at which ETC evaluates local ownership,
availability, admission, and occurrence effects.

Write:

```text
λ ∈ Locus
```

A locus is an opaque structural identifier at the foundational layer.

## 2. What a locus indexes

A locus may index:

```text
ownership of live resources and capabilities
local capability availability
the location of an ordinary action occurrence
the source or destination interface of a later boundary transaction
local observation delivery
```

Not every later object uses every one of these roles.

## 3. A locus is not an implementation identity

A locus is not inherently:

```text
a person
an account
a process
a thread
a machine
a service instance
a memory address
a queue
a FlowGraph NodeId
```

A realization may map loci to such structures. The mapping does not define the
semantic locus.

## 4. Structural origin is downstream

A later Pattern theory will assign loci from stable structural positions.

A later realization theory will project one semantic locus through a primary
occurrence witness and any typed satellite records.

Those constructions refine this definition. They are not prerequisites for it.

## 5. Locality

An ordinary action occurrence has one ordinary locus:

```text
loc(τ) = λ
```

Its ordinary resource input-output derivation is local to that locus.

A Gate or boundary transaction may relate interfaces associated with distinct
loci. That boundary structure is defined later and must not be simulated as one
ordinary local action.

## 6. Locus and ownership

A locus may own a live resource identity or capability token only through the
state relation defined by [Unique Ownership](unique-ownership.md).

The bare existence of a locus grants no authority and reveals no resource
content.

## 7. Locus and global state

A fact may exist somewhere in the represented system without being locally
available at a particular locus.

Canonical rule:

```text
global existence
  does not imply
local possession, authority, or visibility
```

---

**Declared prerequisites**

None declared

**Used as a prerequisite by**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Authority Comparison Frame](authority-comparison-frame.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Capability Token](capability-token.md) · [Declared Admission Evidence Support](declared-admission-evidence-support.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [FlowGraph Node Families](flowgraph-node-families.md) · [Gate Obligation Opacity](gate-obligation-opacity.md) · [Gate Schema](gate-schema.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Local Admission Comparison View](local-admission-comparison-view.md) · [Local Capability Context](local-capability-context.md) · [Local View Availability](local-view-availability.md) · [Observation Artifact](observation-artifact.md) · [Ordinary Resource Locality](ordinary-resource-locality.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Realized Domain](realized-domain.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md) · [Unique Ownership](unique-ownership.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
