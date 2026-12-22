[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Semantic Commit Step

## 1. Step relation

If:

```text
Ready_X(S_E,q),
```

then one semantic attempt applies `Theta(q)` atomically and produces exactly one
of:

```text
S_E --q:Success--> S_E'

S_E --q:DeclaredFailure(c)--> S_E'.
```

There is no intermediate stored `Ready` or `Running` semantic status. Selection
and implementation work occur below the semantic commit boundary; the semantic
transition is the atomic change from Pending to its terminal outcome together
with the declared state and event publications.

The attempt may use many implementation operations. It has one semantic commit
boundary.

## 2. Successful independent occurrence

For an Independent group grounded in one Action Occurrence, success commits
exactly the admitted successful envelope:

```text
resource disposition and output occurrences
V and D_res facts
for every admitted `AuthMutPlan(tau,m)`, exactly one declaration-grounded primary authority mutation contribution for each schema output position `j in Index(AuthOut_a(m))`, carrying the reserved fresh output capability `AuthOut^plan_tau(m)[j]` as typed support
for every admitted `ProjPlan(tau,pi)`, exactly one declaration-grounded classified projection artifact, published under its reserved `ProjObsIdPlan_tau(pi)`
exactly one auxiliary record for every admitted AuxPlan(tau,z)
capability reservation disposition
committed carriage or delivery instances, including, for every admitted
  LocalDeliveryRef(tau,pi,delta), exactly one committed local carriage-support
  anchor and exactly one DeliveryCommitment
```

The primary DA and PO families are therefore declaration-exhaustive on Success:
no admitted `AuthMutPlan` has an empty committed image and every admitted
`ProjPlan` has exactly one committed artifact. Every committed DA/PO contribution
is associated with exactly one structural plan reference by the fixed event
schema; Layer E may not infer or rematch that origin
from endpoint similarity, artifact payload, or representation spelling.

The ordinary local-delivery family is likewise declaration-exhaustive on
Success. The anchor and the DeliveryCommitment of each admitted reference are
published by its roles `LCSRoleKey(tau,pi,delta)` and `LDRoleKey(tau,pi,delta)`
in this one step ([Commit Contract Event Schema](commit-contract-event-schema.md) §3). The commitment's
contract reference and declared fields are those of that same reference.

For each auxiliary item, the committed record preserves `AuxRef(tau,z)`, its
declared record schema/class, locus, and static metadata, and places exactly the
payload selected by the successful `Sem_a` result into the distinguished
`AuxPayloadRole_z : PayloadSchema_z` field of `RecordSchema_z`. No
undeclared auxiliary record may appear.

The completed object then receives its [Primary Effect Projection](primary-effect-projection.md). Auxiliary
records remain outside that primary projection unless one is misclassified and
has an independent primary postcondition, in which case the contract is not
well formed under the closed-signature doctrine.

### 2.1 Output registration, owner and content

For an Independent group grounded in ordinary occurrence `τ` at `λ = loc(τ)`,
with `Sem_a` result `Success(out, …)`, the committed resource outputs are
exactly:

```text
registration  for every y in Out_a, ρ_y = β_out^plan_τ(y) becomes current:
                Fresh:        Σ_R(r) = (T, Live, 0)
                Preserve(x):  (r,k) V (r,k+1), current(r) = (r,k+1)
owner         owns(λ, r) for every output identity r
content       Σ_C(ρ_y) = out_y   (Resource Occurrence and Lifecycle §1.1)
```

The content entry is written once, by this step, for the exact occurrence.
[Unique Ownership](unique-ownership.md) already requires one owner, and this clause names it. The
same step discharges every planned resource claim of `τ` ([Staged Admission Ledger](staged-admission-ledger.md)
§3.1): its Borrow commits as a non-mutating use of the now-current
occurrence.

For an ordinary occurrence contained by an Atomic Boundary Transaction group,
the same registration, owner and content clauses hold at the group's single
commit. Any owner change made by the transaction's resource-placement plan is
applied by §3.

## 3. Successful atomic Boundary Transaction

For an Atomic Boundary Transaction group, success commits in one transition:

```text
all contained successful local occurrence effects
all source and receiver ownership updates
all carrier deliveries
all declared authority and projection payload effects
one Successful Gate Crossing and Disc contribution
all bounded boundary records and attestations allowed by the contract
all capability dispositions
```

For every contained ordinary occurrence `tau`, the committed local-occurrence
subenvelope satisfies the same declaration lifecycle as an Independent success:
every contained `AuthMutPlan(tau,m)` publishes exactly its output-indexed declaration-grounded DA contribution family and every contained `ProjPlan(tau,pi)` publishes exactly
one declaration-grounded projection artifact under its reserved `ProjObsIdPlan_tau(pi)`, and every contained
`LocalDeliveryRef(tau,pi,delta)` publishes exactly one committed local
carriage-support anchor and one DeliveryCommitment. All of those roles belong to the
Atomic group's one event schema and commit at the same transaction boundary.
Transaction-native direct boundary DA remains separately owned by
`CapabilityPlan_b`. For each direct boundary capability-output position
`(s,k,i)` the Atomic Success consumes exactly its
`GateCapOutClaim_b(s,k,i)` and publishes one `DA^boundary_b` contribution
under `BoundaryDARoleKey(b,s,k,i)` with the **same** reserved
`CapOut^plan_b(s,k,i)` as `CapId`. The output's record fields, exact source,
provenance and terminal disposition are the K-fixed values of
Atomic Boundary Semantic Contract §5.2; the source disposition occurs in
this same all-or-none step. The event is not a second contained-Action
`DARoleKey`, and neither the role nor the supplied name generates authority
outside the retained Boundary Transfer Contract §11 witness.

The Gate part of the successful envelope is likewise declaration-exhaustive.
For every retained member `j ∈ StructuralRecordPlan_b`, the step publishes
exactly one Observation Artifact under `StructuralRecordRoleKey(b,j)`; for an
attestation member this is the specialization of
[Commit Contract Event Schema](commit-contract-event-schema.md) §5, not a second publication. For every closed
`GateDeliveryPlan_b(s) ∈ GateDeliveryPlanSet_b`, the step publishes exactly one
committed compact Gate carriage-support anchor under `GCSRoleKey(b,s)` and exactly
one `DeliveryCommitment` under `GDRoleKey(b,s)`, with the fields fixed by
[Commit Contract Event Schema](commit-contract-event-schema.md) §3.1. These roles belong to the Atomic group's
one event schema and commit at the same boundary as the crossing. They are
distinct from the `LocalDeliveryRef` roles of contained ordinary occurrences.
The step publishes no Gate delivery without a closed plan. A delivery role
creates no source artifact; a same-step record source is published only by its
own `StructuralRecordRoleKey`. No Gate role derives a Base fact or local
availability
([Boundary Transaction Envelope](boundary-transaction-envelope.md) §§8, 11).

No proper subset is semantically observable as committed.

## 4. Declared failure

A declared failure commits:

```text
one terminal Failed status for q
the bounded failure event family fixed by Theta(q)
the direct-failure staged-claim finalization fixed by `Theta(q)` — derived from
  the admitted ActionSpec/occurrence failure authority rule for an ordinary group, and
  supplied by the valid `AtomicClosure(q)` for an Atomic group
the newly required blocked statuses for
  DeltaB = B(S_fail ∪ {f}) \ B(S_fail)
the blocked-noncommit staged-claim cleanup
  { BlockedNoncommitClaimFinalization(r) | r in DeltaB }
the monotone record delta
  E_block(S_fail ∪ {f}) \ E_block(S_fail)
```

After the step, the semantic state contains exactly the closure and causal record family determined by the enlarged failure-fact set, and no newly Blocked group retains an outstanding staged claim in `ReservationState`.

It creates no output occurrence, owner fact or `Σ_C` entry. The direct-failure
and blocked-noncommit finalizations above release planned resource claims
together with the other staged claims, including every `ProjObsIdPlan_tau(pi)`;
no projection `ObservationId` is published.

It commits none of the group's successful effects, including no successful
DA/PO contribution from an Action occurrence's declaration-indexed primary plan
families and no successful auxiliary record from its `Aux^plan` family. Failure records
are governed by the declared failure contract, not by the auxiliary success
family.

A failed Boundary Transaction creates no GateCrossingId and no `Disc`. It
publishes no structural-record Observation, no compact Gate carriage-support
anchor, no Gate `DeliveryCommitment` and no `DeliveryId`. Every member of
`GateProspectiveIds(b)`, including each direct boundary capability output
`GateCapOutClaim_b(s,k,i)`, is released by the fixed claim finalization;
no fresh boundary capability token, its `DA^boundary_b` publication or
source disposition is committed on that outcome
([Boundary Transaction Envelope](boundary-transaction-envelope.md) §10.4). Blocked noncommit likewise
releases the unconsumed claims without publication.

## 5. Atomicity

All semantic mutations and event publications of the step occur together.

No other semantic step may observe an intermediate capability discharge,
resource update, projection, crossing, or blocking state.

## 6. Fresh identities

Execution normally publishes identities reserved or structurally fixed by
admission and realization. In particular, an Action auxiliary record uses:

```text
AuxRef(tau,z) = (tau,z),
```

so Layer E allocates no scheduler-chosen auxiliary record identity.

`AuxRef(tau,z)` is the semantic **record** identity. The event that witnesses its
publication keeps the distinct event identity `(q, RoleKey)` fixed by
[Commit Contract Event Schema](commit-contract-event-schema.md). The two are not interchangeable and neither
determines the other's role.

Any other execution-created auxiliary identifier permitted by a separate semantic
contract must be structurally determined or support-preserving under typed
alpha-equivalence. It may not be scheduler-derived.

For an Atomic Boundary Transaction, the **Gate-native** reserved identity family
is exactly `GateProspectiveIds(b)` ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §10.4):
the crossing name, each attestation `GateAttestationObsIdPlan(b,j)`, each
non-attestation `GateRecordObsIdClaim_b(j)`, each
`GateDeliveryIdClaim_b(s)`, and each direct boundary capability-output
`GateCapOutClaim_b(s,k,i)`. All are carried into `Theta(q_b)` with the exact
staged-claim footprint ([Realized Execution Problem](realized-execution-problem.md) §2.4). Each is consumed
only by its source-owned success role: `GXRoleKey(b)`,
`StructuralRecordRoleKey(b,j)`, `GDRoleKey(b,s)` or
`BoundaryDARoleKey(b,s,k,i)` as appropriate ([Commit Contract Event Schema](commit-contract-event-schema.md) §§3.0, 3.1, 3.2, 5.1). Layer E allocates none of their supplied
identities. The fresh output `CapId` of a direct Derive/attenuation position
is the one reserved `CapOut^plan_b(s,k,i)`, not a scheduler-produced name;
a `Relocate` publishes no fresh `CapId`.

Identities published by a contained ordinary occurrence of the same group are
not members of this family. They are governed by that occurrence's admitted
contract: planned outputs `β_out^plan`, reserved output capabilities
`AuthOut^plan_tau(m)` and projection identities `ProjObsIdPlan_tau(pi)`
([Commit Contract Event Schema](commit-contract-event-schema.md) §3), each consumed by its one success role and
released on noncommit. Every ordinary local delivery, including a contained one, publishes the
supplied value of its retained LocalDeliveryIdClaim through its sole LDRoleKey
consumer. That claim is consumed on Success and released on direct failure or
blocked noncommit ([Action Occurrence](action-occurrence.md); [Realized Execution Problem](realized-execution-problem.md) §2.4).

## 7. Operational abort

If implementation work aborts before the semantic commit point:

```text
S_E remains unchanged.
```

The executor may retry or terminate operationally. It has not produced a valid
semantic terminal run until the contract commits Success or DeclaredFailure, or
the abort itself is represented as a declared semantic failure.

---

**Declared prerequisites**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Primary Effect Projection](primary-effect-projection.md) · [Ready Commit Group](ready-commit-group.md) · [Realized Execution Problem](realized-execution-problem.md) · [Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md) · [Semantic Executor State](semantic-executor-state.md) · [Successful Gate Crossing](successful-gate-crossing.md)

**Used as a prerequisite by**

[Aggregate Generator Projection](aggregate-generator-projection.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [ETC-Valid Executor](etc-valid-executor.md) · [Fair Termination for Total Problems](fair-termination-for-total-problems.md) · [Final Semantic State Equivalence](final-semantic-state-equivalence.md) · [Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md) · [Independent Commit Commutation](independent-commit-commutation.md) · [Independent Commit Outcome Stability](independent-commit-outcome-stability.md) · [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md) · [Layer E Fresh-Identity Support Stability](layer-e-fresh-identity-support-stability.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Local Commit Determinacy](local-commit-determinacy.md) · [Local Delivery Declaration Fiber](local-delivery-declaration-fiber.md) · [Primary Declaration Lifecycle](primary-declaration-lifecycle.md) · [Prospective Binding Execution Adequacy](prospective-binding-execution-adequacy.md) · [Routing Reification](routing-reification.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Successful Primary Declaration Nonvoidness](successful-primary-declaration-nonvoidness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
