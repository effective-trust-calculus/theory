[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Typed FlowGraph Isomorphism

## 1. Definition

Let `F` and `F'` be well-formed FlowGraphs realizing either

```text
one admitted structure, or
two admitted structures related by an authorized upstream correspondence
  (§3, TFI-AUTH).
```

In the second case the isomorphism is relative to that correspondence: its
component on semantic identities is the correspondence itself, and every other
preserved item of §2 is compared after transport by it.

A **typed FlowGraph isomorphism** consists of bijections:

```text
α_N : N -> N'
α_E : E -> E'
α_CG : CommitGroupId -> CommitGroupId'
```

plus typed fresh-name bijections for representation-only planned names where
needed.

**SQ6-T2 proof-context precision.** In claims involving pipeline-derived graphs, strict typed FlowGraph isomorphism compares graphs in one exact selected profile instance (or an independently specified typed transport, not provided by SQ6). It does not erase or identify unequal `RTypingCert` profile references merely because both carriage relations are empty. Exact admitted origins, graph keys and committed core identities remain separately required.

## 2. Preserved structure

The bijections preserve:

```text
edge endpoints
node and edge kinds
origin identities
Pattern source positions
locus footprints
commit-group modes and membership
dependency, internal, boundary, structural, and journal classifiers
Carries labels and carrier-view types
entry and exit frontiers
complete realization footprints
exact GateEvaluationRef incidence
GateAttestationPlanRef / GateAttestationObsIdPlan incidence where present
GateProspectiveIds(b) incidence of every boundary transaction (Boundary Transaction Envelope §10.4)
```

**Empty-position footprint entries (TFI-EMPTY).** The complete-realization-
footprint clause compares the footprint index modulo one thing only: whether an
origin or side-table entry was materialized at an Empty structural position at
which the realization allocates no node and no edge ([Canonical Realization](canonical-realization.md)
§4; [Reference Realization Existence](reference-realization-existence.md) §3.4). Whether such an entry is present
follows the empty-child presentation of the admitted structure, which
[Typed Admission Equivalence](typed-admission-equivalence.md) §8 classifies as a non-semantic presentation
normalization.

The normalization:

```text
removes no source position from the compared Pattern structure, and ignores no
  source-coverage, origin or obligation datum other than that presence;
compares every other footprint entry exactly, including Choice position and
  selected index, Parallel correspondence, and Gate manifest, placement and
  capability-mutation entries;
does not apply where a realization frame hosts a node or edge at an Empty
  position; such graphs are compared without it.
```

A consumer that claims invariance under typed FlowGraph isomorphism must factor
through this normalized footprint projection: it may not distinguish two
realizations solely by whether such an entry was materialized.

**SQ6-A+ index boundary.** This strict isomorphism is typed
relative to a single fixed carriage-typing interpretation `P_R` for both
realizations. It preserves every used `γ : CarriageItem_(P_R)` and its exact
`view_(P_R)(γ)` meaning. It does **not** convert a graph typed under `P_R`
into a graph typed under a distinct `Q`; such a claim requires an independently
specified typed transport and cannot follow from equal graph shape, display
strings or a disclosure-comparison witness `δ_V`. This distinction applies
even when the graphs have no information-active edges: absence of edges does
not identify their realization-frame parameters.

## 3. Semantic identities

The isomorphism does not rename fixed admitted identities such as:

```text
ActionOccurrenceId
GateKey
GateEvaluationRef (including its episode/local-evaluation incidence)
BoundaryTxnPlanId
ResourceId and existing revision
CapId
Pattern position
requirement-slot instance
```

unless an authorized upstream correspondence supplies the bijection
(TFI-AUTH). The authorized correspondences are:

```text
typed admission equivalence (Typed Admission Equivalence), for fresh
  semantic names;
a declared typed identity correspondence between two admitted results that may
  also rename committed or pre-existing identities, provided it fixes
  constructor tags, structural positions, GateKeys, requirement-slot identities,
  every non-identity value and the selected VProfileRef(P_K) with its VStatic
  witness, and carries every retained contract, plan and ledger family fieldwise
  together with the admitted-structure data of Typed Admission Equivalence §8.
```

See [Typed Admission Equivalence](typed-admission-equivalence.md).

In either case the semantic-identity component of the graph isomorphism is the
upstream correspondence itself; the graph isomorphism adds no renaming of
semantic identities of its own.

For a scoped Gate evaluation reference, any authorized upstream renaming transports the `EpisodeId` and episode-local `GateEvaluationId` components together. The FlowGraph isomorphism may not preserve only the local spelling while changing or erasing its episode incidence.

## 4. Packaging freedom

A looser implementation correspondence may quotient representational satellite
packaging only after proving that the quotient preserves the complete
`RFoot` index and every required graph projection.

That quotient is not this strict graph isomorphism.

## 5. Not ordinary graph isomorphism

Ordinary directed graph isomorphism is insufficient because it may ignore:

```text
origin
locus
commit groups
edge semantics
carrier labels
Gate cuts
```

Typed isomorphism preserves the semantic interface required downstream.

---

**Declared prerequisites**

[FlowGraph](flowgraph.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Realization Commit Groups](realization-commit-groups.md) · [Realization Footprint](realization-footprint.md)

**Used as a prerequisite by**

[Canonical Realization Uniqueness](canonical-realization-uniqueness.md) · [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) · [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
