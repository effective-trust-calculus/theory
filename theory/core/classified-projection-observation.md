[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Classified Projection Observation

## 1. Definition

A **classified projection observation** or `P-Obs` is an Observation Artifact
created by an explicit primary projection effect.

Its static contract contains:

```text
ProjSpec = (
  source_schema,
  projection_function,
  payload_view_schema,
  classification,
  initial_recipient_scope,
  ReqObserve
)
```

## 2. Declared source

The occurrence must bind a typed source already available at its producing locus.

Permitted source families may include:

```text
a local resource occurrence under authorized view access
an available observation artifact
a committed structural record
a boundary-delivered carrier view
a declared external fact admitted at a boundary
```

The source may not be undeclared ambient state or hidden witness internals.

## 3. Projection function

```text
π : SourceView -> PayloadView
```

is fixed by the ActionSpec.

The function determines exactly which semantic view is disclosed. It may redact,
classify, aggregate, or derive a bounded payload according to the declared
contract.

It may not dynamically choose an undeclared richer disclosure class.

For successful execution input `iota`, the ActionSpec private semantics and this
projection declaration are coherent only when:

```text
Payload_pi(Sem_a(iota))
  = projection_function_pi(SourceView_pi(iota)).
```

`Sem_a` is the execution mechanism that returns the payload value; the fixed
projection function is the semantic contract that determines which view of the
declared source that value is allowed to be. Neither is an independent second
payload narrator.

## 4. Authority

Let projection declaration `pi` belong to ActionSpec `a`, and let:

```text
AuthRoles(pi)
```

be the finite authority-use role family declared by `pi`. Those roles are members
of the enclosing `Use_a` family and are therefore assigned by [ActionSpec Semantic Contract](actionspec-semantic-contract.md) to exactly one slot each in the single enclosing requirement
profile `Req_a`.

Define the reached enclosing slots:

```text
Slots_pi
  = {
      q in Slots(Req_a)
      |
      Roles_q intersect AuthRoles(pi) != empty
    }.
```

The projection-local requirement view is derived, not independently declared:

```text
ReqObserve(pi)
  := Req_a |^role AuthRoles(pi).
```

For every `q in Slots_pi`, this view retains the same `SlotId`, structural
demand, and operational restrictions as `q`, with role family:

```text
Roles_q^pi = Roles_q intersect AuthRoles(pi).
```

For an admitted Action Occurrence `tau` with complete match `mu_tau`, define:

```text
muObserve_{tau,pi}
  := mu_tau restricted to Slots_pi.
```

Because `mu_tau` is a complete injective match for `Req_a`, the restricted map is
a complete injective match for `ReqObserve(pi)`, and:

```text
image(muObserve_{tau,pi}) subseteq Foot_cap(tau).
```

Thus a projection declaration creates no second requirement-slot identity,
capability match, reservation, or capability footprint. One enclosing token may
lawfully discharge a projection role and another related role when both belong to
the same enclosing requirement slot. Distinct enclosing slots still require
distinct tokens.

Evidence or source availability does not replace authority.

## 5. Primary effect

After successful commitment, **each admitted projection declaration `pi` creates
exactly one new Observation Artifact** satisfying that declaration's projection
contract. The occurrence therefore creates one or more projection artifacts when
`Proj_a` is nonempty, with aggregate multiplicity exactly `|Proj_a|`, and
contributes those artifacts to the `PO` coordinate of [Primary Effect Projection](primary-effect-projection.md).

Capability reservation and discharge are admission costs, not `DA` merely
because the authorizing tokens cease to be available.

## 6. Production and delivery

The projection occurrence creates the artifact at its producer locus and may
assign a declared initial recipient scope.

Making the artifact available elsewhere is a separate delivery fact. A Boundary
Transaction may coordinate creation and delivery atomically, but the two roles
remain typed separately.

## 7. No authority effect

A projection about a capability does not transfer that capability.

A projection about a resource does not transfer ownership of the resource.

A projection about a Gate verdict does not grant Gate permission.

## 8. No automatic truth amplification

The artifact's assurance class is inherited from its declared source and
projection rules.

Projection does not turn an unverified claim into a stronger fact merely by
re-encoding it.

---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Observation Artifact](observation-artifact.md) · [Primary Effect Projection](primary-effect-projection.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md)

**Used as a prerequisite by**

[Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Observe Adequacy](observe-adequacy.md) · [Primary Declaration Lifecycle](primary-declaration-lifecycle.md) · [Resource Content Non-Disclosure](resource-content-non-disclosure.md) · [Semantic Executor State](semantic-executor-state.md) · [Structural Observation](structural-observation.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
