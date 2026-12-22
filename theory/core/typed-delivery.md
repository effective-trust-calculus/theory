[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Typed Delivery

## 1. Delivery commitment

For visibility interpretation `P`, let `F_d` denote the already-fixed realized
context of the execution problem in which delivery record `d` commits.

A **typed delivery commitment** is one committed semantic record:

```text
DelCommit_P(d) = (
  DeliveryId(d),
  source_view(d),
  source_locus(d),
  receiving_view(d),
  receiving_locus(d),
  delivery_schema(d),
  contract_ref(d),
  support_anchor(d),
  boundary_refs(d),
  transform_witness(d),
  commit_origin(d)
)
```

A commitment states that, if its source view is available at its source locus,
the declared committed support may introduce the receiving view at the receiving
locus.

The commitment is defined without presupposing source availability.

`contract_ref(d)` names the admitted delivery declaration whose plan the
commitment discharges. Contract references are sorted by the kind of declaration
they name. For an ordinary local delivery, `contract_ref(d)` is the structural
reference `LocalDeliveryRef(tau,pi,delta)` of the local delivery subdeclaration,
a value of the local-delivery sort. That sort is disjoint from the Gate
declaration identity `DeliveryDeclarationId(b,s)` and from every other sort.

That value and every other field of an ordinary local delivery, except the
fresh `DeliveryId(d)`, are fixed by the publishing role in the downstream
[Commit Contract Event Schema](commit-contract-event-schema.md) §3. This note fixes no further `contract_ref`
content; the Gate counterpart is fixed by the source-owned Gate plan
([Boundary Transaction Envelope](boundary-transaction-envelope.md) §8) and [Commit Contract Event Schema](commit-contract-event-schema.md) §3.1.

The support field fixes the actual committed support anchor independently of any
downstream support-presentation choice, relative to the already-fixed realized
context:

```text
support_anchor(d) = a_d : CommittedSupportAnchor(F_d).
```

The visibility profile does not choose which realized support object committed.

**SQ6-A+ commit-time typing.** In a pipeline-derived
realized execution typed by `RFrame[P_R]`, the subscript `P` in the
**committed record** `DelCommit_P(d)` denotes the fixed view/carriage typing
`P_R` already associated with the publishing realization context.
It does not authorize Layer E to choose among later visibility profiles.
Every record field, including `source_view`, `receiving_view`,
`delivery_schema`, `transform_witness`, `support_anchor`, `contract_ref`
and Gate/boundary references, remains exactly what was committed.
For another `Q`, the later snapshot predicate
`DeliveryCommitment_(Q,VS)(d)` may be checked *only against that exact
record*, including its already-fixed source/receiving views and transform.
It may reject; it may not rewrite a redaction or reselect a support anchor.
This clarification is not a proof that `Q` can validate the record.

**SQ6-T2 assembly evidence.** The phrase "publishing realization context" above means the exact `RTypingCert` attached to the valid `EAIn`, not an implicit reconstruction of `P_R` from `d`, `F`, or the support anchor. The local `LDRoleKey` template is fixed under `P_K=P_R` by [Commit Contract Event Schema](commit-contract-event-schema.md) §3. A different snapshot `Q` can accept only the *already-committed* fields it is entitled to validate; no Gate receiving view, source view, transform, schema, origin or anchor can be replaced in place. This provision is not a cross-profile acceptance theorem.

### 1.1 Gate source content and noncollapse

The Gate declaration sort `DeliveryDeclarationId(b,s)` is fixed by the
closed plan `GateDeliveryPlan_b(s)` of [Boundary Transaction Envelope](boundary-transaction-envelope.md) §8.
For the presently supported Core Gate-delivery source class, `source_view(d)`, `receiving_view(d)`,
`delivery_schema(d)`, `transform_witness(d)`, and all boundary/source fields
are resolved and typed from the admitted Gate Deliver ViewSpec and exact
source production contract before the event role is assembled. The exact
Gate commitment fields are published by `GDRoleKey(b,s)` as specified in
[Commit Contract Event Schema](commit-contract-event-schema.md) §3.1. Its `boundary_refs(d)` is the crossing
citation together with the item citation and kind of §7.1. This resolves the historic §1 missing
Gate `contract_ref` *content* without mixing the sort with ordinary local
delivery. `DeliveryCommitment` remains distinct from `EffectiveDelivery`:
neither valid typing nor atomic publication implies a source availability
fact, Base source, or observation at the receiving locus.

## 2. Snapshot membership

For Visibility Snapshot `VS` under profile `P`, write:

```text
DeliveryCommitment_P,VS(d)
```

when `d` is included by the snapshot's commit-closed semantic prefix, passes the
profile's delivery-schema checks, and its committed support anchor admits at least
one lawful finite profile presentation as required by section 4.

When `P` is fixed by context, retain the established abbreviation:

```text
DeliveryCommitment_VS(d).
```

A planned delivery, an uncommitted carriage path, or a renderer's inferred
recipient relation is not a delivery commitment.

## 3. Source and receiving views

Every commitment names exact profile-relative views:

```text
v0 = source_view(d)
v1 = receiving_view(d).
```

The destination view is not inferred from the destination node, carrier, or
recipient identity.

## 4. Committed delivery support

The semantic record cites one already committed support anchor:

```text
a_d = support_anchor(d) : CommittedSupportAnchor(F_d)
```

with one fixed semantic support core:

```text
CarrySuppCore(F_d,a_d).
```

For a selected profile `P` and lawful snapshot `VS`, a **delivery support** witness
for `d` is any finite presentation:

```text
support_ref_P,VS(d)
  : CarrySuppPres_P(F_d,a_d)
```

accepted by the snapshot/profile validation rules.

This witness presents an already fixed semantic core. It is not a Layer E
publication and cannot change which support anchor committed.

**Same-step committed results (SSR).** In this note, "already committed",
"committed" and "existing", said of anything a delivery commitment `d` cites
(its support anchor, its crossing citation or its delivered item), mean a
committed result of the semantic commit step that publishes `d` or of an
earlier committed step. They never mean a result of a later step, a planned or
realized object, or a value supplied as precommit input to the step. A
same-step citation is resolved against the complete committed bundle of that
step ([Semantic Execution Trace](semantic-execution-trace.md) §2), never against part of it. SSR adds no
causal order; the trace's own generators fix whatever order the trace records.

- **Ordinary local delivery.** The cited anchor is committed in the same atomic
  step as `d` by the subdeclaration's carriage-support role. It is already
  committed in the sense of this section: a committed result of that step. No
  earlier semantic step is required.
- **Gate delivery (TD4-G).** A Gate delivery commitment discharging
  `DeliveryDeclarationId(b,s)` cites the compact anchor committed by the Gate
  carriage-support role of the same declaration in the same Atomic Success
  step, and the crossing published by that step. Precommit validation refers
  only to the exact realized `CompactSupportRef_F` and the fixed
  support-publication template. The committed grounding `CommitGround_F(r)` is
  constructed from that step's own normative support publication (downstream,
  [Layer E Carriage-Support Handoff](layer-e-carriage-support-handoff.md) §2.2). It is never supplied in a
  precommit capsule, invented by a profile, or recovered by an executor lookup.
  No earlier semantic step is required.

The actual anchor may be path-based or compact. A compact witness may carry one
valid semantic expansion:

```text
ExpandCarry_P(s,pi_hat)
```

to a carrier-exact support description of the same `CarrySuppCore(F_d,a_d)`.
The description need not be simultaneously materialized as an ordinary path in
`F_d`.

Alternative finite support witnesses may replace one another only through the
carriage-support representation transport of [Committed Carriage Support](committed-carriage-support.md) in
the surrounding representation frame:

```text
s ~=carry[P,R] t.
```

Every actual path incidence in `Inc_Fd(a_d)` carries the exact declared semantic
view or a profile-authorized non-amplifying transformation of it. A dependency
path that carries no declared semantic view cannot become a path support anchor.
A compact anchor with no lawful profile presentation is not usable as delivery
support under that profile.

## 5. Delivery transform

The transform witness records a finite sequence of profile-authorized steps from
`v0` to `v1`.

Every delivery transform satisfies:

```text
v1 ≼_P v0.
```

Delivery may preserve, redact, or repackage semantic content. It may not create a
richer or unrelated view.

The information preorder alone does not choose a transform. The commitment must
name the concrete lawful transformation sequence.

## 6. New-view production is separate

A projection, local computation, structural-record production, attestation
production, or declared external introduction may create a new Observation
Artifact whose view is not bounded by a previously available transport view.

That is a separate committed semantic effect.

Once produced, the exact committed observation-production role may be selected by a
separate fixed downstream Base declaration and lawfully interpreted as a Base source.
The observation schema supplies view/introduction meaning; it does not itself publish
the Base fact. A committed delivery whose exact source view is a view of that artifact
is effective exactly under §9, when that view is available at its source locus.
This availability may be established by that production's selected Base declaration
or by another lawful finite availability witness of the same exact view-locus pair.
The commitment's independently fixed exact source artifact, declaration, support anchor,
item citation and transformation are unchanged; equal views do not license substitution
of those fields. Neither production nor delivery-derived availability creates a new
Base source.

Therefore:

```text
observation production ≠ delivery amplification.
```

## 7. Cross-domain factor

Every cross-domain support incidence represented by the committed anchor, and
every protected cross-domain fact retained by its `CarrySuppCore`, is grounded
through a committed Boundary Transaction and Successful Gate Crossing.

The commitment must cite the relevant crossing and one declared:

```text
transfer-manifest item
projection-delivery item
bounded boundary record delivery
portable attestation delivery
```

A profile presentation may repackage or reconstruct finite evidence for that
support. It may not erase the required crossing or manufacture one that the
committed core does not contain.

A Gate verdict or a planned boundary node does not create an open channel.

### 7.1 Gate delivery item citation (CITE-SRC)

For a Gate delivery commitment `d` discharging `DeliveryDeclarationId(b,s)`, the
boundary-reference field has three typed positions:

```text
boundary_refs(d) = GateRefs(χ, κ_b(s), ι_b(s))
```

`χ` is the crossing citation, `κ_b(s)` the **item citation kind** and `ι_b(s)`
the **delivery item citation**. For an ordinary local delivery
`boundary_refs(d) = Empty` ([Commit Contract Event Schema](commit-contract-event-schema.md) §3). `GateRefs` and
`Empty` name typed positions, not a serialization.

**Formation.** The item citation of a retained `GateDeliveryPlan_b(s)` is its
closed source, read in citation position:

```text
ι_b(s) := ClosedSource_b(s)            (Boundary Transaction Envelope §8)
```

The citation sort is the tagged source sum of [Boundary Transaction Envelope](boundary-transaction-envelope.md)
§8, and the inclusion is the identity on it. No wrapper, name or second value
is formed. The kind is a function of that source and of the record-subfamily
membership owned by [Boundary Transaction Envelope](boundary-transaction-envelope.md) §§10.1, 10.3:

```text
κ_b(s) :=
  transfer-manifest item            if ι_b(s) = BoundArtifact(TransferSlotId(s), c)
  bounded boundary record delivery  if ι_b(s) = BoundaryRecord(RecordPlanRef(b,j)),
                                       j ∈ StructuralRecordPlan_b \ GateAttestationPlanSet_b
  portable attestation delivery     if ι_b(s) = BoundaryRecord(RecordPlanRef(b,j)),
                                       j ∈ GateAttestationPlanSet_b
  projection-delivery item          if ι_b(s) = ContainedProjection(τ,π)
```

These are the four kinds of §7. A `ContainedProjection` source has no
current-Core typed source lookup ([Boundary Transaction Envelope](boundary-transaction-envelope.md) §8.1), so its
Gate probe is discarded before any citation is used; the last line forms nothing
in current Core.

```text
CITE-SRC    the item citation of d is exactly the closed source of the plan d
            discharges; no other source, and no source with an equal view,
            schema, class or kind, may stand in its place;
CITE-INJ    distinct complete closed-source values have distinct citations;
            in particular RecordPlanRef(b,j1) ≠ RecordPlanRef(b,j2) gives
            distinct citations even when the two members agree in schema,
            class and every view;
CITE-SHARE  citations are non-exclusive and are compared as complete tagged
            closed-source values: two retained Deliver slots with literally
            equal closed sources have equal citations, as for two slots
            closed to the same BoundaryRecord(RecordPlanRef(b,j));
            BoundArtifact(TransferSlotId(s),c) keeps its slot parameter, so
            two slots bound to one carrier c have distinct citations of one
            artifact; either way the commitments stay distinct by
            contract_ref, DeliveryId, support anchor and publishing role, and
            no rule here authorizes duplicate transfer of an ownable carrier
            or changes G2 eligibility;
CITE-KIND   the kind is determined as above and never from a view, schema,
            payload or presentation; the four kinds are pairwise disjoint, and
            the BoundaryRecord constructor alone does not determine its kind;
CITE-FIX    the citation and its kind are fixed by the retained plan once
            source closure has succeeded; they add no formation stage, check,
            admission decision or failure class, and leave no Layer E choice;
CITE-TRANS  the citation transports exactly as the closed source does, by
            the correspondence that governs the comparison and never by a
            separate item map: under a typed admission correspondence of one
            Pattern (Typed Admission Equivalence §§3, 6), with the result
            isomorphism on b and j for a BoundaryRecord source and literally
            for a pre-existing BoundArtifact, whose slot and carrier that
            correspondence fixes; under cross-Pattern Gate and boundary
            refinement, by the licensed slot-and-source correspondence of the
            refinement, so corresponding citations need not be raw-equal;
            within one fixed execution problem it is fixed;
CITE-NOT    a citation is not a semantic identity, an Observation, a read of a
            committed record, a Base source, an availability fact, a
            presentation grant, an eligibility judgment, a second support or
            an authority; portability, recipient, classification and scope
            eligibility remain the admitted G2 checks.
```

**Exact source correspondence (O6).** For each
retained Deliver slot, three differently typed objects designate the one closed
source:

```text
ManifestSourceDesignation_b(s)           read from the bound manifest entry
                                         (Boundary Transaction Envelope §4.3)
exact closed source of GateDeliverySupport(d)
                                         (Boundary Transaction Realization §7, downstream)
ι_b(s)                                   this section
```

Each designates `ClosedSource_b(s)`. They are compared as typed source
designations, not as raw stored fields: a prepared `ExactCarrierRef(s)` entry is
copied into the manifest unchanged, and its readout, not its stored form, is
the tagged `BoundArtifact` value. Under CITE-SRC the third is the closed source
itself, so the correspondence holds by construction for every supported source
form. No equality is inferred from kind, schema or view.

**Same-step use.** For a `BoundaryRecord` source of the same transaction, the
cited member's Observation is a committed result of the step that publishes `d`
(§4, SSR). The citation value is formed from the retained plan before commitment;
its referent is identified against that step's complete committed bundle by the
downstream publication contract ([Commit Contract Event Schema](commit-contract-event-schema.md) §3.3), and
that identification is never an input of the step. The commitment designates
that Observation as its delivered item; nothing about availability or effective
delivery follows.

### 7.2 Citations are not presentation

An exact citation, like an exact manifest entry, discloses nothing by being
committed. Which loci may be shown the crossing citation, the kind or the item
citation is decided by the selected visibility profile's presentation rules. The
field-level presentation obligation that [Boundary Transfer Contract](boundary-transfer-contract.md) §8 defers
for manifest fields covers these delivery citations as well; it remains open
(PS-M). A record-plan reference can reveal equality or structural identity if
it is presented.

## 8. Recipient and policy compatibility

A delivery commitment is valid only when its schema establishes:

```text
source-view compatibility
receiving-view compatibility
source and destination locus eligibility
classification and episode-scope compatibility
boundary-slot eligibility where applicable
contract and commit-origin consistency
```

These checks are separate from the information preorder.

For an ordinary local delivery, contract and commit-origin consistency includes
the agreement fixed by [Commit Contract Event Schema](commit-contract-event-schema.md) §3:

- `contract_ref(d)` is the reference of the subdeclaration whose role published
  `d`;
- `support_anchor(d)` is the anchor committed by that same subdeclaration's
  carriage-support role;
- the source view, delivery schema, transformation witness and receiving view
  are the ones that subdeclaration declares, the receiving view being the
  denotation of the declared step sequence applied to the source view;
- the receiving locus is the producer locus, equal to the source locus, and the
  subdeclaration's recipient policy admits it.

A delivery whose contract names one subdeclaration while its anchor or any
declared field belongs to another is not consistent, even when the two
subdeclarations have identical content in every other respect.

**O1/O3 Gate case.** For pipeline-derived Gate delivery, every committed field and the support/contract origins equal the retained `GateDeliveryPlan_b(s)` and the committed same-step template. Source/receiving view, locus, classification, slot and scope compatibility under the immutable admission profile `P_K` are discharged by admitted G2 and its exact-frame re-admission evidence at E assembly (`RTypingCert`, `PipelineDerived`). They are **not** re-derived by consulting mutable policy or history at Visibility. The realized item stores the *meaning-bearing* admitted views/steps in F (O3); the typed certificate carries *permission-bearing* re-admission evidence (O1). A later lawful visibility interpretation `Q` may reject or present a committed delivery under its own rules, but may not retroactively replace `P_K`, the committed fields, or the witness. Compatibility does not imply effective delivery.

For a Gate delivery, contract and commit-origin consistency includes
`boundary_refs(d) = GateRefs(χ, κ_b(s), ι_b(s))`, where `χ` is the crossing
published by the same Atomic Success and `(κ_b(s), ι_b(s))` is the §7.1
citation of the retained plan. A commitment citing another member, another
source with an equal view or schema, another kind or another crossing is not
consistent.

## 9. Effective delivery

A delivery commitment becomes **effective** in the derivation of local
availability exactly when its source view is already available:

```text
DeliveryCommitment_P,VS(d)
Avail_P,VS(source_view(d), source_locus(d))
```

The corresponding Delivery rule may then derive:

```text
Avail_P,VS(receiving_view(d), receiving_locus(d)).
```

Effective delivery is derived by [Local View Availability](local-view-availability.md). It is not a second
commit event and need not be stored as an independent semantic fact.

## 10. Unsupported cycles

Suppose delivery commitments form a cycle:

```text
(v1,λ1) -> (v2,λ2) -> ... -> (v1,λ1)
```

with no Base-available member.

The cycle establishes no availability. Commitments are conditional propagation
facts; they are not self-justifying sources.

## 11. Observation delivery

Delivery of an existing Observation Artifact changes where its declared artifact
view or reduced payload view is available.

It does not create a new ObservationId merely because a new locus can inspect the
same artifact.

"Existing" has the §4 SSR meaning: the delivered artifact may be a committed
result of the same step, as for a Gate record published by the same Atomic
Boundary Transaction.

A changed payload, origin, classification, assurance class, or episode scope
requires a separately produced artifact.

## 12. Resource and capability carriers

A committed ResourceCarrier or CapabilityCarrier transfer is not reduced to a
Typed Delivery.

Ownership, possession, token identity, authority, and linearity change only
through the corresponding committed semantic effect.

The resulting committed carrier-presentation role may be selected by a separate fixed
downstream Base declaration as a carrier-presentation source. Carrier possession,
`Presents_P`, and the presentation role do not independently publish a Base fact. A
profile may also validate a separate informational delivery *about* the carrier.

## 13. Delivery witness

A finite delivery witness preserves enough typed structure to audit:

```text
delivery identity
source and receiving views up to ≃_P
source and receiving loci
contract and schema identity
actual committed support anchor and CarrySuppCore
selected support presentation up to ~=carry[P,R]
transform sequence
classification and recipient checks
Successful Gate Crossing references, item citation and item kind where used
commit origin
```

It need not expose hidden payloads beyond the named views.

---

**Declared prerequisites**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Committed Carriage Support](committed-carriage-support.md) · [Presentable Semantic Carrier](presentable-semantic-carrier.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md) · [Typed Semantic Carriage](typed-semantic-carriage.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Asymmetric Boundary Observability](asymmetric-boundary-observability.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Declared Episode Carry](declared-episode-carry.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [Local Delivery Declaration Fiber](local-delivery-declaration-fiber.md) · [Local View Availability](local-view-availability.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Resource Content Non-Disclosure](resource-content-non-disclosure.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Staged Carry Disclosure Boundedness](staged-carry-disclosure-boundedness.md) · [Structural Observation](structural-observation.md) · [Visibility Snapshot](visibility-snapshot.md) · [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md) · [Visibility Snapshot Invariance](visibility-snapshot-invariance.md) · [Visibility Snapshot Support-Presentation Invariance](visibility-snapshot-support-presentation-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
