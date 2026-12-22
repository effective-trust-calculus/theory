[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# Boundary Transaction Realization

## 1. Input

Let:

```text
BTxnPlan(b)
```

be one admitted Boundary Transaction Envelope plan associated with accepted Gate
evaluation `ε`.

The plan contains finite transfer, record, contained-occurrence, and the exact
`GateDeliveryPlanSet_b` family defined by [Boundary Transaction Envelope](boundary-transaction-envelope.md) §8.
Every member is already closed in Layer K and fixes:

```text
one structural DeliveryDeclarationId(b,s);
one exact Xfer Deliver / TransferSlotId;
one exact BoundArtifact, BoundaryRecord/portable-attestation, or
  occurrence-qualified ContainedProjection source;
source and receiving loci;
destination / disclosure / provenance roles;
one exact support role.
```

It remains prospective.

The canonical operation:

```text
RealizeBoundary(b)
```

produces `RFoot(b)`.

## 2. Distinguished boundary node

Create:

```text
bnd_R(b) : BoundaryCommit
```

carrying:

```text
BoundaryTxnPlanId b
GateKey(g)
GateEvaluationRef ε̂
presenting locus λ⁻
receiving locus λ⁺
reserved prospective crossing name
atomic CommitGroupId
```

This is a planned atomic commit node. It is not a Successful Gate Crossing.

## 2.1 Gate-evaluation support realization

Resolve the plan's exact accepted `GateEvaluationRef` to its retained
`GateEvalContract(epsilon)`. Its authority-before-query contract already fixes
separate presenting- and receiving-side matches and footprints:

```text
(mu^-_epsilon, Foot^-_epsilon) at lambda^-
(mu^+_epsilon, Foot^+_epsilon) at lambda^+.
```

Create exactly two side-local support roles:

```text
eval_R^-(b) : SemanticSupport
eval_R^+(b) : SemanticSupport
```

with the exact corresponding singleton locus, retained match/footprint reference,
`GateEvaluationRef`, `BoundaryTxnPlanId`, and the transaction's Atomic group.
For each selected local capability role required by the retained footprint, add
the exact local `CapabilityAvailability` and/or `AuthorityUse` incidences into
the same-side evaluation support role. Those edges are Internal and same-locus.

Add exactly one non-carrying boundary prerequisite from each side-local support
role into the transaction node:

```text
eval_R^-(b) --BoundaryInput[Carry = empty]--> bnd_R(b)
eval_R^+(b) --BoundaryInput[Carry = empty]--> bnd_R(b).
```

These edges say that both already-authority-qualified local Gate components are
prerequisites of the atomic Boundary Transaction. They do not relocate, deliver,
or duplicate either side's selected capability. No other outgoing dependency
edge is introduced from a Gate evaluation support role by canonical boundary
realization.

## 3. Presenting interface

Every source carrier bound to the transfer contract is represented at the
presenting side.

For each such role, add a typed:

```text
BoundaryInput
```

edge into `bnd_R(b)`.

The edge carries exactly the manifest item or admitted carrier view assigned to
that transfer slot.

A `Deliver` slot whose closed source is `BoundArtifact(s,CarrierRef)` has a
preparation-bound `ExactCarrierRef` and therefore retains the generic presenting
interface and its `BoundaryInput`. A `Deliver` slot retaining only
`PlannedBoundarySourceRole(s)` at Gate preparation—later closed to
`ContainedProjection` or `BoundaryRecord`—has **no** preparation-bound source
carrier and no corresponding presenting node or `BoundaryInput`. Its delivery
is instead represented by the closed plan and Gate-delivery factor of §7.
The two cases must not be conflated by an artificial source role.

### 3.1 Deliver BoundaryInput non-derivation

A `Deliver` slot's `BoundaryInput` item, manifest, or admitted carrier-view
carriage does not **by itself** declare a `CarrierPresentation` Base source,
produce an Observation, or make any source view available at the receiving
locus. It is not a carrier relocation. Independent lawful presentation
sources require their own declared source roles and committed grounding.
This neither forbids independently declared presentation contracts for a
referent nor changes Relocate's separate carrier rules. Any Gate delivery
non-amplification theorem bounds the delivery's declared source/receiving
views, not all independently available views at its destination.

## 4. Receiving interface

Every receiving carrier role is represented at `λ⁺`.

For each committed-on-success carrier delivery licensed by the transfer contract,
add a typed:

```text
BoundaryOutput
```

edge out of `bnd_R(b)`.

The receiving carrier is not yet available merely because this edge exists.

Profile-relative **view delivery** is separate. Its prospective support is the
compressed factor of §7 and need not introduce another ordinary receiving
interface or another `BoundaryOutput` edge.

The Gate-owned receiving role and its ordinary `BoundaryOutput` remain present
for an actual resource Relocate receiving carrier even if its authorized
contained Action consumes the slot. A prospective Gate `Deliver` support role
is not by itself an ordinary receiving carrier role or a second ordinary
`BoundaryOutput`.

## 5. Contained local occurrences

Every Action Occurrence contract included in the transaction receives its own
ordinary `RFoot(τ)`.

All execution-relevant nodes in those footprints inherit the transaction's
atomic CommitGroupId.

Presenting-side occurrences remain local to `λ⁻`; receiving-side occurrences
remain local to `λ⁺`.

Any transaction-provided resource use is grounded in the exact
receiving source-slot binding declared by `Xfer(g)` and represented through
the keyed Gate-owned boundary/body-entry incidences defined below.

Every execution-relevant node introduced by this transaction inherits the
transaction's atomic CommitGroupId. This includes the distinguished boundary
node of §2, both side-local Gate evaluation support roles of §2.1, the presenting
and receiving interface nodes of §§3-4, the capability and resource plan
representations of §8, every structural-record support role of §7.3, and every
Gate-delivery-support role of §7.

Every dependency edge introduced by this transaction has both endpoints among
those nodes and the contained occurrence footprints.

By the inheritance rule above and [Realization Commit Groups](realization-commit-groups.md) §4.1, every
execution-relevant endpoint of a transaction-sourced dependency edge belongs to
the transaction's one `Atomic` commit group. A representation-only endpoint
either inherits that group or is `NonCommitting`, and therefore does not form a
vertex of `Q_exec`.

Consequently no dependency edge sourced at one Boundary Transaction induces an
immediate quotient dependency between distinct executable groups.

**Exact body-entry obligation (FC2-α; all frames, selected direct reference
witness).** For each Relocate live-resource slot `s` in the retained plan of
Gate `g`, retain the Gate-owned receiving interface keyed
`(b,BoundaryOutput,receive,s)`. If and only if a retained receiving-side
Action input `(τ,x)` is its sole route- and destination-role-authorized
`TransactionInputRef(g,s)` consumer, the boundary plan also induces the
*required* key `(b,BoundaryOutput,entry,s,τ,x)`: a represented dependency
from `bnd_R(b)` to the distinct Action-owned input role. This source-key
obligation holds in **every** frame; one cannot erase the body-entry
prerequisite by changing the encoding. Under `RFrame_ref`, each key is
realized by exactly one direct `BoundaryOutput` from `bnd_R(b)` to `recv_R(b,s)`
or `in_R(τ,x)` respectively, and no optional refinement nodes are added.
Another realization frame may refine a keyed incidence only under a
separately licensed, exact, non-inventing refinement rule; the source key and
endpoint dependency must remain. Both incidences preserve the same exact
transfer slot, provenance and G1-typed item where prescribed, describe **one**
prospective transfer plan, and belong to the Gate's one Atomic group. No
`recv_R→in_R` bypass, cross-owner co-hosting, or Derive/Deliver/capability/
evidence/projection body-entry substitution is licensed. The Action's own
`ResourceAvailability` remains its independently typed occurrence-origin edge.

## 6. Boundary factorization rule

Every ordinary presenting-to-receiving **carrier relation** introduced by this
transaction, together with the boundary-classified dependencies realizing that
boundary transfer, factors as:

```text
presenting role
  -> BoundaryInput
  -> bnd_R(b)
  -> BoundaryOutput
  -> receiving role
```

A non-carrying `ControlDependency` emitted by Pattern-constructor composition is
not a carrier relation and is not reclassified as Boundary merely because its
ordinary endpoints lie on opposite Gate sides or in distinct realized domains.
It remains subject to the transaction's one Atomic group and its ordinary
control-order semantics. Such a cross-side Sequence inside the Gate body is
therefore admitted by the repaired realization rule; the older universal
cross-domain-dependency wording incorrectly excluded it.

No direct ordinary carrier or boundary bypass edge is valid.

A Gate delivery factor has a different endpoint shape:

```text
bnd_R(b)
  -> GateDeliveryFactorPlan
  -> sup_R(d).
```

Here `sup_R(d)` is boundary-spanning, with locus footprint `{λ⁻, λ⁺}`, and is
therefore outside the ordinary-node family `N_ord`. The factor is the compressed
transaction-local form permitted by [Typed Delivery](typed-delivery.md) §4. It is not a second
crossing and does not create a direct ordinary presenting-to-receiving path.

## 7. Gate delivery support

For every closed Gate delivery plan `d ∈ GateDeliveryPlanSet_b`, create exactly one:

```text
sup_R(d) : SemanticSupport
```

with:

```text
origin              BoundaryTxnPlanId b
source position     the Gate position
locus footprint     {source_locus(d), receiving_locus(d)} = {λ⁻, λ⁺}
commit group        the transaction's one Atomic group
carrier             exactly one GateDeliverySupport item
```

The carrier preserves:

```text
BoundaryTxnPlanId b
GateEvaluationRef ε̂
DeliveryDeclarationId
exact Xfer Deliver slot / TransferSlotId
exact closed source
ordered source and receiving loci
exact support role
source_typing_ref       = SourceTypingRef_b(s)
admitted_source_view    = v_s
admitted_receiving_view = w_s
declared_steps          = steps_s
```

Add exactly one edge:

```text
bnd_R(b) --GateDeliveryFactorPlan[GateDeliverySupport(d)]--> sup_R(d).
```

The factor edge and support node carry the same single support item. Canonical
boundary realization introduces no outgoing dependency edge from `sup_R(d)`.
The node is therefore a compact support endpoint, not an untyped bridge from one
ordinary domain to another.

**O3-A reference-field semantics.** The four added values are copied literally from the already retained `GateDeliveryPlan_b(s)`: `DeliveryTyping_b(s)` supplies the first three, and the immutable attached ViewSpec supplies the steps. `DeliveryTyping_R(γ)` is a **derived projection** of those three stored values, never a fifth stored field. R does not rerun `Den`, inspect source Observation metadata, or derive a view from the boundary item's `ItemView`. The support item's one view remains `ItemView_{P_R}(GateDeliverySupport,destschema_s,class(s))`; the four references are **never presented semantic views**, add no Base, local availability, edge, delivery, success or authority, and cannot be interpreted as a presentation grant. The exact source identity is carried but never dereferenced by the downstream support-core readout.

**Protected support-kind payload.** For the `GateDeliverySupport` support
kind, the protected support-kind payload of the committed support core is
exactly the eleven carrier fields preserved above. No other field is part of
that payload, none may be omitted, and none is replaced by the item's
`ItemView`. The core's semantic origin and commit role come from the anchor's
committing witness, not from this list. A profile-level description of the
support therefore reconstructs exactly these fields and the committing origin,
and nothing else.

**Representation.** The four checked fields must be readable as part of `F`—in `Carries_F` item reference fields or faithfully projected annotations `ann` on `sup_R(d)`. A merely `RF`-resident side table, RTypingCert, retained K ledger, E template or visibility snapshot is not an acceptable readout source. The *fidelity checker*, unlike the support-core readout, may use the retained K plan to verify the fields.

### 7.1 Exact source correspondence

The closed source must correspond to exactly one already-realized transaction
role of the form admitted by the plan:

```text
BoundArtifact(transfer_slot_id, carrier_ref)
  matches the exact non-ownable artifact source retained by that Deliver slot;

BoundaryRecord(record_plan_ref)
  matches exactly one retained bounded Gate record / portable-attestation plan;

ContainedProjection(occurrence_id, declaration_id)
  matches the exact projection-plan role of that contained Action occurrence
  (a SemanticSupport node under the P4 reference-node discipline), not a second
  realized artifact carrier.
```

For a contained projection, the realized projection role's producer locus must
be the closed source locus. Projection declaration identity alone is insufficient
because it is schema-local. The producing `ActionOccurrenceId` is part of the
correspondence key.

This correspondence is validated but does not create a second dependency edge.
The exact source is retained in the closed plan and carrier. The closed Atomic
contract must preserve the authoritative source **according to its source
form**:

```text
BoundArtifact        the exact already committed, admission-visible artifact
                     established under its input or import rules; this group
                     does not republish it;
BoundaryRecord       the record publication role of this same Atomic group
                     for the exact member;
ContainedProjection  the corresponding contained Action projection role of
                     this same group, only where that source form is
                     independently typed and admitted.
```

This agreement is a validity condition of the group's closed Atomic contract,
discharged by the contract's fixed success templates. It is not an
execution-time check, cannot yield a declared failure, and adds no second
support edge, source selection or publication identity.

A planned Gate-delivery source's closure to a contained projection or Gate
record is an exact plan/source correspondence, not a license for a new
source-to-`sup_R` dependency or a retroactive Gate presenting interface. When
the closed source is a preparation-bound `BoundArtifact`, its generic presenting
`BoundaryInput` is separately required by §3, but the `GateDeliveryFactorPlan`
remains uniquely indexed by the one closed Deliver plan.

**O3-A typing fidelity.** The carrier's four-field tuple `(source_typing_ref, admitted_source_view, admitted_receiving_view, declared_steps)` must equal the retained `(SourceTypingRef_b(s),v_s,w_s,steps_s)`. `RecordPlanRef(b,j)` is transported with the isomorphism on `b`; committed Observation identities are exact; view and step values are literally equal. The typed identity denotes the same exact source as `ClosedSource_b(s)`. Require `⟦declared_steps⟧_{P_R}(admitted_source_view)=admitted_receiving_view` for retained `P_R=P_K`. A record-sourced item identifies one exact member `RecordPlanRef(b,j)`, not only a record kind. `BoundArtifact` values are copied from admitted `DeliveryTyping_b(s)`, never from freshly read metadata. No `ContainedProjection` admission is invented.

### 7.2 Prospective boundary

A realized Gate delivery factor:

```text
does not report a committed delivery;
does not create a DeliveryId or GateCrossingId;
does not create Base, availability, or an Observation Artifact;
does not grant authority;
does not create a trace event.
```

It becomes committed support only if the entire Atomic group succeeds. Whether
that committed support yields a DeliveryCommitment belongs to Layer E.

### 7.3 Structural-record plan realization

For every retained member `j in StructuralRecordPlan_b`, create exactly one:

```text
rec_R(b,j) : SemanticSupport
```

with:

```text
origin              BoundaryTxnPlanId b
Gate evaluation     exact GateEvaluationRef epsilon_hat
record plan         exact structural-record plan reference j
locus footprint     {lambda^-, lambda^+}
commit group        the transaction's one Atomic group
carrier             exactly one GateRecordPlan item fixed by j
```

Add exactly one edge:

```text
bnd_R(b) --AttestationDependency[GateRecordPlan(j)]--> rec_R(b,j).
```

The historical edge-kind name does not narrow this incidence to portable
attestations: under [FlowGraph Edge Semantics](flowgraph-edge-semantics.md) it is the typed Boundary
Transaction record-plan dependency. The edge and support role preserve the same
exact record-plan item. Canonical boundary realization introduces no outgoing
dependency edge from `rec_R(b,j)`.

The two-locus footprint records association with the Boundary Transaction, not
record availability. It does not publish the record, make either side an
observer, establish portability, or license delivery. Side-specific and portable
views remain governed by the declared record schemas; actual production remains
conditional on the Atomic outcome.

## 8. Capability and resource plans

Resource relocation, capability relocation or derivation, informational Gate
delivery, and boundary-origin imports retain their distinct typed plans and carrier views.

The common boundary node records the Gate-mediated cut. It does not collapse all
payload semantics into `DC`.

## 9. Prospective crossing identity

The realization may preserve a reserved prospective crossing name for stable
references.

That name is not a semantic `GateCrossingId` until the atomic group commits.

On commit, [Successful Gate Crossing](successful-gate-crossing.md) publishes the crossing identity and one
`Disc` contribution together with all required payload effects.

## 10. Frontiers

The canonical control frontier is:

```text
Entry_b = Exit_b = {bnd_R(b)}
```

Presenting and receiving carrier interfaces and Gate-delivery-support roles are
separate data, carriage, and support frontiers. They are not added to the control
frontier merely because they are represented.

## 11. Boundary closure

A FlowGraph that includes `bnd_R(b)` must include the complete required transfer,
contained occurrence, commit-group, record, and Gate-delivery-support footprint.

For Gate-evaluation authority support this means exactly two side-local support
roles, one per Gate side, each bound to the corresponding retained local
authority footprint and each with exactly one non-carrying `BoundaryInput` into
`bnd_R(b)`.

For the delivery family this means a bijection:

```text
closed Gate delivery plan
  <-> Gate delivery support role
  <-> GateDeliveryFactorPlan edge.
```

For the structural-record family this means a bijection:

```text
retained StructuralRecordPlan_b member
  <-> rec_R(b,j) support role
  <-> AttestationDependency edge from bnd_R(b).
```

A partial boundary realization is invalid for execution.

## 12. Gate-attestation plan preservation

Each `GateAttestationPlan_b(j)` in the admitted `StructuralRecordPlan_b` family is preserved by its exact `rec_R(b,j)` support role together with the distinguished Boundary realization node, including its exact `GateAttestationPlanRef`, prospective `GateAttestationObsIdPlan`, source record/crossing success-role reference, generic Observation production specification, and fixed reliance-provenance rule inputs.

Layer R may realize carriers or support structure for a separately authorized delivery plan, but it does not publish the attestation, choose a new Observation identity, change its scopes, or infer delivery from production/portability.

The same preservation applies to every member of `GateProspectiveIds(b)` ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §10.4): each non-attestation record's `GateRecordObsIdClaim_b(j)` travels with its `rec_R(b,j)` role, and each `GateDeliveryIdClaim_b(s)` with its delivery plan. Layer R allocates none of them.

---

**Declared prerequisites**

[Action Occurrence Realization](action-occurrence-realization.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Episode Scope](episode-scope.md) · [FlowGraph](flowgraph.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Realization Commit Groups](realization-commit-groups.md) · [Realization Footprint](realization-footprint.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Delivery](typed-delivery.md)

**Used as a prerequisite by**

[Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) · [Canonical Realization](canonical-realization.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Gate-Cut Separation](gate-cut-separation.md) · [Gate-Mediated Path Factorization](gate-mediated-path-factorization.md) · [Pipeline Readiness Completeness](pipeline-readiness-completeness.md) · [Realization Soundness](realization-soundness.md) · [Realized Domain](realized-domain.md) · [Reference Realization Existence](reference-realization-existence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
