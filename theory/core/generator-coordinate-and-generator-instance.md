[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Generator Coordinate and Generator Instance

## 1. Generator coordinates

The six **generator coordinates** are the six typed summands of the current
primary-effect signature:

```text
Create     ↔ LS
Consume    ↔ LE
Transform  ↔ LC
Delegate   ↔ DA
Observe    ↔ PO
Gate       ↔ DC
```

A coordinate names a primary semantic role. It is not by itself an executable
instruction, Pattern constructor, or FlowGraph node kind.

## 2. Support

For a committed semantic object `x`, define its generator support:

```text
Supp_gen(x)
  = { G | Π_G(x) ≠ ∅ }.
```

A mixed object has support containing more than one role.

## 3. Pure-role object

A committed object `x` is **pure for generator role `G`** when:

```text
Π_G(x) ≠ ∅
```

and every other primary coordinate is empty.

Purity concerns primary effects. An object may retain:

```text
admission-cost discharge
Structural Observations
bounded provenance records
implementation-neutral annotations
```

provided those items have no independent primary coordinate.

## 4. Generator instance

A **generator instance** for role `G` is a well-formed completed semantic object
together with a role certificate showing that its primary support is exactly
`{G}`.

The instance retains its complete semantic envelope, including as applicable:

```text
origin identity
source Pattern position
locus
resource bindings and dispositions
capability requirement and selected footprint
evidence uses
private deterministic semantics
committed effect objects
failure boundary
structural and provenance records
```

Generator classification never erases the contract that made the effect lawful.

## 5. Create role

A Create instance has:

```text
LS ≠ ∅
LE = LC = DA = PO = DC = ∅.
```

Its primary contribution is one or more ancestorless output occurrences.

Fresh identity is insufficient: a fresh output with a `D_res` predecessor is a
Transform contribution.

## 6. Consume role

A Consume instance has:

```text
LE ≠ ∅
LS = LC = DA = PO = DC = ∅.
```

Its primary contribution is one or more retired inputs with no derivational
successor.

Retirement with a successor participates in Transform instead.

## 7. Transform role

A Transform instance has:

```text
LC ≠ ∅
LS = LE = DA = PO = DC = ∅.
```

Its primary contribution is a finite event-labelled derivation family. It may
support same-identity revision, fresh derived output, fanout, merge, or general
finite many-to-many incidence.

## 8. Delegate role

A Delegate instance has:

```text
DA ≠ ∅
LS = LE = LC = PO = DC = ∅.
```

Its primary contribution is explicit capability-state mutation, such as lawful
relocation, attenuation, or provenance-preserving derivation.

Reservation and admission-cost discharge are not Delegate.

## 9. Observe role

An Observe instance has:

```text
PO ≠ ∅
LS = LE = LC = DA = DC = ∅.
```

Its primary contribution is creation of one or more classified projection
observation artifacts.

Structural records, Gate Attestations, and delivery of an already existing
artifact are not Observe merely because information is involved.

## 10. Gate role

A Gate instance is one [Successful Gate Crossing](successful-gate-crossing.md) with:

```text
DC = {Disc(χ)}
LS = LE = LC = DA = PO = ∅
```

at the crossing-object level.

The containing Boundary Transaction may be mixed. Its resource, authority, and
projection effects retain their own roles.

## 11. Arity

Generator roles do not impose unary arity.

One instance may carry a finite family of contributions in its coordinate. A
finite fanout Transform is one Transform instance when its complete occurrence
is pure `LC`.

## 12. Role versus implementation

An implementation may realize one generator instance with several nodes, events,
or storage records.

Conversely, one machine instruction may participate in several primary roles if
it implements a mixed semantic transaction.

Generator identity is semantic, not an instruction-counting convention.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Primary Effect Projection](primary-effect-projection.md) · [Successful Gate Crossing](successful-gate-crossing.md)

**Used as a prerequisite by**

[Aggregate Generator Projection](aggregate-generator-projection.md) · [Closed-Signature Generator Role Exhaustion](closed-signature-generator-role-exhaustion.md) · [Consume Adequacy](consume-adequacy.md) · [Create Adequacy](create-adequacy.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Delegate Adequacy](delegate-adequacy.md) · [Exclusive-Component Closure](exclusive-component-closure.md) · [Gate Adequacy](gate-adequacy.md) · [Observe Adequacy](observe-adequacy.md) · [Transform Adequacy](transform-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
