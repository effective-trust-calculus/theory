[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Commit Contract Event Schema

## 1. Definition

For executable group `q`, its **commit-contract event schema** is a finite typed
family:

```text
EventSchema(q) = (RoleKey_q, Template_q, prec_local_q)
```

where every `RoleKey` is unique within the group and every template fixes event
kind, explaining group, admitted origin, locus support, semantic role, carrier
or view role where applicable, and the condition under which the event is
published. `prec_local_q` is a finite strict partial order on those role keys.

For every committed typed-carriage-support role, the template additionally fixes
one exact **support-anchor reference** into the already-fixed
realized problem. The reference is part of the normative contract and is never
reconstructed later from a role name, endpoint pair, or graph reachability.

It has one of the forms owned by [Committed Carriage Support](committed-carriage-support.md):

```text
PathSupportRef_F
  one exact finite ordered list of planned (edge, carriage-item) incidences;

CompactSupportRef_F
  one exact realized compact support factor and its exact support item.
```

The reference must validate against [FlowGraph Well-Formedness](flowgraph-well-formedness.md) and the
realization footprint fixed by the pipeline-derived execution problem.

For an ordinary local delivery subdeclaration with reference
`LocalDeliveryRef(tau,pi,delta)`, let `e_delta` be the unique
`LocalDeliverySupportPlan` edge emitted for it and keyed by `(tau,pi,delta)`, and
`gamma_delta` the exact local-delivery-support item it carries
([FlowGraph Well-Formedness](flowgraph-well-formedness.md) F-WF8a, F-WF14). The path support-anchor reference
of the role `LCSRoleKey(tau,pi,delta)` of §3 contains the incidence
`(e_delta, gamma_delta)`. Each such edge is keyed by exactly one subdeclaration.
For the current ordinary local-delivery realization, where F-WF8a gives exactly
one support edge and no further support step, the reference is exactly

```text
PathSupportRef_F( (e_delta, gamma_delta) ).
```

For compact Gate support the reference names the realized
compact factor directly, and that factor must trace through FlowGraph origin
integrity to one exact admitted `d ∈ GateDeliveryPlanSet_b`. No compact
carriage-support or Gate delivery event role exists without that admitted plan.

### 1.1 Realized role anchors (first scope)

For a Boundary Transaction group `q_b` with `W1Scope(b)` (§3.3), the template of each
role below fixes one **realized role anchor**, a node of the fixed realized
problem created by [Boundary Transaction Realization](boundary-transaction-realization.md):

```text
anchor(GXRoleKey(b))                 = bnd_R(b)     the boundary-commit node of b
anchor(StructuralRecordRoleKey(b,j)) = rec_R(b,j)   its record-plan node (Boundary Transaction Realization §7.3)
anchor(GCSRoleKey(b,s))              = sup_R(d)     the Gate delivery support node
                                                    (Boundary Transaction Realization §7), d = GateDeliveryPlan_b(s)
```

`GDRoleKey(b,s)` has no anchor; its support field cites the anchor committed by
`GCSRoleKey(b,s)`. The `sup_R(d)` anchor is the support endpoint of the compact
factor that the role's `CompactSupportRef_F` names. The map is injective:
Boundary Transaction Realization creates exactly one node of each kind per index,
and the three kinds are distinct.

An anchor is a realized reference (§2.2), fixed before Layer E. It is neither an
event identity nor the location of the published object. [Semantic Execution Trace](semantic-execution-trace.md) §5.1 pulls realized dependency edges back along it. Groups outside `W1Scope`
receive no anchor from this clause.

## 2. Identity discipline

Committed event identities are keyed by `(q, RoleKey)` plus only the typed fresh
support declared by the contract. Distinct groups therefore publish distinct
event records even when they update one derived aggregate store.

A **schema-owned committed event** `e` contributed by a group-local
`EventSchema(q)` is its identity `id(e) = (q,ρ)` together with its
**committed output family** `Out(e)`: the finite family of objects that the
template of `ρ` in `EventSchema(q)` publishes in the committed step, each under
its committed identity or template position. `Out(e)` is part of the event, fixed
when the step commits. An event identity names an event; it is not the event and
not evidence of what the event published. The separately owned source-indexed
causal BlockRecord events emitted by `Phi_fail` ([Failure Propagation Contract](failure-propagation-contract.md))
are *not* `EventSchema(q)` roles and need not have `(q,ρ)` identities. Their
positive event record and identity remain governed by that contract and
Semantic Execution Trace §2, not by a fabricated group-local role template.

### 2.1 Role-key constructor families

The role-key constructors named in this note are:

```text
DARoleKey(tau,m,j)                 PORoleKey(tau,pi)
LCSRoleKey(tau,pi,delta)           LDRoleKey(tau,pi,delta)
the auxiliary-record role of AuxRef(tau,z)
the members of TxnFailureRoleFamily(q,C)
GXRoleKey(b)                       StructuralRecordRoleKey(b,j)
GCSRoleKey(b,s)                    GDRoleKey(b,s)
BoundaryDARoleKey(b,s,k,i)
```

**RK-DISJ.** The constructors are pairwise disjoint, and each is injective in
its indices. Every other role key declared under the outcome families of §3
(capability and reservation disposition, resource lifecycle and derivation,
carrier transfer, carrier presentation or Base support, assurance) belongs to a
constructor family of its own, and RK-DISJ covers those families as well. A role key is a structural designation formed from admitted
structure. It is not a fresh name, a member or key of `GateProspectiveIds(b)`, a
committed event, or evidence that its event committed. Only the committing event
schema forms the event identity `(q,RoleKey)`. The Gate-attestation publication
role of §5 is the `StructuralRecordRoleKey(b,j)` of its member (§5.1), not a
further constructor.

### 2.2 Template reference modes

Every reference-valued position of a template of this note has exactly one
**reference mode**:

```text
PUB   the semantic identity under which the role's published object exists:
      the supplied value of the one fresh-name claim or prospective identity
      the role consumes, or a structural record identity it publishes;
DIS   the declaration a DeliveryCommitment discharges (contract_ref);
GRD   the committed support anchor a DeliveryCommitment cites (support_anchor);
ORG   an artifact's origin field naming the crossing of its own group;
DEP   a resource, capability or derivation source the role consumes, retires
      or derives from;
REAL  a reference into the fixed realized problem: a carriage-support role's
      support-anchor reference, or a realized role anchor (§1.1);
SELF  the event's own identity (q,RoleKey), as in commit_origin;
CIT   every other reference: plan and declaration references, key components,
      crossing citations, manifest source references, item citations and
      kinds, failure-source references, and designations inside a published
      record's core.
```

```text
RM-PUB  for every prospective E-publication supply owned by the group
        (Boundary Transaction Envelope §10.4; Action Occurrence §5), the
        fixed EventSchema(q) designates exactly one role template as its
        consumer and publisher; in current Core that role is a Success role;
        if the group commits Success, that role consumes the supply and
        publishes its one identity in its PUB position, and nothing else
        consumes it; otherwise the supply follows its fixed noncommit or
        failure finalization and no identity is published from it (PID-USE,
        PID-REL, GX-SUCC, GD-SUCC, GR-SUCC); designation is neither
        consumption nor publication; the issued Layer K GateEvaluationId is
        not such a supply, and its persistence belongs to its Layer K owner;
RM-REF  another role may refer to a supplied or published value in any
        position its own contract types, including a DEP position when the
        governing source-use, ownership, authority, staging and order laws
        admit that use; such a reference is not a PUB, consumes no supply,
        and acquires no authority by occurring;
RM-DIS  discharge is exclusive (LD-RESERVE, GD-RESERVE);
RM-CIT  a CIT value is formed as an immutable typed value of the retained
        Layer K and Layer R contract before commitment, never by a Layer E
        lookup of a committed result; it publishes no identity, and it
        consumes, discharges, grants and orders nothing by occurring; where
        it designates an object committed in the same Atomic step, its
        referent is identified against that step's complete committed
        bundle; where it designates an earlier committed object, against
        committed history; where it designates an issued Gate evaluation, its
        verdict or its query snapshot (GateEvaluationRef, VerdictRef,
        SnapshotId), against the retained Layer K evaluation and query
        source fixed by GateEvaluationRef and the admission contracts, which
        need not appear as an earlier committed event; a purely structural
        citation (a plan, declaration, key or slot reference) has no
        separately published referent; these are interpretation obligations
        of the citing contract, not Layer E operations, checks or order;
RM-ORD  for a group with W1Scope(b) (§3.3), the generators of Semantic
        Execution Trace §5.1 together with prec_local are exhaustive of its
        intra-group order, and a CIT position contributes nothing; outside
        that scope the generic generators of Semantic Execution Trace §5
        apply, including the dependencies carried by DEP positions.
```

The distinction is already required. The crossing identity
`χ` is consumed by the crossing role alone (PID-USE), yet the Gate delivery
template of §3.1 cites it and the crossing record carries it as its origin and
as a core field. Read as further consumptions, those occurrences would
contradict PID-USE. RM-REF keeps the converse equally clear: publishing an
identity once does not forbid its lawful later use, for example a capability
published by one group and consumed as a derivation source by a later one.

### 2.3 Committed publication relation (PUB-REL)

For a schema-owned committed event `e` of `EventSchema(q)`:

```text
Publishes(e,o)  iff  o ∈ Out(e).
```

The `Phi_fail` BlockRecord family is an already positive event family, not
an unowned output of a group-local `EventSchema(q)` template. This clause
claims no such extra publisher for its record events.

An object is published under its supplied PUB identity when its role publishes
one, as `Crossing(χ)` is published under `χ`, and otherwise under its
source-owned template position, as for a `Disc(χ)` contribution or a committed
support anchor, which need no independent supplied identity.

```text
PUB-0  Out(e) is exactly the family the template of ρ publishes, with the
       values the closed Atomic contract fixes; no object is added, omitted
       or substituted;
PUB-1  every object that a Theta(q) bundle commits lies in Out(e) of exactly
       one event of that bundle (RM-PUB with GX-RESERVE, GR-RESERVE,
       GD-RESERVE and the reservation laws of the other families); one
       event may publish several objects, as the crossing role publishes
       Crossing(χ) and Disc(χ); a Phi_fail BlockRecord is an E_block event
       (Semantic Execution Trace §1), not an object of any Out(e), so the
       record delta that Failure Propagation Contract §5 calls published is
       outside PUB-1;
PUB-2  the relation is carried by the committed events themselves, so a
       trace or history that records an event records its Out(e)
       (Semantic Execution Trace §1); it is never reconstructed from an
       object's content, a plan, a Layer K state or a later lookup;
PUB-3  a field inside o that names a role, such as a role-only grounding
       designation, is a CIT; it is not evidence that Publishes(e,o) holds.
```

A consumer of committed history reads `Publishes` as recorded. Whether a
supplied history records it faithfully is that consumer's premise (for example
HIST-FAITH in Frozen Episode Protocol §2.5), not a law of this note.

## 3. Outcome families

The schema may separately declare:

```text
success and local declared-failure roles;
capability and reservation disposition roles;
resource lifecycle and derivation roles;
Successful Gate Crossing and carrier-transfer roles;
Observation Artifact production roles;
committed typed-carriage-support roles;
carrier-presentation or Base-support roles;
DeliveryCommitment publication roles;
assurance and auxiliary-record roles.
```

For one Atomic group `q`, when its fixed static Atomic semantic contract declares
a finite transaction-native failure-class family:

```text
FailTxn_q,
```

`EventSchema(q)` declares one finite failure-only role family:

```text
TxnFailureRoleFamily(q,C)
  for each C in FailTxn_q.
```

Every member template fixes:

```text
event kind;
explaining Atomic group q;
admitted transaction origin;
failure class C;
bounded failure payload role/schema;
exact typed references to the complete atomic failure-source family:
  every contained (tau,c)
  and every transaction-native source;
outcome guard = DeclaredFailure(C);
required locus / privacy / disclosure fields.
```

`TxnFailureRoleFamily(q,C)` publishes only on the matching
`DeclaredFailure(C)` and publishes no member on Success.

It is distinct from:

```text
ordinary child-local declared-failure roles;
source-indexed BlockRecord events supplied by Failure Propagation Contract.
```

The concrete Boundary Transaction specialization is owned downstream by
[Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md); this generic schema does not use that
note's boundary-specific vocabulary.

A committed typed-carriage-support role fixes a finite **support publication
template** consisting of:

```text
one exact support-anchor reference from section 1;
the outcome condition under which that anchor commits.
```

When the semantic step commits the role, the publication contributes one
committed support anchor and therefore its uniquely determined
`CarrySuppCore(F,a)` to the committed carriage handoff. It does
not publish a visibility-profile support presentation.

For a path anchor, the exact incidence list is already part of the normative
support reference. For a compact anchor, the exact factor/support item is the
normative reference. The event template therefore never guesses an ordinary
incidence family from a generic carrier/view role.

A delivery role publishes one availability-independent DeliveryCommitment and
its exact support-anchor reference. For a Gate delivery role, the event template
additionally preserves the exact `DeliveryDeclarationId`, `TransferSlotId`, and
closed-source identity of the admitted `GateDeliveryPlan_b(s)` that realized the
compact factor: the declaration identity as its `contract_ref` and the closed
source as its item citation (§3.1). Any profile-relative support witness used to validate or
interpret that DeliveryCommitment belongs to downstream [Typed Delivery](typed-delivery.md) /
visibility semantics, not to this Layer E event schema.

The event role does not publish `EffectiveDelivery`, local availability, or
observable-slice membership as a separate semantic event.


For every ordinary Action Occurrence `tau` whose successful effect envelope is
owned by executable group `q`, the Success schema retains declaration origin at
the granularity of the primary events it already publishes. For an `Independent`
group there is exactly one such `tau`; for an `Atomic` Boundary Transaction group
this quantifies over every contained ordinary occurrence whose effects commit as
part of the all-or-none transaction envelope. Transaction-native boundary DA
roles are not reclassified as Action-declaration roles.

For every `AuthMutPlanRef(tau,m)`, let `Index(AuthOut_a(m))` be the fixed schema-position family of that declaration's outputs. Admission reserves one fresh output capability `AuthOut^plan_tau(m)[j]` for each position `j`. The ordinary primary-authority mutation role family is fixed before Layer E by:

```text
DARoleKeys(tau,m)
  = { DARoleKey(tau,m,j) | j in Index(AuthOut_a(m)) }.
```

Each role key is therefore schema-positional rather than fresh-name-indexed. It publishes exactly one committed ordinary `DA` contribution whose typed fresh support is the reserved output capability `AuthOut^plan_tau(m)[j]`, and it preserves the complete `AuthMutPlanRef(tau,m)` transformation envelope needed to interpret sources, provenance, attenuation/scope relation, and source dispositions. Source disposition is not a second DA role.

The families for distinct `m` are pairwise disjoint and their union is exactly the ordinary primary-authority mutation role family of the successful occurrence. Capability reservation/discharge roles remain separately typed and are not members of this family. Transaction-native boundary capability roles remain owned by the Boundary Transaction.

For every `ProjPlanRef(tau,pi)`, the Success schema contains exactly one
classified-projection publication role key:

```text
PORoleKey(tau,pi) in RoleKey_q.
```

That role publishes the one classified projection Observation Artifact declared
by `pi` and preserves `ProjPlanRef(tau,pi)`. The artifact's `ObservationId` is
the supplied value of the reserved `ProjObsIdPlan_tau(pi)`
([Action Occurrence](action-occurrence.md) §5), carried into `Theta(q)` with the staged-claim
footprint; the claim is typed support of the role, not part of the role key, and
`PORoleKey(tau,pi)` is its only consumer. Layer E allocates no projection
`ObservationId`. Distinct projection declarations
have distinct publication role keys. Their family is exactly the ordinary
classified-projection publication role family of the successful occurrence.

The event identity `(q,RoleKey)` remains distinct from any capability or
Observation Artifact identity published by that role. The retained structural
plan reference is proof-relevant lifecycle grounding and does not by itself
become an observer-visible artifact field, Base fact, or authority line.

No successful ordinary primary role exists without the corresponding admitted
plan, no ordinary DA/PO contribution is published by two declaration-indexed role
keys, and no admitted `AuthMutPlan` or `ProjPlan` belonging to a successfully
committing ordinary occurrence may be omitted from the group's Success event
schema. On `DeclaredFailure`, including Atomic declared failure, these Success-only
ordinary roles do not publish, and every `ProjObsIdPlan_tau(pi)` is released by
the fixed claim finalization without publishing an `ObservationId`.

Ordinary local delivery declarations are retained at the same granularity.
The **ordinary local-delivery role family** of `tau` consists of two typed
role-key families indexed by `LDDecl(tau)` ([Action Occurrence](action-occurrence.md) §5):

```text
LCSRoleKey(tau,pi,delta)   committed typed-carriage-support role of that subdeclaration
LDRoleKey(tau,pi,delta)    DeliveryCommitment publication role of that subdeclaration
```

The family satisfies:

```text
LD-EXIST   for every LocalDeliveryRef(tau,pi,delta) in LDDecl(tau), the Success
           schema of q contains exactly one key of each family for it; distinct
           references have distinct keys;
LD-MEMBER  every key of either family names a member of LDDecl(tau);
LD-RESERVE for every member r of LDDecl(tau), any DeliveryCommitment in any
           event schema whose contract_ref is r must be the one published by
           LDRoleKey(r); no other role can publish one;
LD-SUCC    neither family publishes on DeclaredFailure, including Atomic
           declared failure.
```

A local delivery reference is a contract reference of its own sort, tagged as a
local delivery subdeclaration of `tau` ([Typed Delivery](typed-delivery.md) §1). It is disjoint
from `DeliveryDeclarationId(b,s)` and from every other contract-reference sort. A
DeliveryCommitment's `contract_ref` names the declaration it discharges, so
LD-RESERVE says only that a local delivery subdeclaration is discharged by its
own role and no other. Citing `r`, or the artifact it delivers, in any other
capacity is not discharge and is not constrained here. A Gate delivery
discharges its Gate declaration, whose reference has a different sort, so
LD-RESERVE fixes no Gate content.

This section classifies no role outside the family. A carriage-support role of
another family whose path reference contains a `LocalDeliverySupportPlan`
incidence, or a delivery role of another family whose admitted origin is
`tau`, is not thereby a member.

The template of `LCSRoleKey(tau,pi,delta)` preserves
`LocalDeliveryRef(tau,pi,delta)`. Its support-anchor reference is the one fixed
for that reference in §1, whose item `gamma_delta` preserves the required
support role `supprole_a(pi,delta)`.

**Fixed profile for the ordinary delivery template.** The `P_K` in the `LDRoleKey` event template is exactly `AFrame.VisibilityProfileBinding.P_K` and equals `P_R` of the validated `RTypingCert` in `EAIn`. Static transform well-typedness/non-amplification was checked under that profile before admission; the actual source view and computed receiving view are then fixed at event-template assembly and checked against `destschema_a(pi,delta)`. A later visibility interpretation `Q` may reject or present the already committed record under its own lawful rules but may not replace `P_K`, its transform witness, or the receiving view. This clause concerns ordinary local delivery only; the Gate counterpart is §3.1, and this clause grants no local delivery a cross-locus scope.

**Local-delivery declaration fidelity.** The template of `LDRoleKey(tau,pi,delta)`
preserves `LocalDeliveryRef(tau,pi,delta)` and publishes exactly one
DeliveryCommitment `d` ([Typed Delivery](typed-delivery.md) §1). Every field of `d` other than
`DeliveryId(d)` is determined by:
- the admitted `ProjPlan(tau,pi)`;
- its subdeclaration `delta`, with the fields named in
  [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §13;
- the profile typing already fixed for that declaration.

`DeliveryId(d)` is the supplied value of the admission-reserved
`LocalDeliveryIdClaim_tau(pi,delta)` of [Action Occurrence](action-occurrence.md). Its sole
Success consumer is `LDRoleKey(tau,pi,delta)`. The value is fixed before execution. Layer E chooses none of the fields:

```text
contract_ref(d)       = LocalDeliveryRef(tau,pi,delta)
support_anchor(d)     = the anchor committed by LCSRoleKey(tau,pi,delta)
commit_origin(d)      = (q, LDRoleKey(tau,pi,delta))
source_view(d)        = srcview_a(pi,delta) of the classified projection artifact
                        published by PORoleKey(tau,pi) in the same step
source_locus(d)       = loc(tau)
delivery_schema(d)    = destschema_a(pi,delta)
transform_witness(d)  = transform_a(pi,delta), the declared step sequence
receiving_view(d)     = ⟦transform_a(pi,delta)⟧_(P_K)(source_view(d)),
                        a destschema_a(pi,delta) view
receiving_locus(d)    = loc(tau) = source_locus(d)
boundary_refs(d)      = empty
```

The checks of [Typed Delivery](typed-delivery.md) §8 (view, locus, classification and
episode-scope compatibility) are evaluated against these declared values and the
classification of `ProjPlan(tau,pi)`. Among them, `recipient_a(pi,delta)` must
admit `loc(tau)`, which [ActionSpec Semantic Contract](actionspec-semantic-contract.md) §13 makes a static
validity condition of the subdeclaration.

Delivery to another locus is not an ordinary local delivery and needs Gate
delivery. Atomic containment of `tau` does not change this: the ordinary
local-delivery family never carries a cross-locus or Gate-factored delivery.
Publication remains availability-independent: no field asserts that
`source_view(d)` is available.

**Same-step anchor.** `support_anchor(d)` is the committed anchor `(r,g)` whose
reference `r` is that of `LCSRoleKey(tau,pi,delta)` and whose
`CommitGround_F(r)` witness is that role's publication in the same atomic
Success step ([Committed Carriage Support](committed-carriage-support.md) §3). The anchor is therefore a
committed result when `d` is. The relation between the two is citation of a
committed result of the one step. This section adds no `prec_local_q` pair and
asserts no order between the two publication events; whatever order the trace
assigns them comes from [Semantic Execution Trace](semantic-execution-trace.md) §5, not from this section.
No further semantic step and no observer-visible intermediate state is added.

Gate delivery roles keep the declaration identity stated above and are not
members of the ordinary local-delivery role family. This section fixes no
Gate-side `contract_ref` content.

For an Independent Action Occurrence group grounded in `tau`, every successful
auxiliary-record role corresponds to exactly one admitted `AuxPlan(tau,z)`. Its
template preserves `AuxRef(tau,z)`, record schema/class with distinguished
`AuxPayloadRole_z : PayloadSchema_z`, producer locus, and static metadata. The
committed semantic event identity remains `(q, RoleKey)`; it witnesses
publication of the distinct semantic record identity `AuxRef(tau,z)`. No
auxiliary-record success role exists without a corresponding admitted plan.

Source-indexed blocking-record events are supplied by the fixed Failure
Propagation Contract, not invented by a local event template. No separate
first-cause Blocked event belongs to a group-local schema.

### 3.0 Transaction-native boundary capability-output roles

For every statically formed direct capability output position `(s,k,i)` of
`CapabilityPlan_b` ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §7), the Atomic Success
schema of `q_b` declares **exactly one** role:

```text
BoundaryDARoleKey(b,s,k,i).
```

This constructor is structural, injective in `(b,s,k,i)`, and pairwise
disjoint under RK-DISJ from every `DARoleKey(τ,m,j)` of a contained Action
and every other event-role constructor. Its typed PUB identity is **only**
`CapOut^plan_b(s,k,i)`, the value reserved by the single
`GateCapOutClaim_b(s,k,i)`; no additional output name may be minted by
execution. The role publishes exactly one `DA^boundary_b` output-position
contribution: a fresh capability token with that `CapId`, the K-fixed
`Out_e[i]` token record shape, receiving owner `λ⁺` in the committed
semantic state, and the retained complete source witness of
Boundary Transfer Contract §11 (including
`m_e(i)`, governing frame, provenance and terminal source disposition).
The identity is PUB; the source token is DEP; the plan, entry and root
references carry the reference modes already specified by §2.2.

This role's `Out(e)` is its one committed capability-output contribution;
PUB-REL and RM-PUB apply exactly. The source's terminal disposition is part
of the complete Atomic result, not a second output role or a separate
semantic commit. On DeclaredFailure or blocked noncommit the role publishes
nothing and its name claim is released under [Realized Execution Problem](realized-execution-problem.md)
§2.4. No boundary output is published without its exact declared source
witness and the complete envelope's BGSI validation. The role does not
create a new authority-effect channel beyond the existing
`CapabilityPlan_b` effect family.

### 3.1 Gate-delivery publication contract

For every retained `d=GateDeliveryPlan_b(s)` in an Atomic Boundary Transaction
`q_b`, the fixed successful-event family contains exactly one
`GCSRoleKey(b,s)` for compact committed carriage support and exactly one
`GDRoleKey(b,s)` for the typed `DeliveryCommitment`. The following rules are
named laws:

```text
GD-EXIST    one GCS and one GDR success role for each closed plan;
GD-MEMBER   every such role names exactly one closed plan;
GD-RESERVE  contract_ref = DeliveryDeclarationId(b,s) may be published
            only by its corresponding GDR role;
GD-SUCC     neither role publishes on DeclaredFailure of the group.
```

The Gate-delivery `DeliveryId(d)` is minted solely from the one
`GateDeliveryIdClaim_b(s)` retained in `BTxnPlan(b)` under the fixed typed
fresh-name policy of [Boundary Transaction Envelope](boundary-transaction-envelope.md) §8.2. The
corresponding name supply is already represented in the admitted/realized
problem before `AtomicClosure(q_b)` is validated. The fresh semantic identity
is unique per declaration and fixed up to permitted typed renaming, distinct
from both `(q_b,GDRoleKey(b,s))` and `DeliveryDeclarationId(b,s)`; it is not an
additional Layer E policy choice. On failure no `DeliveryId` is published.

The exact committed delivery template fixes, with the reference mode (§2.2) of
each reference-valued position:

```text
DeliveryId(d)   = the typed fresh value of GateDeliveryIdClaim_b(s)        [PUB]
contract_ref    = DeliveryDeclarationId(b,s)                               [DIS]
source_view     = v_s            receiving_view = w_s
source_locus    = λ⁻(g)          receiving_locus = λ⁺(g)
delivery_schema = destschema_s   transform_witness = steps_s
support_anchor  = the compact anchor committed by GCSRoleKey(b,s) in the
                  same Atomic Success, for support role
                  sup(b,DeliveryDeclarationId(b,s))                        [GRD]
boundary_refs   = GateRefs(χ, κ_b(s), ι_b(s))                             [CIT]
                    χ                the GateCrossingId published by
                                     GXRoleKey(b) in the same Success (§3.2)
                    (κ_b(s),ι_b(s))  the Typed Delivery §7.1 citation of
                                     the retained plan
commit_origin   = (q_b,GDRoleKey(b,s))                                     [SELF]
```

**Committed item identity preservation.** `ι_b(s)` is the closed-source identity that
the delivery template preserves (§3); the role publishes it in the item position.
The kind is the one [Typed Delivery](typed-delivery.md) §7.1 assigns: the transfer-manifest kind
for `BoundArtifact`, the bounded-record or portable-attestation kind for
`BoundaryRecord` according to the retained record subfamily, and—once separately
typed—the projection-delivery kind for `ContainedProjection`. Layer E chooses no
member and reads no committed record, Observation identity or committed manifest
to form the item; nothing is selected by view or schema. The item, the closed
source carried by the `GateDeliverySupport` item and the bound manifest's
`source_ref` denote the same closed source ([Typed Delivery](typed-delivery.md) §7.1). Their
agreement is a validity condition of the closed Atomic contract, discharged by
these fixed templates ([Boundary Transaction Realization](boundary-transaction-realization.md) §7.1). It is not an
execution-time check and cannot yield a declared failure.

Publication is atomic with the same-step crossing and structural-record roles.
`GateCrossingId` must be created by that same successful commitment, not
fabricated as an already committed object at K. Layer E chooses no view,
transform, classification, source identity, or provenance. The anchor and the
crossing are committed results of the same step in the sense of [Typed Delivery](typed-delivery.md) §4 (SSR, TD4-G). The compact anchor must have a separately lawful
support presentation/core before a visibility snapshot may treat the delivery as
committed usable support (Typed Delivery §4). No delivery role publishes
effective delivery, Base, or availability.

### 3.2 Crossing publication role

For every Atomic Boundary Transaction group `q_b`, the successful-event family
contains exactly one **crossing publication role**:

```text
GXRoleKey(b) : CrossingPublicationRole
```

formed from `BoundaryTxnPlanId b` alone and injective in it.

```text
GX-EXIST    exactly one GXRoleKey(b) for the retained b of the group;
GX-RESERVE  only GXRoleKey(b) publishes Crossing(χ) and the one Disc(χ)
            contribution of b;
GX-USE      GXRoleKey(b) is the one consumer of the crossing-name claim of
            BTxnPlan(b): χ = χ^plan occupies its PUB position
            (Boundary Transaction Envelope §§3, 4, 10.4 PID-USE);
GX-SUCC     it publishes only on Atomic Success of the whole group and
            nothing on DeclaredFailure.
```

The template fixes:

```text
event kind       Successful Gate Crossing publication
group            q_b
admitted origin  BoundaryTxnPlanId b
publishes        Crossing(χ) and its one Disc(χ)
                 (Successful Gate Crossing §§3, 5–6)
χ                the supplied value of the crossing-name claim          [PUB]
other fields     exactly as Successful Gate Crossing §3 fixes them from
                 the retained BTxnPlan(b) and the retained YES result; the
                 manifest by the exact-copy rule of Successful Gate Crossing §6                      [CIT]
anchor           bnd_R(b), in first scope (§1.1)                         [REAL]
```

The crossing fact and its `Disc(χ)` contribution are one publication. A separate
`Disc` role would publish a second `DC` contribution for one crossing, contrary
to [Successful Gate Crossing](successful-gate-crossing.md) §5. Every reference inside `Crossing(χ)` other
than `χ` is a citation (§2.2): `b`, `ε̂`, `VerdictRef_ε`, `SnapshotId_ε`,
`GateKey(g)`, `ObligationId(g)` and every manifest source reference. Carrier
transfer is published by its own role family, not by this one.

### 3.3 First scope, its order, and citation resolution

`W1Scope(b)` holds for a retained Boundary Transaction `b` with Atomic group
`q_b` exactly when its admitted plan and Gate schema satisfy:

```text
WS-1  b is a Gate(g,Empty) transaction: LocalOccurrencePlanSet_b = ∅;
WS-2  every slot of Xfer(g) has transfer mode Deliver;
WS-3  ResourcePlacementPlan_b = ∅ and CapabilityPlan_b = ∅;
WS-4  Req⁻(g) = Req⁺(g) = ∅;
WS-5  GateAttestationPlanSet_b = ∅;
WS-6  CommitConditions_b = ∅ (Boundary Transaction Envelope §4.2).
```

Each clause reads the admitted plan or the Gate schema; none reads an execution
result. WS-3 is required, not inferred from WS-2. WS-4 excludes Gate authority
reservations: they are staged claims finalized with the group (Realized
Execution Problem §2.4) and may contribute capability-disposition events
(Semantic Execution Trace §3), and this note fixes no role family for them.
Under WS-1 and WS-5 every closed source is a `BoundArtifact` or a non-attestation
`BoundaryRecord`. The plan may have any finite number of record members and
Deliver slots. A plan with one of each can satisfy WS-1 to WS-6.

**Success roles (within `W1Scope`).** The Success role family of
`EventSchema(q_b)` is exactly:

```text
SuccessRoles(q_b) =
    { GXRoleKey(b) }
  ⊎ { StructuralRecordRoleKey(b,j)    | j ∈ StructuralRecordPlan_b }
  ⊎ { GCSRoleKey(b,s), GDRoleKey(b,s) | s ∈ DeliverSlots(g) }.
```

No other success role exists in the group. This agrees with the channel
exhaustiveness of [Boundary Transaction Envelope](boundary-transaction-envelope.md) §4.1: under WS-1 to WS-6 the
only components that carry a successful effect are the crossing-name claim,
`GateDeliveryPlanSet_b` and `StructuralRecordPlan_b`; `ManifestPlan_b` is not an
effect channel. The success-role family of the downstream Atomic contract must be
this family.

**ORD-0.** For a group with `W1Scope(b)`, `prec_local_q_b = ∅`. All of its
intra-group causal order is generated by [Semantic Execution Trace](semantic-execution-trace.md) §5.1 from
the realized anchors of §1.1, the support citations of the delivery roles and
the origin fields of published artifacts. No pair is declared here, so no pair
has two owners.

A group outside `W1Scope` keeps its complete event schema, including any
transaction-native resource, capability, reservation or contained-occurrence
roles. §1.1, the role-family equation above, ORD-0 and RM-ORD assert nothing
about it.

**CITE-RES (derived; every Atomic Boundary Transaction group).** Let `H` be the
complete committed Success bundle of `q_b` and `d` the commitment published by
`GDRoleKey(b,s)`.

- If `ι_b(s) = BoundaryRecord(RecordPlanRef(b,j))`, exactly one committed event
  `e_rec` of `H` and one committed Observation `o` satisfy
  `id(e_rec) = (q_b, StructuralRecordRoleKey(b,j))` and `Publishes(e_rec,o)`
  (§2.3); `o` is the one specified by `GateRecordObsPlan_b(j)`, and `d`
  designates `o` as its delivered item.
- If `ι_b(s) = BoundArtifact(TransferSlotId(s),c)`, `d` designates as its
  delivered item the already committed artifact that `c` designates; this group
  does not republish it.
- The crossing citation of `d` designates the crossing fact `x = Crossing(χ)`;
  exactly one committed event `e_cross` of `H` satisfies
  `id(e_cross) = (q_b, GXRoleKey(b))` and `Publishes(e_cross, x)`.

*Proof.* A closed record source names a retained member ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §8). GR-EXIST and GR-MEMBER (§5.1) give exactly one role for it, GR-SUCC
makes that role publish in `H`, GR-RESERVE makes it the only publisher of the
member's Observation, and RPR-INJ excludes another member's role carrying the
same key. The crossing case is GX-RESERVE and GX-SUCC. □

CITE-RES is a relation over the complete bundle. It is not an operation, a check,
a history search or an input of the step that publishes `H` (RM-CIT), and it adds
no order. It identifies the publishing event and the designated object only: no
source availability, Base fact, effective delivery or presentation permission
follows from it.

**HIST-RES (derived).** The resolution needs committed data only. In committed
history containing `H`, the crossing citation `χ` identifies the unique committed
event `e_cross` with `Crossing(χ) ∈ Out(e_cross)`, whose identity is
`(q_b, GXRoleKey(b))`; `RecordPlanRef(b,j)` determines
`StructuralRecordRoleKey(b,j)` (RPR-FORM); and the identity
`(q_b, StructuralRecordRoleKey(b,j))` identifies the unique committed publishing
event `e_rec`. Its publication of `o` is read from `Out(e_rec)`; neither the
identity alone, nor the plan index, nor the record's own grounding field (PUB-3)
witnesses it. No admission plan or Layer K state is read, matching the
committed-data discipline of [Frozen Episode Protocol](frozen-episode-protocol.md) §2.5 C2.
HIST-RES is event-role resolution only. It does not establish the record's
content fidelity (Bounded Boundary Record §3), a later episode's import
eligibility or its C5″ verification (Frozen Episode Protocol §2.5), the PO-F1
projection question, or any presentation permission.

## 4. Determinism and equivalence

For fixed `Theta(q)` and explicit inputs, the selected event-role family and its
local order are deterministic up to permitted typed fresh-name renaming.

For a group with `W1Scope(b)`, the family, its realized anchors
and its empty declared local order are those of §§1.1, 3.1–3.3 and 5.1; the
generated order is that of [Semantic Execution Trace](semantic-execution-trace.md) §5.1.

Worker, queue, worklist-propagation, availability-cache, append-log, and retry
events are not semantic role keys unless separately internalized.

## 5. Gate-attestation publication roles

For each realized `GateAttestationPlan_b(j)`, successful Boundary Transaction commitment contains one fixed Observation-artifact publication role derived from the admitted structural-record plan.

The role preserves:

```text
GateAttestationPlanRef(b,j)
GateAttestationObsIdPlan(b,j)
source crossing/BoundaryCrossingRecord success role
complete generic Observation production specification
fixed Gate-specific attestation metadata
fixed reliance_provenance value/rule inputs
```

The commit event's own `(q,RoleKey)` identity remains distinct from the semantic Observation artifact identity. Layer E publishes the artifact with the exact prospective `ObservationId` fixed before execution; it cannot choose a different identity or provenance value.

This note consumes generic Observation publication roles and the Boundary Transaction structural-record plan. It does not depend on the downstream [Gate Attestation](gate-attestation.md) definition.

### 5.1 All retained structural-record publication roles

For **every** retained `j ∈ StructuralRecordPlan_b`, including ordinary side
records, crossing records and the attestation subfamily, the successful Atomic
transaction event schema owns exactly one `StructuralRecordRoleKey(b,j)` that
publishes the complete `Obs_P` object specified by `GateRecordObsPlan_b(j)`.
Its member and observation identities are distinct from the event's own
`(q,RoleKey)` identity. No such publication occurs on DeclaredFailure.

`GR-EXIST`: one such role per retained member; `GR-MEMBER`: no such role
without a member; `GR-RESERVE`: only that role publishes the member's exact
Observation under its declared identity-allocation rule; `GR-SUCC`: each
role publishes only on successful commit of the whole Atomic group. The role
preserves schema, role, payload/artifact views, class, origin, producer
locus, initial availability policy, assurance, episode scope and provenance.
An attestation is the **specialization** already governed by §5 and its
prospective `GateAttestationObsIdPlan`; for an attestation member the §5
publication role *is* its `StructuralRecordRoleKey(b,j)`, so it is not
duplicated by a second Observation publication. The crossing-record `origin` uses the reserved
prospective crossing source from Boundary Transaction Envelope §3 and resolves
within the same atomic successful event. Production does not create a Base
introduction or an effective delivery.

**Structural-record publication-role designation.** This note is the sole owner of the role-key sort:

```text
StructuralRecordRoleKey(b,j) : RecordPublicationRole
```

```text
RPR-FORM   it is formed from RecordPlanRef(b,j) (Boundary Transaction Envelope §10.0) alone; it is not a new plan member;
RPR-INJ    it is injective in RecordPlanRef(b,j) over the whole retained
           structural-record family, including repeated instances and the
           attestation subfamily;
RPR-TRANS  corresponding typed admissions transport it with
           RecordPlanRef(b,j); it carries no realized group identity and is
           stable under realization-only renaming;
RPR-NOT    it is not a member, key or supplied value of GateProspectiveIds(b),
           and not a fresh name, committed event, event identity, Observation,
           capability, lookup or registry key, or evidence of success.
```

Its disjointness from every other constructor is RK-DISJ (§2.1). By RPR-FORM and
RPR-INJ, a committed event's role key determines the record-plan reference it was
formed from (RPR-RECOV, derived). [Frozen Episode Protocol](frozen-episode-protocol.md) §2.5 C2 relies on
this when it reads plan membership from committed role existence.

This section publishes the complete `Obs_P` specified by `GateRecordObsPlan_b(j)`
and fixes no record-core content. The content laws for a crossing record
published under this role, its role-only grounding designation and its
first-scope core, belong to the downstream content owner [Bounded Boundary Record](bounded-boundary-record.md) §3, which depends on this note. This note does not depend on that one.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Committed Carriage Support](committed-carriage-support.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Observation Artifact](observation-artifact.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Delivery](typed-delivery.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

**Used as a prerequisite by**

[Aggregate Generator Projection](aggregate-generator-projection.md) · [Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) · [Bounded Boundary Record](bounded-boundary-record.md) · [ETC-Valid Executor](etc-valid-executor.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md) · [Layer E Fresh-Identity Support Stability](layer-e-fresh-identity-support-stability.md) · [Layer E Typed-Renaming Transition Equivariance](layer-e-typed-renaming-transition-equivariance.md) · [Local Delivery Declaration Fiber](local-delivery-declaration-fiber.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Primary Declaration Lifecycle](primary-declaration-lifecycle.md) · [Realized Execution Problem](realized-execution-problem.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Execution Trace](semantic-execution-trace.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
