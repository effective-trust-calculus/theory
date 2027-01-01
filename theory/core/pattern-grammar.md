[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Pattern Grammar

## 1. Definition

A **core Pattern** is a finite inductively generated term:

```text
P ::= Empty
    | Atom(t)
    | Sequence(P1, ..., Pn)
    | Parallel(P1, ..., Pn)
    | OrderedChoice(P1, ..., Pn)
    | Gate(g, P)
```

where:

```text
t:
  one ordinary ActionSpec application template

g:
  one static Gate schema

n:
  one finite positive arity
```

`Repeat` is not a core constructor. Bounded surface repetition is eliminated by
[Bounded Repeat Desugaring](bounded-repeat-desugaring.md) before the canonical fold is applied.

## 2. Empty

```text
Empty
```

contains no Atom, Gate, capability demand, resource use, or semantic effect.

It is the completed neutral Pattern.

`Empty` is retained as syntax where exact structural positions or residuals
require it. A procedure may not silently erase it unless a declared presentation
normalization proves that the erased form preserves the relevant structure.

## 3. Atom

```text
Atom(t)
```

is one ordinary local action leaf as defined by [Atom](atom.md).

The template may contain direct occurrence references and typed references to
outputs of structurally earlier Atoms. Pattern records those dataflow references
without treating their future outputs as committed occurrences.

Pattern may inspect the declared ActionSpec admission surface. It does not expose
private execution semantics as nested Pattern structure.

The constructor rules in sections 4 through 7 state the **current core admission
profile** used by the lifting and residual stack: Sequence stages left to right
without an implicit prospective-planning doctrine (the opt-in typed
FutureOutputRef is governed by Pattern Carrier Reference), Parallel admission is
all-or-nothing, Ordered Choice is left-biased and transactional, and Gate
admission is transactional over evaluation, boundary-transaction planning, and a
completely admitted guarded body. These are the selected current core rules; a
later profile may refine them only explicitly.

## 4. Sequence

```text
Sequence(P1, ..., Pn)
```

is ordered left-to-right control composition.

A later child is considered only after every earlier child has completely
admitted under the constructor rule. Staged reservations and contracts from an
earlier child constrain later admission.

Sequence does not imply that earlier planned outputs have already committed.
No implicit prospective-planning doctrine is assumed. The opt-in
`FutureOutputRef` is the selected restricted prospective reference form under
[Pattern Carrier Reference](pattern-carrier-reference.md) §§5.1 and 6, including history priority, a
Gate-free namespace, an earlier Sequence child at the least common ancestor,
a Fresh producer output, and an eligible consumer slot. A lawful same-call
retained plan and its exact admission conditions are required on the
prospective route. An ordinary `PatternOutputRef` still names committed
current output history. Admitting a planned claim does not make the
referenced occurrence live or discharge Layer E.

## 5. Parallel

```text
Parallel(P1, ..., Pn)
```

is one synchronous admission bundle.

All branches are evaluated against the same pre-Parallel committed frame and one
transactional staging scope. Their actual resource-use and capability-use
footprints must be jointly compatible.

Child order is retained for:

```text
structural identity
canonical search and tie-breaking
source correspondence
exact residual reconstruction
```

Retaining child order does not assert an execution order among admitted parallel
branches.

The current core admission profile uses all-or-nothing Parallel admission. Partial Parallel
progress is a possible later extension, not an implicit behavior.

## 6. Ordered Choice

```text
OrderedChoice(P1, ..., Pn)
```

is left-biased transactional alternative selection.

Probe branches in declared order against the same pre-Choice frame and restored ledger, subject to the issue exclusions then in force. Stop at the first fully admitting branch and select it. Discard the staged effects of each failed or partial probe. Issued evaluation names remain spent. Later branches are unvisited. If no probe fully admits, the whole Choice remains residual.

Choice order is semantic. It is not a presentation detail.

## 7. Guarded Gate

```text
Gate(g, P)
```

is one static Gate schema guarding one Pattern body.

The constructor is admitted only through the Gate evaluation and boundary
transaction discipline. It does not mutate `g` into an open or satisfied static
object.

The current core admission profile treats Gate admission as transactional over:

```text
one accepted Gate evaluation
one planned successful crossing
one boundary transaction envelope
one completely admitted guarded body
```

If the body does not completely admit under the exact two-locus Gate transaction frame `F_g^txn` of Complete Admission Frame §10, the whole Gate constructor remains residual and all Gate staging is discarded. The frame presents unchanged committed state at the presenting locus and only exact declared transaction roles at the receiver; it does not commit relocation.

### Gate-flat body restriction

In the current core, `P` contains no Gate constructor at any depth. A Pattern
violating this restriction is not well formed. The restriction is semantically necessary in the current core:
the current envelope has no nested transaction-plan component and one realized
node has one CommitGroupId. Nested boundary transactions are registered as an
open frontier rather than assigned accidental semantics.



If the body does not completely admit under the exact two-locus Gate transaction frame `F_g^txn` of Complete Admission Frame §10, the whole Gate constructor remains residual and all Gate staging is discarded. The frame presents the unchanged committed projection at the presenting locus and only the exact declared transaction roles at the receiving locus; it does not commit a relocation.


**Static body formation.** Every contained Atom, including one in an unselected Choice branch, is located at exactly `λ⁻(g)` or `λ⁺(g)`; the guarded body is Gate-flat at every depth. The Pattern value under its namespace containing a `FutureOutputRef` must be Gate-free. Static failures are detected on the complete desugared Pattern **before** fold admission or any Gate query. Under the stated Gate transaction-frame theorem domain, every live-resource Relocate is directed `λ⁻→λ⁺`, not silently filtered from the transfer family; any distinct reverse schema outside that domain remains a separate declared construction.

## 8. Finite lists, not implicit equations

The constructor lists are finite and explicit.

The core syntax does not identify:

```text
Sequence(P, Sequence(Q,R))
```

with:

```text
Sequence(P,Q,R)
```

nor identify:

```text
Parallel(P,Q)
```

with:

```text
Parallel(Q,P)
```

unless a later certified rewrite establishes the required equivalence for a
particular use.

This strict syntax is necessary for stable positions, ordered Choice, exact
residuals, and deterministic fresh-name namespaces.

## 9. Pattern is not ActionSpec incidence

An ActionSpec may declare arbitrary finite many-to-many input/output derivation
incidence inside one Atom.

That incidence is not Pattern structure.

Distinction:

```text
Pattern:
  finite admission and control syntax

ActionSpec relation:
  finite local semantic incidence inside one Atom
```

## 10. Pattern is not FlowGraph

Pattern does not contain:

```text
resource lifecycle nodes
capability discharge nodes
observation artifacts
attestation records
execution dependencies
scheduler edges
implementation events
```

Those belong to later realization and execution layers.

A finite core Pattern may realize into a heterogeneous graph that is not
series-parallel.

## 11. No hidden recursion

A core Pattern is a finite value, not a recursive equation or self-referential
pointer graph.

Unbounded loops, recursive calls, dynamic Pattern generation, and runtime
self-extension are not part of this grammar.

---

**Declared prerequisites**

[Atom](atom.md) · [Gate Schema](gate-schema.md) · [Pattern Carrier Reference](pattern-carrier-reference.md)

**Used as a prerequisite by**

[Admitted Pattern Structure](admitted-pattern-structure.md) · [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Canonical Realization](canonical-realization.md) · [ETC-Valid Admission Procedure](etc-valid-admission-procedure.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Frozen Episode Structure](frozen-episode-structure.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Layer K Contextual Admission Semantics](layer-k-contextual-admission-semantics.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md) · [Pattern Structural Identity](pattern-structural-identity.md) · [Pattern Substitution Interface](pattern-substitution-interface.md) · [Reference Realization Existence](reference-realization-existence.md) · [Single Pattern Representation](single-pattern-representation.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
