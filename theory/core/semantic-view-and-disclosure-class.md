[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Semantic View and Disclosure Class

## 1. Purpose

ETC must distinguish:

```text
an object or event exists
one bounded semantic view of it is represented
that view is carried or produced
that view is available at one locus
that locus is permitted to act on the referent
```

None of these statements implies the next without a separate typed rule.

## 2. Profile-relative semantic view

For visibility interpretation `P`, a **semantic view** is a finite typed
representation of exactly the semantic content eligible for carriage,
production, presentation, delivery, or local availability.

Write:

```text
v : View_P
```

The universe `View_P` is supplied by the lawful visibility interpretation. ETC
does not require one universal closed sum of concrete view variants.

A profile may support views concerning, for example:

```text
resource identity, lifecycle, content, or lineage
capability identity, scope, or bounded provenance
Observation Artifacts and their payloads
version or derivation facts
bounded boundary records
attestations
opaque handles
declared external facts
```

These examples do not grant undeclared views and do not require every lawful
profile to encode them with the same constructors.

## 3. View family

Every semantic view has a typed family:

```text
family_P(v) : ViewFamily_P
```

The family fixes the kind of semantic subject and interpretation of the view.
A human-readable label attached to bytes is not sufficient typing.

Examples of distinct families include:

```text
resource content
resource identity
resource lifecycle
resource lineage
capability identity
capability authority summary
observation artifact
boundary record
attestation
opaque handle
```

A profile may refine these families. It may not erase distinctions needed by the
ETC theorem that it claims to instantiate.

## 4. View class

Every semantic view has a finite declared class:

```text
class_P(v) : ViewClass_P
```

The class records the profile's schema-level interpretation of the payload, such
as identity-only, lifecycle metadata, bounded content projection, lineage fact,
manifest item, or attestation reference.

The class is part of the semantic contract.

## 5. Disclosure class

Every semantic view has disclosure metadata:

```text
disc_P(v) : DisclosureClass_P
```

A disclosure class may constrain:

```text
eligible producing loci
eligible receiving loci
permitted Gate transfer slots
classification or sensitivity
portability
episode scope or expiry
whether a further declared transformation is permitted
```

Disclosure metadata is not authority. It does not itself create a delivery or
make the view available.

**First-scope finite interpretation (O1-A1).** A selected finitary-static profile evaluates disclosure restrictions only through the finite, closed-read `DiscOf_P`, `DiscInterp_P` and `ArtifactViewDiscCompat_P` tables ([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §2.2b). A source contract declares a `DName`, not a runtime-discovered profile class. The result restricts proposals and grants no production, delivery, Base, local availability, resource or capability authority.

## 6. Semantic equivalence

Profiles may use several representations of the same semantic view.

Write:

```text
v ≃_P w
```

when `v` and `w` have the same profile-relative semantic meaning.

`≃_P` is an equivalence relation. Every compatibility, refinement, production,
presentation, delivery, and availability judgment must respect it.

Raw struct equality is one possible implementation of `≃_P`, not a theory
requirement.

## 7. Information preorder

Write:

```text
v1 ≼_P v2
```

when `v1` reveals no more semantic content than `v2` under one declared typed
comparison.

Thus `v2` is at least as informative as `v1`.

`≼_P` is reflexive and transitive modulo `≃_P`.

This is an information relation, not a disclosure permission relation. A
recipient may be prohibited from receiving `v1` even when `v1 ≼_P v2`.

## 8. Typed separation and default incomparability

View-family separation is default-deny.

Identity, lifecycle, lineage, provenance, boundary-record, attestation,
opaque-handle, and content views do not compare across families unless `P`
provides an explicit typed comparison rule.

In particular, a non-content view does not refine to resource or capability
content merely because it concerns the same referent.

## 9. Compatibility

A carriage, observation, presentation, or delivery slot `s` is compatible with
view `v` only when:

```text
Compatible_P(v,s)
```

holds under the declared schema.

Compatibility must preserve the profile's required typing, classification,
recipient, origin, assurance, and episode restrictions.

Compatibility is not inferred from graph adjacency, identifier equality, or a
shared source object.

**Separation.** View/schema `Compatible_P`, complete artifact classification, and interpreted Gate source/slot compatibility are distinct. Name equality or a positive finite table entry cannot waive other restrictions.

## 10. Source and payload views

One source object may support several non-equivalent views.

For a resource occurrence `ρ`, a profile might represent:

```text
identity view of ρ
lifecycle view of ρ
content projection of ρ under schema π
lineage view involving ρ
```

Carrying or making one available does not carry or make the others available.

## 11. Refinement does not itself create availability

From:

```text
v1 ≼_P v2
Avail(v2,λ)
```

ETC does not infer `Avail(v1,λ)` without a declared Base introduction or Typed
Delivery using a lawful transformation.

This keeps availability finitely witnessed and prevents a profile's abstract
preorder from becoming an implicit disclosure engine.

## 12. Snapshot-local finiteness

A lawful profile may have an open or infinite schema universe.

For every finite Visibility Snapshot, however, the represented view support is
finite and consists only of views named by committed carriage, Base facts,
produced observations, carrier presentations, and delivery commitments.

## 13. Non-identifications

A semantic view is not automatically:

```text
a resource
a capability token
an Observation Artifact
a Gate attestation
proof that its payload is true
permission to act on its referent
```

Those roles require their own typed objects and rules.

## 14. Default-deny reading

When no semantic view is declared, the safe reading is:

```text
no ETC-semantic disclosure is represented
```

The existence of a dependency, derivation, shared identifier, structural record,
trace event, or carrier does not fill the missing declaration.

---

**Declared prerequisites**

[Locus](locus.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Classified Projection Observation](classified-projection-observation.md) · [Gate Obligation Opacity](gate-obligation-opacity.md) · [Local View Availability](local-view-availability.md) · [Observation Artifact](observation-artifact.md) · [Pattern Substitution Interface](pattern-substitution-interface.md) · [Presentable Semantic Carrier](presentable-semantic-carrier.md) · [Resource Content Non-Disclosure](resource-content-non-disclosure.md) · [Typed Delivery](typed-delivery.md) · [Typed Semantic Carriage](typed-semantic-carriage.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md) · [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
