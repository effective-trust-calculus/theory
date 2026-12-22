[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Pattern Structural Finiteness

## 1. Statement

Every core Pattern has:

```text
finitely many constructor occurrences
finite structural depth
a finite structural position set
finitely many Atom positions
finitely many Gate positions
```

Every surface Pattern containing only bounded Repeat desugars to a finite core
Pattern with those properties.

## 2. Size

Define recursively:

```text
size(Empty) = 1
size(Atom(c)) = 1

size(Sequence(P1,...,Pn))
  = 1 + Σ size(Pi)

size(Parallel(P1,...,Pn))
  = 1 + Σ size(Pi)

size(OrderedChoice(P1,...,Pn))
  = 1 + Σ size(Pi)

size(Gate(g,P))
  = 1 + size(P)
```

Every constructor arity is finite. Therefore each recursive sum is finite.

## 3. Depth

Define:

```text
depth(Empty) = 1
depth(Atom(c)) = 1

depth(C(P1,...,Pn))
  = 1 + max_i depth(Pi)

depth(Gate(g,P))
  = 1 + depth(P)
```

The maximum exists because each child family is finite and nonempty.

## 4. Proof

Proceed by structural induction over [Pattern Grammar](pattern-grammar.md).

`Empty` and `Atom` are finite single-node terms.

For `Sequence`, `Parallel`, and `OrderedChoice`, the induction hypothesis gives
finite child position sets. A finite disjoint union of those sets together with
one root position is finite.

For `Gate`, the finite body position set plus one root position is finite.

For bounded Repeat, [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) creates a finite Sequence of
finite structural copies. Therefore the result is finite. □

## 5. Seq-Par projection

If Gate and Ordered Choice annotations are erased while retaining only Empty,
Atom, Sequence, and Parallel structure, the resulting control term is generated
by finite series and parallel composition.

This is a statement about the control-syntax projection only.

It does not imply that:

```text
ActionSpec resource derivation is series-parallel
FlowGraph realization is series-parallel
information flow is series-parallel
execution dependency is series-parallel
```

## 6. No forcing claim

Finiteness follows from the chosen grammar.

It is not forced by:

```text
Gate ontology
Admission Determinism
Authority Conservation
ownership uniqueness
```

A different language could add finite non-series-parallel syntax or cyclic
control while retaining stable identifiers. ETC Core chooses this finite
inductive control language.

---

**Declared prerequisites**

[Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Pattern Grammar](pattern-grammar.md)

**Used as a prerequisite by**

[Canonical Fold Conformance](canonical-fold-conformance.md) · [Canonical Realization Uniqueness](canonical-realization-uniqueness.md) · [Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Exact Residual Uniqueness](exact-residual-uniqueness.md) · [Fold Canonicity](fold-canonicity.md) · [Lifting Termination and Decidability](lifting-termination-and-decidability.md) · [Query Instrumentation Finiteness and Canonicity](query-instrumentation-finiteness-and-canonicity.md) · [Runtime Structure Generation Obstruction](runtime-structure-generation-obstruction.md) · [Single Pattern Representation](single-pattern-representation.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
