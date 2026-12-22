[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Primary Declaration Lifecycle

## 1. Purpose

Ordinary `DA` and `PO` effects are occurrence-level primary coordinates, but
several static declarations may inhabit one occurrence. The **primary declaration
lifecycle** retains which admitted declaration-plan produced each committed DA or
PO contribution without turning schema-local declaration identity into an
observer-visible field or a new authority object.

This note owns declaration-origin retention. It does not redefine the six primary
coordinates.

## 2. Structural declaration-plan references

For an admitted ordinary occurrence `tau`, [Action Occurrence](action-occurrence.md) fixes:

```text
AuthMutPlanRef(tau,m) := (tau,m)    for m in AuthMut_a
ProjPlanRef(tau,pi)   := (tau,pi)   for pi in Proj_a.
```

These are structural references inside one occurrence contract. They are not
fresh root identifiers, capabilities, Observation Artifacts, Base facts, or
portable lookup keys.

## 3. Layer K closure

Admission instantiates exactly one `AuthMutPlan(tau,m)` for every `m in
AuthMut_a` and exactly one `ProjPlan(tau,pi)` for every `pi in Proj_a`.

For authority mutation, the plan retains the exact declaration-level finite
transformation contract, including its selected transforming-source lines, successful source dispositions, finite nonempty planned output-capability family `AuthOut^plan_tau(m)`, and the instantiated declaration pairing

```text
j -> mu_tau(dom_m(j)).
```

Distinct AuthMut plans cannot own the same transforming source line, although they may cite the same non-transforming support/authorization slot where the ActionSpec permits that shared role.

For projection, the plan retains the exact bound source, fixed projection
function/schema, classification, recipient contract, authority-role restriction,
local-delivery subdeclarations, and its one reserved Observation identity
`ProjObsIdPlan_tau(pi)` ([Action Occurrence](action-occurrence.md) §5).

## 4. Layer R closure

[Action Occurrence Realization](action-occurrence-realization.md) and [Realization Footprint](realization-footprint.md) preserve exactly
one declaration-indexed realized plan role for every structural plan reference.
Layer R may refine one plan into several representation incidences, but it may
not:

```text
drop an admitted primary declaration;
merge two declaration origins;
split one declaration into independently committable declarations;
rematch a realized role to a different declaration.
```

Representation identity is not declaration identity.

## 5. Layer E declaration-origin retention

For a successfully committed ordinary occurrence—whether its effects commit in
an `Independent` group or as a contained occurrence inside one successful
`Atomic` Boundary Transaction—the fixed [Commit Contract Event Schema](commit-contract-event-schema.md) and
[Semantic Commit Step](semantic-commit-step.md) associate every committed DA or PO contribution with
exactly one structural plan reference.

Define the canonical lifecycle maps:

```text
g_DA^tau : DA_tau -> AuthMut_a
g_PO^tau : PO_tau -> Proj_a
```

by:

```text
g_DA^tau(d) = m
  iff the unique primary-authority event role publishing d belongs to
      DARoleKeys(tau,m);

g_PO^tau(o) = pi
  iff the unique classified-projection publication role for o is
      PORoleKey(tau,pi).
```

For DA, the event-role family is fixed exactly by schema output position: `DARoleKeys(tau,m) = {DARoleKey(tau,m,j) | j in Index(AuthOut_a(m))}`; the corresponding reserved fresh capability `AuthOut^plan_tau(m)[j]` is typed event support, not part of the RoleKey. For PO there is exactly one `PORoleKey(tau,pi)`; the reserved `ProjObsIdPlan_tau(pi)`, whose supplied value is the committed artifact's `ObservationId`, is typed event support, not part of the RoleKey. The maps are total and functional because these declaration-indexed event-role families are disjoint and exhaustive over the occurrence's ordinary DA/PO publication roles, and no primary contribution is published by two such role keys.

Define the **authority declaration fiber** and **projection declaration fiber**:

```text
DAFiber_tau(m) = { d in DA_tau | g_DA^tau(d)=m }
POFiber_tau(pi) = { o in PO_tau | g_PO^tau(o)=pi }.
```

Therefore:

```text
DA_tau = disjoint-union_{m in AuthMut_a} DAFiber_tau(m)
PO_tau = disjoint-union_{pi in Proj_a} POFiber_tau(pi)

|DAFiber_tau(m)| = |AuthOut^plan_tau(m)| >= 1
|POFiber_tau(pi)| = 1.
```

## 6. Outcome boundary

The lifecycle relation exists as admitted/realized plan structure before
execution, but committed DA/PO fibers exist only on Success.

On `DeclaredFailure` or pre-commit abort:

```text
no successful DA declaration fiber commits;
no successful PO declaration fiber commits.
```

The upstream plans are not thereby erased from the admitted/realized contract.
Failure is not reinterpretation of a primary declaration.

## 7. No disclosure or authority promotion

Declaration-origin retention is proof-relevant semantic structure. It does not by
itself:

```text
publish a new Observation Artifact;
widen artifact_view or payload_view;
create Base availability;
create a DeliveryCommitment;
grant or transfer authority;
make a schema-local declaration id globally resolvable.
```

An Observation Artifact may keep `origin(o)=tau` as its generic semantic origin.
The exact `ProjPlanRef(tau,pi)` relation is a separate lifecycle incidence.

## 8. Representation invariance

Permitted Layer-R representation changes preserve the structural plan
correspondence. Within one fixed assembled `Theta(q)`, the declaration-indexed event roles preserve the same plan references. [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) already preserves primary/auxiliary role and Observation Artifact production roles under the same fixed realized problem. Because the DA/PO role keys are declaration-indexed and DA keys are schema-positional, that existing role-preservation clause preserves declaration origin; no strengthening of `~=_exec` is required.

The lifecycle maps are not reconstructed from payload equality, endpoint similarity, or artifact metadata. Extensional duplicate declarations may remain indistinguishable after erasing this retained relation.

## 9. Scope

This note covers ordinary Action Occurrences in both Independent and Atomic containment. Ordinary cross-locus capability relocation is outside this lifecycle and remains transaction-native Boundary Transaction structure. Boundary-level direct capability mutation and Gate records retain
their existing Boundary Transaction ownership.
No boundary-level projection-creation channel is introduced.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Action Occurrence Realization](action-occurrence-realization.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Classified Projection Observation](classified-projection-observation.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Primary Effect Projection](primary-effect-projection.md) · [Realization Footprint](realization-footprint.md) · [Semantic Commit Step](semantic-commit-step.md)

**Used as a prerequisite by**

[Successful Primary Declaration Nonvoidness](successful-primary-declaration-nonvoidness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
