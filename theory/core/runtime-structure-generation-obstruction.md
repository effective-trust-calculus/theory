[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Runtime Structure Generation Obstruction
## Statement

A computation that requires unbounded or non-preenumerated ETC-relevant strong
topology to be generated from runtime content cannot be structurally
internalized as one finite Pattern.

## Proof

> **Proof**
> A Single Pattern is a finite syntax object whose structural positions,
> ActionSpec templates, Gate schemas, GateKeys, requirement slots, and typed
> references are fixed before its lifting episode. The canonical fold traverses
> only that syntax and returns admitted substructure plus an exact residual of
> that same syntax. Canonical realization creates representation only for
> admitted origins already present in Pattern structure. Therefore no execution
> result can retroactively add a previously absent Atom position, Gate schema,
> unbounded copy family, or dependency origin to the same finite Pattern. A
> computation requiring such absent structure has no Single Pattern
> representation. □

## Important correction

Runtime values may select among **already present** static alternatives during a
later residual-staging episode. The theorem forbids structure generation, not
content-sensitive values or selection among predeclared alternatives.

---

**Declared prerequisites**

[Canonical Lifting Fold](canonical-lifting-fold.md) · [Canonical Realization](canonical-realization.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Frozen Episode Structure](frozen-episode-structure.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md) · [Single Pattern Representation](single-pattern-representation.md)

**Used as a prerequisite by**

[Cross-Episode Structural-Freeze Discipline](cross-episode-structural-freeze-discipline.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
