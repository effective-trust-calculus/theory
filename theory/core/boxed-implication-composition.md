[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Boxed Implication Composition

## Statement

With `□¹φ` abbreviating `T_ETC¹ ⊢ φ`:

```text
□¹(P -> Q) ∧ □¹(Q -> R)
  ->
□¹(P -> R).
```

More generally, any finite chain of derivable implications composes:

```text
□¹(P₀ -> P₁), …, □¹(Pₙ₋₁ -> Pₙ)
  ->
□¹(P₀ -> Pₙ).
```

The same rule applies inside an explicit premise extension
`T_ETC¹ + {A₁,…,A_k}`.

## Proof

Compose the displayed derivations by ordinary implication elimination and cut.
This is metatheorem `MT-Comp` of [Obligation Provability Frame](obligation-provability-frame.md). No nested
modal formula or provability-logic axiom is used. □

## Scope

The theorem composes derivations. Interpreting the conclusion as semantic truth
remains relative to `T-Sound¹` and, for premise extensions, to truth of the
added premises.

---

**Declared prerequisites**

[Obligation Provability Frame](obligation-provability-frame.md)

**Used as a prerequisite by**

[Sound Evaluator Construction](sound-evaluator-construction.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
