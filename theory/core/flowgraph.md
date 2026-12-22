[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# FlowGraph

## 1. Definition

A **FlowGraph** is the finite typed directed multigraph produced by valid Layer R
realization.

Write:

```text
F = (
  N,
  E,
  tail,
  head,
  kind_N,
  kind_E,
  origin_N,
  origin_E,
  src_N,
  loc_N,
  commit_N,
  edge_class,
  Carries,
  ann
)
```

where all sets and indexed families are finite.

## 2. Identities

```text
N:
  finite NodeId family

E:
  finite EdgeId family

tail, head : E -> N:
  directed endpoint maps
```

FlowGraph is a multigraph: several typed edges may have the same endpoints.

`NodeId` and `EdgeId` are representation identities. They are not semantic
resource, capability, occurrence, Gate, or observation identities.

## 3. Node and edge kinds

`kind_N` takes values from [FlowGraph Node Families](flowgraph-node-families.md).

`kind_E` and `edge_class` satisfy [FlowGraph Edge Semantics](flowgraph-edge-semantics.md).

Every node and edge has exactly one recognized primary kind and every required
projection classifier is total.

## 4. Origin maps

`origin_N` and `origin_E` point to admitted sources such as:

```text
ActionOccurrenceId
BoundaryTxnPlanId
GateEvaluationId
Pattern position
resource or capability role
structural constructor witness
```

No graph element is semantically originless unless its kind is an explicitly
ratified representation-only structure derived from named origins.

## 5. Locus footprints

```text
loc_N(n) ⊆ Λ
```

is finite.

Ordinary semantic nodes have one locus. A BoundaryCommit node has its declared
presenting and receiving loci. Purely structural nodes may have a derived finite
footprint or none.

Locus annotations come from admitted structure. They are not inferred from graph
reachability.

## 6. Commit groups

`commit_N` assigns every execution-relevant node to a group from
[Realization Commit Groups](realization-commit-groups.md).

Commit-group identity and dependency edges are separate structures.

## 7. Edge projections

The canonical graph views include:

```text
F_all      = (N,E)
F_dep      = (N,E_dep)
F_internal = (N_int,E_internal)
F_boundary = (N,E_boundary)
F_info     = (N,E_info)
F_struct   = (N,E_struct)
F_journal  = (N,E_journal)
```

No theorem may quantify over bare `F_all` reachability when it intends one of
these narrower relations.

## 8. Potential semantic structure

A FlowGraph says:

```text
these admitted semantic plans, dependencies, carrier paths,
transaction groups, and boundary cuts are ready for Layer E
```

It does not say that they succeeded.

A Successful Gate Crossing, committed resource derivation, or spent capability
appears only after the corresponding semantic execution commits.

## 9. Acyclicity scope

The dependency projection must be acyclic:

```text
F_dep is a finite DAG
```

The full representation graph need not be acyclic because structural or journal
indexes may contain relations irrelevant to semantic prerequisite order.

## 10. Formal-model completeness

A complete FlowGraph contains every semantic dependency and typed carriage step
that Layer E or later privacy reasoning is permitted to use.

This is completeness of ETC's represented semantic model. It is not a claim that
an implementation has no unmodeled physical side channels.

## 11. Not an execution trace or log

FlowGraph is not:

```text
a Pattern
a staged admission ledger
a completed semantic trace
a scheduler order
a runtime log
a proof transcript
```

It is the fixed realized problem structure consumed by later execution theory.

---

**Declared prerequisites**

[FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [FlowGraph Node Families](flowgraph-node-families.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Realization Commit Groups](realization-commit-groups.md) · [Realization Footprint](realization-footprint.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

**Used as a prerequisite by**

[Action Occurrence Realization](action-occurrence-realization.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Commit Group Quotient](commit-group-quotient.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Internal Semantic Projection](internal-semantic-projection.md) · [Typed FlowGraph Isomorphism](typed-flowgraph-isomorphism.md) · [Visibility Snapshot](visibility-snapshot.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
