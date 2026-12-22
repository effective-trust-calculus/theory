[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Canonical Realization Uniqueness

## 1. Statement

Fix:

```text
one admitted Pattern structure K
its staged admission ledger KLedger
one profile-continuous Layer R realization frame RFrame[P_R]
```

Any two valid canonical realizers satisfying [Canonical Realization](canonical-realization.md) either
both return `Reject` with the same first failing obligation, or both return
`Success`; in the second case their FlowGraphs are
[typed FlowGraph isomorphic](typed-flowgraph-isomorphism.md) under an isomorphism
that preserves every carried `CarriageItem_(P_R)` and its view. A validly
admitted `(K,KLedger)` is never rejected on typing grounds
([Realization Soundness](realization-soundness.md) §1(T)).

## 2. Proof

### Outcome

A typing `Reject` holds exactly when `RTypeOK(K,KLedger,P_R)` fails
([Canonical Realization](canonical-realization.md) §1). That predicate depends only on `K`, `KLedger`
and `P_R` ([Canonical Lifting Fold](canonical-lifting-fold.md) §3.1), and the first failing obligation is
fixed by the static order of [Canonical Realization](canonical-realization.md) §1. Any other failure is
a failure of the fixed frame's representation rules on the fixed input, which
both realizers apply identically. Both realizers therefore return the same
outcome. The remaining cases treat `Success`.

Proceed by structural induction over finite admitted Pattern structure `K`.

### Empty

Both realizers produce the empty graph.

### Atom

The admitted occurrence contract fixes the full ordinary realization footprint.
The fixed realization profile fixes node and edge kinds, frontiers, origins, loci,
carrier roles, and commit-group mode. Only fresh representation names may differ.

### Sequence

By induction, corresponding child graphs are typed isomorphic. The canonical
Sequence rule adds exactly the complete bipartite family of control dependencies
between consecutive nonempty exit and entry frontiers. Which children have
nonempty frontiers is fixed by the admitted structure and the realization
profile, so both realizers select the same consecutive pairs. These edges are
therefore preserved by the child isomorphisms.

### Parallel

By induction, corresponding branch graphs are typed isomorphic.
[Canonical Realization](canonical-realization.md) §5 introduces no dependency edge at the Parallel
constructor. Ordered branch correspondence is preserved, so the typed disjoint
unions of the already-fixed branch graphs are isomorphic.

### Ordered Choice

The selected branch and source index are fixed by the admitted structure. Apply
the induction hypothesis to that branch. Its frontiers are the Choice frontiers
([Canonical Realization](canonical-realization.md) §6), so the enclosing attachments are preserved.

### Gate

The accepted evaluation, BoundaryTxnPlan, contained Action contracts, transfer
bindings, and atomic group are fixed by the admitted structure and ledger.
Canonical Boundary Transaction realization therefore differs only in fresh
representation names. The complete boundary footprints are typed isomorphic.

### Prospective supply

The supply family of [Canonical Realization](canonical-realization.md) §9.1 is indexed by the retained
planned claims, which the admitted ledger fixes up to typed admission
equivalence. The isomorphism already constructed maps each producer output
role and consumer input role to its counterpart, since both are fixed by role
key. It therefore extends uniquely to the supply edges, preserving origin,
carriage label and endpoint groups.

### Carriage

Every emitted item is determined by its emitting contract or plan and by its
ingress key under `P_R` (emission rule of [Canonical Realization](canonical-realization.md) §1), and
empty-permitted kinds carry nothing. The isomorphism preserves origins and role
keys, so it maps each carried item to the corresponding item: reference identities are transported by the typed isomorphism `ρ`, whereas view and step values are literally equal (Typed Admission Equivalence §6).

Thus the complete realized graphs are typed isomorphic. □

## 3. Scope

The theorem does not say every arbitrary valid graph encoding is literally the
same graph.

It establishes one canonical semantic realization class under a fixed realization profile.
A materially different representation requires a separate projection-equivalence
theorem.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Canonical Realization](canonical-realization.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md) · [Typed FlowGraph Isomorphism](typed-flowgraph-isomorphism.md)

**Used as a prerequisite by**

[Execution Theory Boundary](execution-theory-boundary.md) · [Frozen-Episode Staged Protocol Soundness](frozen-episode-staged-protocol-soundness.md) · [Realization Soundness](realization-soundness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
