[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Event-Labelled Resource Derivation

## 1. Purpose

[Version Succession](version-succession.md) records same-identity revision advance.

This definition records which input occurrences semantically contributed to
which output occurrences in one admitted action occurrence.

Distinction:

```text
V:
  same-identity version succession

D_res:
  event-labelled semantic ancestry

resource worldline:
  later causal participation history of one ResourceId
```

These relations may interact. They are not interchangeable.

## 2. Minimal occurrence label

Let:

```text
ActionOccurrenceId
```

be a typed set of opaque dynamic identifiers.

An element:

```text
τ : ActionOccurrenceId
```

labels one admitted ordinary Action Occurrence.

At this foundational stage, `τ` is required only to be:

```text
stable within the semantic episode
fresh among distinct dynamic action occurrences
non-authority-bearing
distinct from ResourceId, CapId, GateOccurrenceId, and FlowGraph NodeId
assigned one ordinary locus loc(τ)
```

The full action-occurrence envelope is defined later.

## 3. Derivation fragment

A derivation fragment for `τ` is:

```text
Der(τ) = (I_τ, O_τ, D_τ)
```

where:

```text
I_τ ⊆ Occ
O_τ ⊆ Occ
D_τ ⊆ I_τ × O_τ
```

and all three sets are finite.

`I_τ` contains pre-existing bound input occurrences.

`O_τ` contains output occurrences newly realized by `τ`.

`D_τ` is the declared input-output contribution incidence relation.

## 4. Immediate derivation

Write:

```text
i --τ-->_D o
```

when:

```text
(i,o) ∈ D_τ
```

This means:

```text
o semantically derives, at least in part, from i in occurrence τ
```

It does not claim that `i` is individually sufficient, necessary, the sole
contributor, or a complete explanation of private output content.

## 5. Global typed relation

The canonical global relation is:

```text
D_res ⊆ Occ × ActionOccurrenceId × Occ
```

where:

```text
(i,τ,o) ∈ D_res
  iff
i --τ-->_D o
```

The event label is part of the semantic relation.

The binary erasure:

```text
D̄_res ⊆ Occ × Occ
```

may be used for reachability queries, but it is not the primary object.

## 6. Temporal boundary

For each occurrence `τ`, inputs exist before the occurrence and outputs do not:

```text
I_τ ⊆ Occ(Σ^-_τ)
O_τ ∩ Occ(Σ^-_τ) = ∅
O_τ ⊆ Occ(Σ^+_τ)
I_τ ∩ O_τ = ∅
```

An output may preserve a ResourceId by introducing its next revision. It remains
a newly realized occurrence.

## 7. Ordinary-locus locality

Ordinary event-labelled resource derivation `D_res` is locus-local. A single ordinary `D_τ` edge does not span a represented Gate boundary.

A later Boundary Transaction may relate presenting-side and receiving-side resource histories through its exact boundary transfer/receipt and the applicable source-specific provenance relations. That cross-domain continuity or provenance is **not** one ordinary `D_res` edge, and Current Theory does not define a generic `D_res`-level “Gate-mediated path” object.

Layer-R Gate-mediated information paths in FlowGraph carriage structure, and non-carrying control dependencies in `F_dep`, remain distinct from semantic resource-derivation ancestry.

## 8. Output realization

For every output occurrence `o = (r,k)`, exactly one case holds.

### Fresh identity

If `r` was not registered before `τ`, it is fresh. It may have zero or more
`D_τ` predecessors.

Therefore fresh identity does not imply ancestorless creation.

### Preserved identity

If `r` existed before `τ`, its prior current occurrence must be an input:

```text
(r,k-1) ∈ I_τ
```

and:

```text
(r,k-1) V (r,k)
```

The output may additionally have cross-identity predecessors at the same locus.

### Unsupported overwrite forbidden

A pre-existing identity may not appear as a new output occurrence unless its
prior current occurrence is explicitly bound and advanced.

## 9. Same-identity derivation

A same-identity incidence:

```text
(r,k) --τ-->_D (r,j)
```

requires:

```text
j = k+1
```

and:

```text
(r,k) V (r,k+1)
```

Thus:

```text
same-identity D_res
  =>
corresponding V
```

`V` does not, by itself, assert derivational contribution.

## 10. Cross-identity derivation

A cross-identity incidence has:

```text
(r,k) --τ-->_D (s,j)
r ≠ s
```

It records ancestry, not identity equivalence, ownership transfer, capability
transfer, or observation.

The target `s` may be fresh or may be a pre-existing target advanced from its
explicitly bound prior occurrence.

## 11. Canonical finite shapes

The relation admits:

```text
identity-preserving unary derivation
identity-replacing unary derivation
fanout
merge into a fresh identity
merge into a preserved target
arbitrary finite well-formed many-to-many incidence
```

These are arity shapes of one relation, not new generators.

## 12. Predecessors and successors

For `o ∈ O_τ`:

```text
Pred_τ(o)
  = { i ∈ I_τ | i --τ-->_D o }
```

For `i ∈ I_τ`:

```text
Succ_τ(i)
  = { o ∈ O_τ | i --τ-->_D o }
```

These sets record structural ancestry only. They do not determine whether an
input is borrowed, advanced, or retired.

## 13. Production uniqueness

Every output occurrence has at most one producing action occurrence:

```text
o ∈ O_τ and o ∈ O_σ
  =>
τ = σ
```

Many inputs may contribute to one output, but one output occurrence does not
have several independent producers.

Declared initial boundary occurrences may have no internal producer.

## 14. Causal compatibility and acyclicity

There must exist a strict causal order such that:

```text
i ≺ τ ≺ o
```

for every:

```text
i --τ-->_D o
```

If an output of `τ` becomes an input to `σ`, then:

```text
τ ≺ σ
```

The strict ancestry closure is acyclic:

```text
¬∃ρ . ρ Anc_D ρ
```

Journal order or same-locus adjacency alone is not sufficient evidence of
resource derivation.

## 15. Relation separations

A `D_res` incidence is not:

```text
ownership
authority
capability provenance
observation
control-flow sequence
Gate permission
universal visibility
```

Each of those has a separate semantic representation.

## 16. Determinacy is downstream

This definition states what a derivation fragment is and when it is well-formed.

A later admission-determinism theorem will require that fixed admitted inputs
determine `D_τ` up to typed fresh-name isomorphism.

That determinacy is not used to define the relation itself.

---

**Declared prerequisites**

[Locus](locus.md) · [Resource Identity](resource-identity.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Version Succession](version-succession.md)

**Used as a prerequisite by**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Consume Adequacy](consume-adequacy.md) · [Create Adequacy](create-adequacy.md) · [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) · [Lineage Contribution Exhaustion](lineage-contribution-exhaustion.md) · [Primary Effect Projection](primary-effect-projection.md) · [Resource Content Non-Disclosure](resource-content-non-disclosure.md) · [Routing Reification](routing-reification.md) · [Transform Adequacy](transform-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
