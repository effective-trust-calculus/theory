[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Typed Attestation Requirement

## 1. Attestation type

The **type** of Gate attestation `a` is:

```text
τ(a) := (GateKey(g_a), ObligationId(g_a))
```

where `g_a` is the positioned Gate whose committed crossing record sourced `a`.
The type is fixed at production and immutable. It does not individuate distinct
crossings of the same positioned Gate.

## 2. Requirement-use slots

An obligation schema `O` declares a finite family of typed
**attestation-use slots**:

```text
AttUseSlots(O)
```

Each slot has:

```text
slot identity
required attestation type
conjunctive or disjunctive role
optional schema-declared assurance, scope, or validity predicates
```

`AttUseSlots(O)=∅` makes `O` attestation-independent. The slot family belongs to
the obligation schema; neither the evaluator nor the presented witness may
change it.

The earlier notations `Req(O)` and `Req^OR(O)` are views of this slot family.

By [Obligation Truth Layers](obligation-truth-layers.md) §4, every such scope, assurance, or validity
predicate is part of witness semantics and ranges only over the declared,
snapshot-bound query record. Undeclared ambient process state, hidden cache
state, implementation identity, and undeclared deployment state are absent.
Deployment-relative validity may therefore affect a slot only through represented
and declared snapshot-bound material.

For one exact bound attestation `a` at served slot `s`, write:

```text
AcceptAtt_{O,s}(a;w,q)
```

for the conjunction of exactly the scope, assurance, and validity predicates
declared by `s`, evaluated on that declared query record. An omitted optional
predicate contributes `true`. `AcceptAtt` is derived notation for existing
`WitValid` conjuncts; it is not a second validator and does not include the
required-type check, `EvidenceSupport_F`, `Grounded(a)`, or any authority
requirement.

## 3. Explicit attestation binding map

For a witness `w`, the semantic attestation binding is the attestation-slot restriction of the one exact Gate evidence map fixed in the source Gate Evaluation Occurrence:

```text
AttBinding_w : ServedAttUseSlots(O,w)
  -> { a ∈ Artifacts_F | a has the GateAttestation Observation role }.
```

For every served attestation slot `s`:

```text
AttBinding_w(s) = EvidenceUseMap_ε̂(s).
```

No semantic `resolve(AttestationRef)` operation exists. Application strings, database keys, UUIDs, content addresses, or registry handles may be used before construction of the complete admission frame, but Layer K receives the exact semantic artifact.

## 4. Relied-upon attestations

For prepared Gate evaluation `ε̂`, define the exact artifact family:

```text
ReliedUpon(ε̂) := image(AttBinding_w)
```

for the attestation-use slots actually served by the accepted witness. Every semantic attestation reliance that can induce an attestation-dependency edge occurs through this exact retained binding account; there is no second unowned “explicit reliance” union.

## 5. Truth-weak versus truth-dependent requirements

Attestation-requiring obligations have two semantic flavors:

```text
truth-weak:
  OblTrue asserts only a property of the presented bounded artifact,
  such as the existence of a structurally matching handle.

truth-dependent:
  OblTrue asserts a fact whose soundness depends on the source
  obligations of the relied-upon attestations having been true.
```

Truth-weak obligations use the ordinary soundness implication `S(O)`.
Truth-dependent obligations use the attestation-conditional implication
`S_att(O)` defined by [Staged Attestation Groundedness](staged-attestation-groundedness.md).

The distinction is part of the obligation schema's fixed semantics.

## 6. Attestation dependency relation

Artifact-level reliance is primary:

```text
AttReliesOn(ε̂,a)
  iff
  a ∈ ReliedUpon(ε̂).
```

For Successful Gate Crossings `χ₁,χ₂`, crossing-level attestation dependence is derived:

```text
χ₁ ≺ χ₂
  iff
  ProducedGateAttestations(χ₁)
    ∩ ReliedUpon(GateEvaluationRef(χ₂))
    ≠ ∅.
```

Thus the edge is witnessed by one exact relied-upon artifact. No universal crossing-to-single-attestation function is assumed. A crossing that produces no Gate Attestations simply contributes no attestation-derived outgoing edge.

## 7. Non-linearity

Attestations are bounded observation artifacts, not linear resources. Presenting
one does not consume it, and one attestation may be relied upon at several later
Gates.

## 8. Scope

Definitions only. No groundedness, acyclicity, truth, or evaluator-soundness
claim is made here.

---

**Declared prerequisites**

[Bounded Boundary Record](bounded-boundary-record.md) · [Episode Scope](episode-scope.md) · [Gate Attestation](gate-attestation.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Schema](gate-schema.md) · [Obligation Truth Layers](obligation-truth-layers.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Successful Gate Crossing](successful-gate-crossing.md)

**Used as a prerequisite by**

[Staged Attestation Groundedness](staged-attestation-groundedness.md) · [Within-Episode Attestation Independence](within-episode-attestation-independence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
