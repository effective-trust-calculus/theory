[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Closed ETC Primary Effect Signature

## 1. Purpose

ETC Core needs an explicit answer to:

```text
Which kinds of committed semantic change count as primary effects
inside the current calculus?
```

That answer is a scope declaration. It is not silently derived from the older
root commitments.

## 2. Primary carrier boundary

The current ETC Core primary semantic carrier boundary is represented by:

```text
S_core = (
  Σ_R*,
  L_res,
  Γ*,
  O_P*,
  B*
)
```

where:

```text
Σ_R*:
  resource identities, current occurrences, lifecycle, revision,
  and unique owner locus

L_res = (V, D_res):
  same-identity version succession and event-labelled semantic derivation

Γ*:
  locus-indexed live capability tokens, availability, scope,
  ownership, and represented authority provenance

O_P*:
  classified projection-observation artifacts and their declared
  initial recipient scopes

B*:
  successful dynamic boundary crossings and their exact committed
  transfer manifests
```

Static Gate schemas, Pattern syntax, and FlowGraph plans are not mutable members
of `B*`.

## 3. Primary contribution families

A **primary semantic contribution** is one committed effect whose declared role
changes the ETC Core carrier boundary rather than merely recording admission,
representation, or diagnostic history.

The current finite contribution signature is:

```text
Π_primary(x) = (LS_x, LE_x, LC_x, DA_x, PO_x, DC_x)
```

with:

```text
LS:
  ancestorless output occurrences

LE:
  successorless retired input occurrences

LC:
  event-labelled D_res incidences

DA:
  primary capability-state mutations

PO:
  newly committed classified projection artifacts

DC:
  successful boundary-discontinuity records Disc(χ)
```

Every coordinate is a finite typed family preserving multiplicity and origin.

## 4. Coordinated effects

One semantic transaction may change several carrier components.

Examples:

```text
capability relocation across a Gate:
  DA + DC

local transformation followed by classified projection in one atomic envelope:
  LC + PO

resource relocation across a Gate without revision:
  DC, with the exact carrier movement inside the Disc manifest
```

The same transaction may therefore be mixed without making any elementary
contribution ambiguous.

The relocation asymmetry is deliberate. Capability state has ordinary local
mutation modes, so capability relocation is a `DA` mutation additionally carried
by `DC`. A live resource owner locus has no local relocation mode in current
Core: every such change is Gate-mediated. Its complete elementary representation
is therefore the manifest-bearing `DC` contribution, not a seventh coordinate.

## 5. Version succession

`V` is part of the represented resource carrier but is not a seventh primary
coordinate.

For a lawful same-identity Advance, every new `V` fact is paired with the exact
same-identity `D_res` incidence and is therefore represented under `LC`.

A version edge with no supporting action-local derivation is not a well-formed
committed Advance.

## 6. Admission and execution effects

The following can change operational state without being primary contributions:

```text
capability reservation
admission-cost discharge, including the discharge of a reservation whose
  declared failure class fixes Spend
noncommit release of a reservation, whether by operational abort, by terminal
  blockage before the owning group's own commit, or by a declared failure class
  that fixes Release
evidence-use references
fresh-name claims that never commit
realization-node publication
journal order
```

A declared-failure terminal disposition therefore adds no seventh coordinate
under §11. It selects between two already non-primary capability transitions; it
introduces no new primary state carrier and no irreducible mutation mode.

Their semantics remain governed by their own contracts. Excluding them from the
primary signature does not mean they are nonexistent or irrelevant.

## 7. Auxiliary and derivative records

The following are non-primary by default:

```text
Structural Observations
bounded Gate evaluation or crossing records
Gate Attestations
capability-provenance records
resource-derivation records that merely represent an LC fact
implementation logs
diagnostics
trace packaging
```

Each must be:

```text
a deterministic representation of a primary or control fact;
a bounded assurance artifact;
an admission or outcome record;
or outside committed ETC semantic state.
```

If such an object acquires an independent irreducible postcondition, the current
signature is not closed.

## 8. Outcomes outside the primary signature

The six coordinates do not claim to exhaust:

```text
admission rejection
execution failure
Gate refusal or abort
residual Pattern syntax
Ordered Choice selection
blockage
diagnostic classification
assurance strength
```

Those are semantically important outcome dimensions. They are not primary
carrier contributions merely because they affect what happens next.

## 9. Closure condition

The ETC Core primary-effect signature is **closed** when every committed primary
semantic contribution of every well-formed internal occurrence or boundary
transaction is represented in exactly one of:

```text
LS ⊎ LE ⊎ LC ⊎ DA ⊎ PO ⊎ DC.
```

A complete transaction may contribute to several summands. One typed elementary
contribution inhabits one summand.

"Represented" includes manifest-borne carrier movement: a resource owner-locus
change inhabits the `DC` contribution whose manifest records it and inhabits no
other summand.

## 10. Scope character

This definition chooses the **core-scope route**:

```text
ETC Core is the calculus whose primary effects are represented by S_core
and the six-coordinate signature above.
```

A stronger future theorem may attempt to derive this boundary from more primitive
trust commitments. That result is not assumed here.

## 11. Extension criterion

A proposed effect extends the signature when it introduces:

```text
a new primary state carrier;
a new irreducible mutation mode not represented by an existing coordinate;
or an auxiliary record with independent primary semantics.
```

The new effect must be declared as an extension. It may not be relabelled as one
of the six merely to preserve a basis claim.

## 12. Non-circularity

The definition does not say:

```text
an effect is primary because a generator names it.
```

Primary status comes from the semantic carrier contract. Generator theory later
associates roles with the already declared coordinates.

---

**Declared prerequisites**

[Classified Projection Observation](classified-projection-observation.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Local Capability Context](local-capability-context.md) · [Primary Effect Projection](primary-effect-projection.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Version Succession](version-succession.md)

**Used as a prerequisite by**

[Closed-Signature Generator Role Exhaustion](closed-signature-generator-role-exhaustion.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Generator Theory Boundary](generator-theory-boundary.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
