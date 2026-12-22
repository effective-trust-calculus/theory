[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Pattern Structural Identity

## 1. Pattern namespace

Every closed Pattern supplied to one lifting episode has a stable typed root
namespace:

```text
ν : PatternNamespace
```

The namespace distinguishes independently supplied Pattern values that happen to
have identical syntax.

It is:

```text
non-authority-bearing
independent of runtime success
independent of implementation address
stable throughout one admission episode, and across episodes exactly as far as
  §1.1 permits
```

## 1.1 Namespace membership and episode continuation

Namespace membership is not membership in a supplied Pattern value.

For namespace `ν`, write:

```text
Positions(ν)
```

for the set of structural positions allocated under `ν` by §2–§5. A position
`p ∈ Positions(ν)` remains a position of `ν` whether or not `p` is a node of the
Pattern value currently supplied to an episode.

Two Pattern values supplied to different lifting episodes are supplied under the
same `ν` only when a declared **structural continuation rule** identifies the
later value as a **position-preserving continuation** of the earlier one.

A position-preserving continuation is a **restriction of the earlier Pattern
value to a set of retained source positions**. It is not a freshly reindexed or
rewritten Pattern value that happens to exhibit a subset of the same topology.

```text
CONT-1
  every node of the later value is the same source node of the earlier value,
  retaining its source structural path, its constructor tag, and its complete
  static node payload — including, as applicable, the ActionSpec application
  template, the Gate schema and its GateKey, immutable parameters, static
  carrier-reference bindings, and requirement-slot instances;

CONT-2
  the later value introduces no structural position, PatternNodeKey, GateKey, or
  requirement-slot instance that the earlier value did not already have;

CONT-3
  the identification is declared by the protocol supplying the later value. It
  is not inferred from syntactic equality, host retention, or the fact that one
  value is a subtree of the other.
```

`CONT-1` is a same-node condition, not a same-shape condition. A protocol that
retains an `AtomPosition` while replacing the ActionSpec application, the
parameters, or the static bindings at that position has not supplied a
continuation, even if it introduces no new structural position. That is a newly
supplied Pattern value and receives a fresh namespace.

### 1.1a Source labels are not renumbered

Retained nodes keep their **source child labels** in the sense of §2. A
continuation that removes earlier siblings does not renumber the survivors.

```text
earlier value          Sequence(A_1, A_2, A_3)
source paths           ε/Seq[1]   ε/Seq[2]   ε/Seq[3]

continuation retaining A_2 and A_3

CORRECT                A_2 at ε/Seq[2]        A_3 at ε/Seq[3]
NOT                    A_2 at ε/Seq[1]        A_3 at ε/Seq[2]
```

The `i` in `Seq[i]`, `Par[i]`, and `Choice[i]` therefore denotes the retained
source child label, not an ordinal recomputed over the later value's own
children. Renumbering would change every `PatternNodeKey` on the retained
subtree, so it is excluded by `CONT-1` rather than being a separate convention.

When such a rule applies, the later episode is supplied under `ν`, `Positions(ν)`
is unchanged, and a position covered by the earlier episode remains a position of
`ν` without being a node of the later value.

Absent a declared continuation rule, a Pattern value supplied to a later episode
receives a fresh namespace `ν'` with:

```text
Positions(ν') ∩ Positions(ν) = ∅
```

even when its syntax is identical to the earlier value. That is §1's
distinguishing purpose applied across the episode boundary.

## 1.2 Non-claims

A continuation rule fixes structural identity only. It does not:

```text
carry a committed result, resource, capability, semantic view, or evidence
  artifact into the later episode;
allocate or transport any dynamic identity of §6;
create authority, ownership, availability, or observation;
make an earlier episode's committed output resolvable, which remains governed by
  the later frame's committed index;
or make an earlier episode's admitted or staged plan survive into the later
  episode.
```

Whether a later episode's Pattern value is a lawful continuation is decided by
the protocol that supplies it, not by this definition.

## 2. Structural paths

The root has path:

```text
ε
```

Child paths are formed by extending the parent path with a typed constructor step:

```text
Seq[i]
Par[i]
Choice[i]
GateBody
```

For example:

```text
ε / Seq[2] / Par[1] / GateBody
```

identifies one exact static subtree.

A structural path is not a resource path, causal path, FlowGraph path, or
capability provenance chain.

## 3. Pattern node key

For namespace `ν`, path `p`, and constructor tag `tag`, define:

```text
PatternNodeKey(ν,p,tag)
```

as the stable typed identity of that constructor occurrence.

The theory requires collision-free deterministic allocation. It does not require
one particular hash, tuple encoding, or serialized string.

Constructor tags are retained so that a malformed cross-type identity collision
cannot equate an Atom position with a Gate position.

## 4. Atom and Gate positions

An Atom at path `p` has:

```text
AtomPosition = PatternNodeKey(ν,p,Atom)
```

A Gate at path `p` has:

```text
GatePosition = PatternNodeKey(ν,p,Gate)
```

The Gate schema instance embedded at that position receives a structural key:

```text
GateKey(g@p) = GateKey(ν,p,GateSchemaId(g))
```

This supplies the structural allocation deferred by [Gate Schema](gate-schema.md).

One reusable Gate schema appearing at two positions receives two GateKeys.

## 5. Requirement-slot instances

A requirement slot declared by an ActionSpec or Gate profile is a reusable schema
slot.

At structural position `p`, its static instance identity is:

```text
ReqSlotInstance(ν,p,ProfileRole,SlotId)
```

Distinct Pattern positions therefore have distinct linear requirement instances
even when they reuse the same underlying ActionSpec or Gate schema.

The slot instance identifies the whole operational slot schema, including its
structural demand component, operational restrictions, and role family. Those
fields are schema content, not additional identities.

A slot instance is not a selected capability token and grants no authority.

## 6. Static identity versus dynamic identity

The following are static:

```text
PatternNamespace
structural path
PatternNodeKey
AtomPosition
GatePosition
GateKey
requirement-slot instance identity
```

The following are dynamic and are not allocated by this definition:

```text
ActionOccurrenceId
GateEvaluationId
GateCrossingId
ResourceId for a fresh runtime output
CapId for a fresh runtime capability
FlowGraph NodeId
execution event id
```

A static position may produce several dynamic occurrences across distinct
admission or execution episodes.

## 7. Structural copying

A structural copy of a subtree must allocate a distinct static copy frame.

If copy index `j` is used, every copied path is extended through a typed frame:

```text
Copy[j]
```

or an equivalent collision-free structural namespace extension.

The copy preserves:

```text
constructor shape
ActionSpec and Gate schema references
parameters and source bindings that are intentionally shared
surface-origin correspondence
```

while distinguishing every copied constructor and requirement-slot instance.

## 8. Structural origin map

A transformation such as Repeat desugaring maintains an origin map:

```text
Origin : CorePosition -> SurfacePosition × CopyIndex*
```

The map supports:

```text
source diagnostics
residual correspondence
proof provenance
optional exact re-sugaring
```

It does not identify distinct core copies.

## 9. Stability across layers

Admission, realization, and execution representations of one source constructor
must preserve its static structural origin.

Dynamic representations may use their own identifiers, but they must retain a
link to:

```text
PatternNamespace
structural path or PatternNodeKey
```

No later layer may reconstruct structural identity from journal order or runtime
node adjacency.

## 10. Alpha-renaming boundary

A typed fresh-name equivalence may rename dynamic fresh identifiers.

It does not arbitrarily rename or merge structural positions inside one fixed
input Pattern.

A whole Pattern namespace may be renamed only when the equivalence simultaneously
preserves every structural path, GateKey relation, requirement-slot instance, and
origin map.

---

**Declared prerequisites**

[Gate Schema](gate-schema.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Pattern Grammar](pattern-grammar.md)

**Used as a prerequisite by**

[Admitted Pattern Structure](admitted-pattern-structure.md) · [Bounded Repeat Desugaring](bounded-repeat-desugaring.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [Exact Pattern Residual](exact-pattern-residual.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Frozen Episode Structure](frozen-episode-structure.md) · [Logical Gate Query Family](logical-gate-query-family.md) · [Obligation Provability Frame](obligation-provability-frame.md) · [Pattern Substitution Interface](pattern-substitution-interface.md) · [Realization Footprint](realization-footprint.md) · [Typed Admission Equivalence](typed-admission-equivalence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
