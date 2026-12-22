[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Exact Residual Uniqueness

## 1. Statement

For one finite source Pattern `P` and one well-formed admitted Pattern structure
`K` that can arise under the current constructor rules, there exists at most one
exact residual:

```text
R = Residual(P,K).
```

Consequently, any two ETC-valid procedures that return equivalent admitted
structures for the same fixed input return the same residual syntax.

## 2. Proof

> **Proof**
> Proceed by structural induction on `P`.
>
> **Empty.** The only residual is `Empty`.
>
> **Atom.** A complete admitted Atom has residual `Empty`; a rejected Atom has no
> admitted occurrence and remains the original Atom. No partial Atom residual is
> defined.
>
> **Sequence.** The admitted structure fixes the exact admitted left prefix and,
> where present, the first partially admitted child. The induction hypothesis
> fixes that child's residual. The source syntax then uniquely fixes the
> unvisited suffix, giving one residual Sequence.
>
> **Parallel.** The current constructor is all-or-nothing. A complete admitted
> branch family yields `Empty`; otherwise the published admitted structure is
> empty for the constructor and the residual is the original Parallel.
>
> **Ordered Choice.** A selected complete branch yields `Empty`. If no branch is
> selected, transactional probing publishes no branch structure and the residual
> is the original Choice.
>
> **Gate.** A complete retained Gate plan and body yield `Empty`. Every
> non-success case discards the probe and leaves the original guarded Gate.
>
> Bounded Repeat has already desugared to a finite Sequence with fixed copy
> positions and origin map, so the Sequence case applies.
>
> Every case therefore determines one residual. □

## 3. What “exact” means

The theorem preserves:

```text
constructor tags
child order
static source positions
Gate schemas and GateKeys
Repeat copy frames
unvisited bindings
```

It does not identify a residual with a behaviorally equivalent simplification.

## 4. Maximality qualification

For Sequence, the admitted structure is the maximal left prefix under the current
ledger because the procedure stops at the first nonempty child residual.

For Parallel, Choice, and Gate, the current core is transactional. It is therefore
misleading to call the empty published result a “maximal admitted subpattern.”
Probe-local partial progress is intentionally discarded.

The exact claim is constructor-relative residual uniqueness, not a universal
subgraph maximality theorem.

---

**Declared prerequisites**

[Admitted Pattern Structure](admitted-pattern-structure.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md)

**Used as a prerequisite by**

[Fold Canonicity](fold-canonicity.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
