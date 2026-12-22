[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Local Delivery Declaration Fiber

## 1. Setting

Fix a pipeline-derived, execution-prepared and execution-closed realized
execution problem `X = (F, Sigma_0, Theta, Phi_fail)` and one semantic run over
it. Every event bundle of `X` satisfies [Commit Contract Event Schema](commit-contract-event-schema.md).

Let `tau` be an ordinary Action Occurrence of schema `a` whose successful effect
envelope is owned by the executable group `q`: its `Independent` group, or the
enclosing `Atomic` group when a Boundary Transaction contains `tau`. Let
`LDDecl(tau)` be the family of local delivery references
`LocalDeliveryRef(tau,pi,delta)`, `delta in LocalDel_a(pi)`
([Action Occurrence](action-occurrence.md) §5, [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §13).

Suppose `q` commits in the run. Write

```text
Del^loc_tau
```

for the DeliveryCommitments published in that step by roles `LDRoleKey(r)`,
`r in LDDecl(tau)`, of the ordinary local-delivery role family of
[Commit Contract Event Schema](commit-contract-event-schema.md) §3. No other role is classified here.

## 2. Theorem (local delivery declaration fiber)

Define the **local delivery lifecycle map**

```text
g_LD^tau : Del^loc_tau -> LDDecl(tau)

g_LD^tau(d) = r   iff   d is published by the role LDRoleKey(r),
```

and for `r` in `LDDecl(tau)` the **local delivery declaration fiber**

```text
LDFiber_tau(r) = { d in Del^loc_tau | g_LD^tau(d) = r }.
```

Then:

1. `g_LD^tau` is a well-defined total function.
2. If `q` commits Success, `g_LD^tau` is a bijection, so
   `|LDFiber_tau(r)| = 1` for every `r` in `LDDecl(tau)`. Moreover no
   DeliveryCommitment outside `Del^loc_tau`, in any group, discharges a member
   of `LDDecl(tau)`: none has it as its contract reference.
3. **Declaration fidelity.** For every `d` in `Del^loc_tau` with
   `g_LD^tau(d) = LocalDeliveryRef(tau,pi,delta)`:

   - `contract_ref(d) = LocalDeliveryRef(tau,pi,delta)`;
   - `commit_origin(d) = (q, LDRoleKey(tau,pi,delta))` and `boundary_refs(d)` is empty;
   - `source_view(d)` is `srcview_a(pi,delta)` of the projection artifact of
     `pi`, and `delivery_schema(d) = destschema_a(pi,delta)`;
   - `transform_witness(d)` is the declared step sequence `transform_a(pi,delta)`,
     and `receiving_view(d) = ⟦transform_a(pi,delta)⟧_P(source_view(d))`;
   - `receiving_locus(d) = source_locus(d) = loc(tau)`, admitted by
     `recipient_a(pi,delta)`;
   - `support_anchor(d)` is committed in the same step by
     `LCSRoleKey(tau,pi,delta)`. Its reference contains
     `(e_delta, gamma_delta)`, where `e_delta` is the
     `LocalDeliverySupportPlan` edge keyed by `(tau,pi,delta)`. Its item
     `gamma_delta` preserves `supprole_a(pi,delta)`.

   `DeliveryId(d)` is the supplied value of the exact admission-reserved
   `LocalDeliveryIdClaim_tau(pi,delta)` retained by [Action Occurrence](action-occurrence.md).
4. **Two readouts.** `g_LD^tau(d)` is determined by `contract_ref(d)` alone.
   In the current ordinary local-delivery realization, where the reference of
   `support_anchor(d)` is exactly `PathSupportRef_F((e_delta, gamma_delta))`,
   it is also determined by that reference alone, and the two readouts agree.
   The same holds in any frame that adopts the optional isolation law
   (D-P5A-11): no anchor reference of `LCSRoleKey(r)` contains the
   `LocalDeliverySupportPlan` incidence of another subdeclaration. Without that
   law, in other frames the anchor contains its own edge but may not identify it
   alone.
5. If `q` commits `DeclaredFailure(c)`, `Del^loc_tau` is empty.

The theorem holds equally when two subdeclarations of one projection have
identical content: their indices, references, role keys, edges and fibers stay
distinct.

> **Proof**
> **(1) Total and well defined.** By definition each `d` in `Del^loc_tau` is
> published by some `LDRoleKey(r)`. A committed event has identity
> `(q,RoleKey)` ([Commit Contract Event Schema](commit-contract-event-schema.md) §2), so its publishing role
> is unique. Distinct references have distinct keys (LD-EXIST), so `r` is
> unique. Every key names a member of `LDDecl(tau)` (LD-MEMBER).
>
> **(2) Bijective on Success.** *Surjective:* for every `r` the Success schema
> contains `LDRoleKey(r)` (LD-EXIST). On Success, [Semantic Commit Step](semantic-commit-step.md)
> §§2–3 commit exactly one DeliveryCommitment for `r`, published by that role.
> *Injective:* the role publishes exactly one DeliveryCommitment
> ([Commit Contract Event Schema](commit-contract-event-schema.md) §3), and role keys are unique within `q`
> (§1). The last sentence of (2) is LD-RESERVE: discharge of a local delivery
> reference, the meaning of having it as `contract_ref` ([Typed Delivery](typed-delivery.md) §1),
> is reserved to its own role.
>
> **(3) Declaration fidelity.** These are the field equations of the
> `LDRoleKey(tau,pi,delta)` template and the anchor clause of the
> `LCSRoleKey(tau,pi,delta)` template ([Commit Contract Event Schema](commit-contract-event-schema.md) §§1, 3).
> The locus clause and the typing of the step sequence are the validity
> conditions of [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §13.
>
> **(4) Two readouts.** `LocalDeliveryRef(tau,pi,delta) = (tau,pi,delta)`
> ([Action Occurrence](action-occurrence.md) §5) is read off `contract_ref(d)`. In the current
> realization the anchor's reference is the singleton
> `((e_delta, gamma_delta))` ([Commit Contract Event Schema](commit-contract-event-schema.md) §1). Its one edge
> is keyed by exactly one subdeclaration, which is `delta`. Under the isolation
> law the reference contains its own support incidence and no incidence of
> another local-delivery subdeclaration. Even if the path repeats that incidence
> or contains other kinds, the only local-delivery declaration key it exposes is
> `delta`. In both cases the two readouts return `g_LD^tau(d)`.
>
> **(5) Declared failure.** LD-SUCC. □

## 3. Representation invariance

Let `T1` and `T2` be traces over the same `X` with `T1 ~=_exec T2`, witnessed by
the isomorphism `phi` of [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md). Suppose `q`
commits in `T1`. For `d` in `Del^loc_tau(T1)` published by event `epsilon`,
let `phi(d)` be the DeliveryCommitment published by `phi(epsilon)`. Then
`phi(d)` lies in `Del^loc_tau(T2)` and

```text
g_LD^tau(phi(d)) = g_LD^tau(d).
```

> **Proof**
> Let `g_LD^tau(d) = LocalDeliveryRef(tau,pi,delta)`, so `epsilon` is published
> by `LDRoleKey(tau,pi,delta)` in `q`. [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md)
> §2 fixes `CommitGroupId`s and `ActionOccurrenceId`s, and §3 preserves the
> explaining group. §7 preserves each DeliveryCommitment together with its
> publishing role key, its contract reference and its own committed support
> anchor. The key `LDRoleKey(tau,pi,delta)` and the reference `(tau,pi,delta)`
> consist of the fixed `ActionOccurrenceId` `tau` and the schema-local indices
> `pi` and `delta`. Neither index is a fresh identity, so the permitted renaming
> leaves both unchanged. Hence `phi(epsilon)` is published in `q` by
> `LDRoleKey(tau,pi,delta)`, so `phi(d)` lies in `Del^loc_tau(T2)` and
> `g_LD^tau(phi(d)) = LocalDeliveryRef(tau,pi,delta)`. □

The DA and PO lifecycle of [Primary Declaration Lifecycle](primary-declaration-lifecycle.md) §8 notes that
extensional duplicate declarations may become indistinguishable once the
retained relation is erased. Here the retained relation is carried by the
publishing role key and the `contract_ref` field of the committed record, both
preserved. Commitments of two subdeclarations with identical content therefore
stay distinguished under `~=_exec`.

**Consumers of `~=_exec`.** [Execution Confluence](execution-confluence.md) builds its correspondence
from the fixed `Theta` bundles of [Local Commit Determinacy](local-commit-determinacy.md), which are unique
up to typed fresh-name renaming. Role keys and contract references are fixed in
`Theta` and contain no fresh name, so the correspondence it constructs meets the
Causal Execution Trace Equivalence §7 clause without change. The Layer E fixed-group and group-bijection
cross-problem transports move every role key fieldwise with `Theta`, and so move
these keys with the rest. No consumer statement changes.

## 4. Scope

- **Ordinary local delivery only.** Gate delivery roles, their declaration
  identity `DeliveryDeclarationId(b,s)` and any Gate `contract_ref` content are
  not addressed. No other delivery or carriage-support family is classified.
  Ordinary local delivery is producer-local. Delivery to another locus is Gate
  delivery and outside this theorem, including for occurrences contained in an
  Atomic group.
- **Not an availability result.** A DeliveryCommitment is
  availability-independent ([Typed Delivery](typed-delivery.md) §1). Nothing here derives local
  availability, effective delivery or observer visibility, and no visibility
  profile is fixed.
- **Profile-supplied declarations.** Local delivery subdeclarations exist only
  when the selected profile supplies such a declaration language. With none,
  `LDDecl(tau)` is empty and the theorem holds vacuously.
- **Layer R input.** The edge `e_delta` and its uniqueness come from realization,
  through the anchor clause of [Commit Contract Event Schema](commit-contract-event-schema.md) §1. No new Layer R
  obligation is introduced, and no node-family, co-location or origin-index law is
  used.
- **No implementation or Rust correspondence** is asserted.

## Other Notes:
Metavore manually changed version and replaces_version

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Causal Execution Trace Equivalence](causal-execution-trace-equivalence.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Semantic Commit Step](semantic-commit-step.md) · [Typed Delivery](typed-delivery.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
