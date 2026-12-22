[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Bounded Repeat Desugaring

## 1. Surface form

The surface language may contain:

```text
Repeat(P,n)
```

where:

```text
n ∈ ℕ
```

is finite and fixed before admission begins.

`n` may not be selected from private runtime content, evaluator internals,
scheduler state, or an unbounded loop condition.

## 2. Core expansion

Define:

```text
Desugar(Repeat(P,0)) = Empty
```

and for `n > 0`:

```text
Desugar(Repeat(P,n))
  =
Sequence(Copy(P,0), ..., Copy(P,n-1))
```

Each `Copy(P,j)` is structurally identical to `P` except for the distinct static
copy frame supplied by [Pattern Structural Identity](pattern-structural-identity.md).

## 3. Fresh static namespaces

Every copy receives distinct static instances of:

```text
Pattern positions
Atom positions
Gate positions and GateKeys
ActionSpec requirement slots
Gate requirement slots
surface-origin copy indices
```

Desugaring does not allocate:

```text
ActionOccurrenceId
GateEvaluationId
GateCrossingId
fresh ResourceId
fresh CapId
FlowGraph NodeId
execution event id
```

Those are dynamic and are allocated only by their corresponding later rules.

## 4. Binding discipline

A repeated copy preserves immutable parameters and schema references.

Every `PatternOutputRef` or `FutureOutputRef` whose producer lies inside the
copied subtree is renamed
to the corresponding producer position in the same copy, retaining the exact
output slot and its copy-index source identity. The new `FutureOutputRef` never
binds by a shared raw source spelling across two copies. A reference deliberately
targeting a producer outside the copied subtree retains that external target.

Resource, capability, evidence, or observation bindings that represent runtime
linear objects are not duplicated by syntax copying.

Each copy must independently satisfy the applicable admission and linearity
rules. If two copies name the same live linear input, the canonical fold may admit
only a compatible prefix or reject the enclosing transactional constructor.



For each copied `TransactionInputRef(g,s)` whose referenced Gate position `g` lies inside the copied subtree, rename its Gate target to the corresponding Gate position `g_j` in that copy, yielding `TransactionInputRef(g_j,s)`. The transfer slot `s` is a schema-level slot identity and retains its exact identity. If the referenced Gate position lies outside the copied subtree, preserve that external target unchanged. Apply this renaming as part of the source-origin map, before static admission well-formedness is checked on the expanded Core Pattern.
## 5. Origin map

Desugaring produces:

```text
(P_core, Origin)
```

where `Origin` maps every core structural position to its surface Repeat position
and finite copy-index path.

The origin map is part of source correspondence. It is not semantic authority.

## 6. Residual convention

Canonical admission and residual semantics operate on the desugared core Pattern.

Therefore a partial repetition ordinarily returns a core Sequence residual whose
remaining copies retain their exact copy positions.

Optional surface re-sugaring is permitted only when it preserves:

```text
copy count
copy order
all unadmitted constructor positions
GateKey correspondence
requirement-slot namespaces
origin mapping
```

Re-sugaring is a presentation transformation, not the canonical residual object.

## 7. No dynamic loop claim

Bounded Repeat does not represent:

```text
while
until
recursive invocation
retry until success
runtime-generated unbounded copies
```

Those require a separate theory of dynamic control and are not admitted by this
definition.

---

**Declared prerequisites**

[Pattern Carrier Reference](pattern-carrier-reference.md) · [Pattern Grammar](pattern-grammar.md) · [Pattern Structural Identity](pattern-structural-identity.md)

**Used as a prerequisite by**

[Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Fold Canonicity](fold-canonicity.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md) · [Prospective Fold Canonicity](prospective-fold-canonicity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
