[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Observe Adequacy

## 1. Statement

Every completed well-formed ordinary Action Occurrence `τ` pure for `PO` is a
finite Observe generator instance preserving its source, projection,
classification, authority, and local-availability envelope.

## 2. Pure Observe premise

```text
PO_τ ≠ ∅
LS_τ = LE_τ = LC_τ = DA_τ = DC_τ = ∅.
```

Each artifact in `PO_τ` is a [Classified Projection Observation](classified-projection-observation.md) produced by a
declared projection specification.

## 3. Source discipline

For each projection artifact, the occurrence retains:

```text
a typed source binding available at loc(τ)
a fixed projection function
a bounded payload-view schema
the successful Sem_a payload equal to that function applied to the declared source view
a classification
an initial recipient scope
the derived `ReqObserve(pi)` view of the enclosing `Req_a` and the restricted match `muObserve_{tau,pi}`
```

Hidden witness internals, undeclared ambient state, and another locus's private
interior are not valid local sources.

## 4. Production versus delivery

The Observe instance creates the projection artifact.

Later delivery of that already existing artifact is a separate visibility or
boundary fact. A Boundary Transaction may coordinate production and delivery,
but the roles remain typed separately.

## 5. Authority discipline

The projection-local match is not a second admission decision. By [Classified Projection Observation](classified-projection-observation.md), it is the restriction of the occurrence match:

```text
muObserve_{tau,pi} = mu_tau | Slots_pi.
```

Its image is therefore a subfamily of the one selected occurrence footprint
`Foot_cap(tau)`. The same enclosing requirement slot may support several related
roles without multiplying linear use; no projection-local token is reserved or
consumed independently.

Reservation and successful discharge remain admission costs, not `DA`. Evidence
and source availability do not substitute for authority.

## 6. Direct witness

Use the completed occurrence envelope itself as the Observe instance, preserving:

```text
ActionOccurrenceId
producer locus
source bindings
projection functions and coherent successful payloads
artifact identities
classifications and recipient scopes
capability match
deterministic projection semantics
structural records
```

## 7. Proof

The occurrence is well formed and has primary support exactly `{Observe}`. Its
committed `PO` family already consists of the required classified projection
artifacts, and the source and authority contracts remain intact. Therefore the
occurrence itself is the matching Observe generator instance. □

## 8. Scope

The lemma proves adequacy inside the accepted `PO` vocabulary. It does not prove
that every semantic fact is projectable or that every possible observation-like
mutation belongs to `PO`.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Classified Projection Observation](classified-projection-observation.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Local View Availability](local-view-availability.md) · [Primary Effect Projection](primary-effect-projection.md)

**Used as a prerequisite by**

[Pure-Role Generator Adequacy](pure-role-generator-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
