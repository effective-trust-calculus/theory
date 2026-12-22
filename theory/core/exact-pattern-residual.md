[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Exact Pattern Residual

## 1. Definition

For source Pattern `P` and admitted structure `K`, the **exact Pattern residual**

```text
Residual(P,K)
```

is the recursively determined core Pattern that remains unadmitted.

It is not computed by an untyped graph subtraction.

## 2. Empty

```text
Residual(Empty, KEmpty) = Empty
```

## 3. Atom

For `Atom(c)`:

```text
successful admission:
  Residual(Atom(c), KAtom(...)) = Empty

rejection:
  residual = Atom(c)
```

A failed Atom remains whole. There is no residual consisting of unmatched
requirement slots or half of an ActionSpec.

## 4. Sequence

For:

```text
Sequence(P1,...,Pn)
```

suppose `P1,...,Pj-1` fully admit and `Pj` is the first child with nonempty
residual `Rj`.

Then:

```text
R = Sequence(Rj, Pj+1, ..., Pn)
```

with the original child syntax and positions preserved.

If every child fully admits:

```text
R = Empty
```

No unvisited suffix is normalized, reassociated, or inspected.

## 5. Parallel

[Pattern Grammar](pattern-grammar.md)'s current core admission profile uses all-or-nothing Parallel admission.

Therefore:

```text
all branches fully admit and merge:
  R = Empty

otherwise:
  R = the original Parallel(P1,...,Pn)
```

Every failed branch probe and every otherwise admissible sibling probe is
discarded when the whole Parallel fails.

This avoids inventing a partial-Parallel progress order. A future extension may
introduce a typed branchwise residual only by replacing this constructor rule.

## 6. Ordered Choice

If branch `i` is the least branch that fully admits:

```text
R = Empty
```

and the admitted witness records `selected=i`.

If no branch fully admits:

```text
R = the original OrderedChoice(P1,...,Pn)
```

Partial branch residuals are probe-local and are not published.

## 7. Gate

[Pattern Grammar](pattern-grammar.md)'s current core admission profile admits one Gate constructor
transactionally over its evaluation, boundary transaction plan, and complete
guarded body.

Therefore:

```text
full Gate admission:
  R = Empty

any authority, verdict, transfer, body-admission, or transaction failure:
  R = the original Gate(g,P)
```

A failed Gate does not expose a residual body stripped of its boundary guard.

## 8. Repeat

Residuals are defined over the desugared core Pattern.

A partial bounded Repeat therefore produces the exact Sequence residual of its
remaining static copies.

The surface Repeat spelling may be reconstructed only under the exact origin-map
conditions of [Bounded Repeat Desugaring](bounded-repeat-desugaring.md).

## 9. Verbatim preservation

An exact residual preserves:

```text
constructor tags
child order
Atom applications
Gate schemas and GateKeys
static positions
Repeat copy frames
immutable parameters
unvisited bindings
```

It may not replace a residual subtree with a behaviorally equivalent,
alpha-equivalent, optimized, reassociated, or simplified Pattern.

## 10. Reconstruction property

There is a constructor-local reconstruction relation:

```text
Reconstruct(P, K, R)
```

showing how the admitted coverage and exact residual correspond to the original
source Pattern.

For Sequence this is prefix plus residual suffix.

For Parallel, Choice, and Gate, the transaction rules of the current core
admission profile yield either a complete admitted constructor or the unchanged
source constructor.

The relation preserves source positions and does not claim that admitted
contracts have executed.

## 11. Residual staging is a position-preserving continuation

When a protocol supplies:

```text
Residual(P,K)
```

as the Pattern value of a later lifting episode, it supplies it as a
**position-preserving continuation** of `P` in the sense of
[Pattern Structural Identity](pattern-structural-identity.md) §1.1. The later episode is therefore supplied
under `P`'s namespace `ν`.

`CONT-1` and `CONT-2` hold by construction.

`CONT-1` is the same-node condition of [Pattern Structural Identity](pattern-structural-identity.md) §1.1: a
retained node must keep its source structural path, constructor tag, and complete
static node payload. §9 supplies exactly this. It preserves constructor tags,
child order, Atom applications, Gate schemas and GateKeys, static positions,
Repeat copy frames, immutable parameters, and unvisited bindings verbatim, and
forbids replacing a residual subtree with a behaviorally equivalent,
alpha-equivalent, optimized, reassociated, or simplified Pattern. A residual is
therefore a restriction of `P` to retained source positions rather than a
rewritten Pattern of similar shape.

§4's Sequence rule keeps the original child syntax and positions, so retained
children keep their source child labels and are not renumbered when an admitted
prefix is removed; this is [Pattern Structural Identity](pattern-structural-identity.md) §1.1a.

`CONT-2` holds because §2–§8 produce residuals only by deleting fully admitted
structure or returning a source constructor unchanged, so no structural position,
`PatternNodeKey`, `GateKey`, or requirement-slot instance is introduced that `P`
did not already have. §10's reconstruction relation preserves source positions.

`CONT-3` is discharged by the declaration of the protocol supplying the residual.

Consequently a structural position covered by `K` remains a member of
`Positions(ν)` although it is no longer a node of the supplied Pattern value.

### 11.1 Why this is forced rather than chosen

Suppose instead that a residual episode allocated a fresh namespace `ν'`.

By §9 the residual retains every unvisited binding verbatim, including any
`PatternOutputRef(p,y)` whose producer position `p` lies in the admitted coverage
`K`. Under `ν'` that reference would name a position of a namespace the episode
does not carry, and by [Pattern Carrier Reference](pattern-carrier-reference.md) §6 it would not be statically
well formed. Verbatim preservation would then emit a malformed Pattern.

Verbatim residual preservation and fresh-namespace allocation are therefore not
jointly satisfiable, and §9 is not negotiable. The continuation reading is the
only one consistent with this note.

### 11.2 Non-claims

This section fixes structural identity across the episode boundary and nothing
else. It does not make the producer's committed output resolvable, which remains
governed by the later frame's committed index; it does not carry admitted
structure, staged claims, reservations, or plans forward; and it does not assert
that a protocol which supplies a newly generated Pattern rather than the exact
residual is a continuation.

---

**Declared prerequisites**

[Admitted Pattern Structure](admitted-pattern-structure.md) · [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Pattern Grammar](pattern-grammar.md) · [Pattern Structural Identity](pattern-structural-identity.md) · [Staged Admission Ledger](staged-admission-ledger.md)

**Used as a prerequisite by**

[Canonical Fold Conformance](canonical-fold-conformance.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Residual Uniqueness](exact-residual-uniqueness.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Layer K Contextual Admission Semantics](layer-k-contextual-admission-semantics.md) · [Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md) · [Ordered Choice Determinacy](ordered-choice-determinacy.md) · [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md) · [Runtime Structure Generation Obstruction](runtime-structure-generation-obstruction.md) · [Sequential Prefix Determinacy](sequential-prefix-determinacy.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
