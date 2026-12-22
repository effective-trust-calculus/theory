[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Resource Occurrence and Lifecycle

## 1. Semantic resource state

Let:

```text
Lifecycle = { Live, Consumed }
```

At a committed semantic state `Σ`, the resource component is a partial map:

```text
Σ_R : ResourceId ⇀ ResourceType × Lifecycle × ℕ
```

where:

```text
Σ_R(r) = (T, life, k)
```

means:

```text
r is registered
r has type T
k is the latest realized revision of r
life records whether r remains live
```

The map contains structural metadata, not private resource content.

## 1.1 Occurrence content

Private resource content is a separate committed coordinate:

```text
Σ_C : Occ ⇀ Val
```

keyed by the exact occurrence `(r,k)`, not by producer role, event role or
resource identity.

```text
write-once   Σ_C(ρ) is written only by the semantic step that makes ρ current,
             and never mutated afterwards;
Borrow       preserves the occurrence and therefore its content;
Advance      writes the content of the new occurrence only;
Retire       leaves the historical entry; ρ is no longer current;
no failure   a DeclaredFailure or noncommit route writes no entry.
```

`Σ_C` is not part of `Σ_R`. It is not admission-visible: [Complete Admission Frame](complete-admission-frame.md)
§2 lists the admission-visible state, and [Realized Execution Problem](realized-execution-problem.md)
§2.1 places it among the admission-erased coordinates. It is not
observer-visible except through represented views under [Resource Content Non-Disclosure](resource-content-non-disclosure.md).
Its values are transported by the declared semantic
representation correspondence ([Semantic Representation Naturality](semantic-representation-naturality.md)), and its
keys by the typed occurrence correspondence.

Content of a provisioned resource is supplied by its provisioning boundary. The
Action-output case is fixed by [Semantic Commit Step](semantic-commit-step.md) §2.1.

## 2. Resource occurrence

A **resource occurrence** is a pair:

```text
ρ = (r,k)
```

where `r` is a registered `ResourceId` and revision `k` has been semantically
realized for that identity.

Write:

```text
Occ
```

for the set of represented occurrences and:

```text
Occ(r) = { (r,k) ∈ Occ }
```

for occurrences of one identity.

A resource occurrence is not a new resource. All occurrences sharing `r` belong
to one stable resource identity.

## 3. Registry and live set

The resource registry is:

```text
Reg(Σ) = dom(Σ_R)
```

The live resource set is:

```text
R_live(Σ)
  = { r ∈ Reg(Σ) | Σ_R(r).life = Live }
```

A consumed identity may remain registered as historical state while being absent
from the live set.

## 4. Latest and current occurrences

If:

```text
Σ_R(r) = (T, life, k)
```

then:

```text
latest_Σ(r) = (r,k)
```

If additionally:

```text
life = Live
```

then:

```text
current_Σ(r) = (r,k)
```

If `life = Consumed`, the latest historical occurrence remains defined but the
current live occurrence is undefined.

## 5. Initial occurrence

### Internal creation

An internally created resource begins with a fresh identity and canonical
revision:

```text
Σ_R(r) = (T, Live, 0)
```

### Declared provisioning

A resource entering the represented system through a declared provisioning
boundary may begin at a declared revision:

```text
Σ_R(r) = (T, Live, k₀)
```

where `k₀` need not be zero.

The represented episode does not claim to reconstruct revisions before `k₀`.

## 6. Lifecycle transitions

### Registration

A fresh identity may be registered as live at its declared initial revision.

### Revision advance

A live current occurrence may be replaced by a later current occurrence of the
same identity under [Version Succession](version-succession.md).

### Non-transforming participation

Borrowing or read-only participation leaves the current occurrence unchanged.

### Consumption

Consumption changes:

```text
(T, Live, k) -> (T, Consumed, k)
```

It does not increment revision and does not create a successor occurrence.

### No resurrection

There is no ordinary transition:

```text
(T, Consumed, k) -> (T, Live, j)
```

for the same identity.

A later live resource must have a distinct newly provisioned or newly created
identity unless an explicit future extension states otherwise.

## 7. Historical occurrences

Earlier occurrences remain causal and derivational history.

They are not current resources and are not separately ownable live copies.

Revision history therefore does not violate ownership uniqueness.

## 8. Non-goals

This definition does not determine:

```text
which action produced a revision
which inputs contributed to an output
who owns a live identity
which operation may borrow, advance, or retire it
which facts about it are observable
```

For an ordinary Action output, the producer, owner locus and content are fixed
at commit by [Semantic Commit Step](semantic-commit-step.md) §2.1.


Convention: `Occ(Σ)` is the primary state-indexed occurrence family. A bare
`Occ` abbreviates `Occ(Σ)` for the ambient episode state and never denotes a
state-independent global set.

---

**Declared prerequisites**

[Resource Identity](resource-identity.md)

**Used as a prerequisite by**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Committed Admission State Capability Separation](committed-admission-state-capability-separation.md) · [Complete Admission Frame](complete-admission-frame.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Linear Use Discipline](linear-use-discipline.md) · [Ordinary Resource Locality](ordinary-resource-locality.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Presentable Semantic Carrier](presentable-semantic-carrier.md) · [Prospective Binding Execution Adequacy](prospective-binding-execution-adequacy.md) · [Realized Execution Problem](realized-execution-problem.md) · [Routing Reification](routing-reification.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Executor State](semantic-executor-state.md) · [Typed Semantic Carriage](typed-semantic-carriage.md) · [Typed Semantic Executor State Equivalence](typed-semantic-executor-state-equivalence.md) · [Unique Ownership](unique-ownership.md) · [Version Succession](version-succession.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
