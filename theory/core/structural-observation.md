[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Structural Observation

## 1. Definition

A **structural observation** or `S-Obs` is an Observation Artifact whose payload
records a bounded fact about committed ETC structure without intentionally
projecting hidden semantic content.

Examples include:

```text
an ActionOccurrence committed
a resource lifecycle disposition committed
a declared D_res incidence committed
a Gate crossing committed
a Boundary Transaction committed or aborted
a typed failure class occurred
```

Only fields permitted by the corresponding record schema are included.

## 2. Commitment requirement

A structural observation about successful effect `x` may be produced only after
that effect has semantically committed.

Layer K admission and Layer R realization may plan the record. They do not create
the successful `S-Obs`.

A failure or abort may produce its own separately typed structural observation
when the contract declares one.

## 3. Structural payload

A structural payload may include bounded references such as:

```text
origin identity
source Pattern position
locus
committed outcome class
typed resource occurrence references
typed relation tags
commit-group reference
```

It does not automatically include:

```text
private resource content
full capability chains
hidden witness material
obligation bodies
undeclared intermediate values
implementation logs
```

## 4. Record schema

Every structural observation kind has a finite record schema fixing the complete
payload class before execution.

Runtime success does not create an open-ended logging permission.

## 5. Production does not imply global visibility

An `S-Obs` is produced at a declared locus or boundary interface and receives an
availability policy.

It is not automatically available to:

```text
every node in the same FlowGraph
every locus in the same realized domain
every participant in the same implementation
```

Availability is governed by [Local View Availability](local-view-availability.md) and [Typed Delivery](typed-delivery.md).

## 6. S-Obs is not P-Obs

An `S-Obs` records a bounded structural fact.

A [Classified Projection Observation](classified-projection-observation.md) intentionally discloses a declared
semantic view.

Accumulating many structural observations does not silently synthesize a
classified projection that no contract produced.

## 7. Trace and log distinction

A semantic trace may contain the committed event from which an `S-Obs` is
produced.

An implementation log may record related operational data.

Neither object is automatically identical to the observation artifact.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Classified Projection Observation](classified-projection-observation.md) · [FlowGraph Node Families](flowgraph-node-families.md) · [Local View Availability](local-view-availability.md) · [Observation Artifact](observation-artifact.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Delivery](typed-delivery.md)

**Used as a prerequisite by**

[Bounded Boundary Record](bounded-boundary-record.md) · [Ordinary Effect Visibility Locality](ordinary-effect-visibility-locality.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
