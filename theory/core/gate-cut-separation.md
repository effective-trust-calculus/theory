[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Gate-Cut Separation

## 1. Typed dependency cut decomposition

Let `F` be a well-formed FlowGraph. Define the three typed dependency families:

```text
E_int
  from Internal Semantic Projection;

E_ctl
  = { e in E_dep | kind(e) in {ControlDependency, CommitDependency} };

E_boundary
  = { e in E_dep | Boundary(e) }.
```

See [Internal Semantic Projection](internal-semantic-projection.md).

Then:

```text
E_dep
  =
E_int disjoint-union E_ctl disjoint-union E_boundary.
```

This is the **typed dependency cut decomposition** of the current Core FlowGraph.

## 2. Proof

[FlowGraph Edge Semantics](flowgraph-edge-semantics.md) gives a total classifier for every recognized
dependency kind. Every current dependency kind is either:

```text
Internal;
ControlDependency / CommitDependency;
or Boundary.
```

The three cases are pairwise disjoint in the current kind table: every
Internal-classified dependency kind is distinct from `ControlDependency` and
`CommitDependency`, and both are distinct from every Boundary-classified kind. F-WF15 then
closes the former endpoint gap: every Internal edge has ordinary singleton-locus
endpoints at the same locus and therefore belongs to `E_int`. F-WF16 owns the
Gate-evaluation and Gate-delivery support cases explicitly: side-local evaluation
support remains inside `E_int`, while boundary-spanning delivery support is
reached only by `E_boundary`. Thus no fourth dependency class remains outside
the stated partition. □

## 3. Realized-domain consequence

By [Realized Domain](realized-domain.md), realized domains are the maximal weakly connected
components of:

```text
F_int = (N_ord,E_int).
```

Hence distinct realized domains have no directed or undirected path using only
`E_int`. A path in `F_dep` may nevertheless leave one realized domain by using:

```text
an E_ctl edge, representing non-carrying control/order;
or
an E_boundary edge, representing Boundary Transaction structure.
```

Therefore distinct realized domains need not be causally independent.

## 4. Gate-cut consequence for information carriage

Every edge in `E_ctl` has empty `Carry_F`. Consequently:

```text
E_info subseteq E_int union E_boundary.
```

So whenever an `F_info` path between ordinary nodes passes from one realized
domain to another, that transition uses `E_boundary`. [Gate-Mediated Path Factorization](gate-mediated-path-factorization.md) strengthens this edge-class result to the exact typed
`BoundaryCommit` factor and exact typed boundary-carriage statement.

This is the current **Gate cut**: it is a cut for represented cross-domain
information/carrier paths, not a cut for all causal dependency.

## 5. Scope

The theorem does not say:

```text
all cross-domain dependency is Gate-mediated;
realized domains are components of F_dep after deleting only boundary structure;
no non-carrying control relation crosses a realized-domain boundary;
no mathematical or implementation-side relation exists between domains;
all nodes in one domain are mutually observable.
```

The substantive content is the typed exhaustion of dependency routes together
with the F-WF15/F-WF16 closure obligations; it is not merely the definition of
connected components.

---

**Declared prerequisites**

[Boundary Transaction Realization](boundary-transaction-realization.md) · [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Internal Semantic Projection](internal-semantic-projection.md) · [Realized Domain](realized-domain.md)

**Used as a prerequisite by**

[Gate-Mediated Path Factorization](gate-mediated-path-factorization.md) · [Realization Soundness](realization-soundness.md) · [Structural Separability](structural-separability.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
