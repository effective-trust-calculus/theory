[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)


# Boundary Transaction Envelope

## 1. Purpose

A successful Gate crossing may need to coordinate several semantic changes:

```text
one Disc contribution
resource or capability relocation between loci
projection-artifact delivery
receiving-side provisioning
presenting-side retirement or attenuation
bounded structural records
contained local Action Occurrence completions
```

These changes must not commit independently and leave a half-crossed state.

The **Boundary Transaction Envelope** is their all-or-nothing semantic commit
plan and eventual commit unit.

## 2. Plan identity

Every admitted envelope has one dynamic plan identity:

```text
b : BoundaryTxnPlanId
```

The exact typed name `b : BoundaryTxnPlanId` is prepared and staged-freshness-claimed in the Gate evaluation contract **before query issuance**. Its structural Gate origin is fixed at preparation. Only after complete successful body and source closure, G1/G2 and envelope validation is `BoundaryTxnPlan(b)` formed and retained. A failure releases the provisional `b` claim without rewriting the issue history; `b` is not a member of `GateProspectiveIds(b)`, whose values are separate prospective identities.

It is distinct from:

```text
GateKey
GateEvaluationId
GateCrossingId
ActionOccurrenceId
FlowGraph NodeId
CommitGroupId
```



The exact typed plan identity `b : BoundaryTxnPlanId` is **prepared and freshness-claimed in the Gate evaluation contract before query issuance** (Gate Evaluation Occurrence §5). Its name and structural Gate origin are fixed before the guarded-body probe. At that time it is a *planned identity*, not an admitted Boundary Transaction envelope. A `BoundaryTxnPlan(b)` is **formed and retained only on successful Gate admission** after complete body and source closure, G1/G2 and envelope validation. Failure releases the provisional plan-name claim and retains no boundary transaction plan. `b` itself is not a member of `GateProspectiveIds(b)`; that family contains the separately formed prospective identities owned by the eventual plan.
## 3. Reserved prospective crossing name

The plan reserves exactly one fresh typed name, its crossing-name claim (§4):

```text
χ^plan
```

for deterministic later references.

Reservation of that name does not create a semantic `GateCrossingId` or a `Disc`
event.

If and only if the complete envelope commits, the reserved name is published as:

```text
χ : GateCrossingId
```

as the transaction's committed crossing identity under the downstream crossing-publication rule.

## 4. Envelope

For accepted evaluation `ε`, define:

```text
BTxnPlan(b) = (
  b,
  GateEvaluationRef ε̂,
  CrossingNameClaim χ^plan,
  ManifestPlan_b,
  ResourcePlacementPlan_b,
  CapabilityPlan_b,
  GateDeliveryPlanSet_b,
  LocalOccurrencePlanSet_b,
  StructuralRecordPlan_b,
  CommitConditions_b
)
```

Every component is finite and fixed in shape by the Gate schema and admitted
bindings. The current body is Gate-flat; `LocalOccurrencePlanSet_b` contains no
nested Boundary Transaction plan.

## 4.1 Semantic-effect channel exhaustiveness

The component tuple of §4 is **exhaustive for successful semantic effects of the
Boundary Transaction**. Every successful effect committed by the transaction is
carried by exactly one declared component family:

```text
CrossingNameClaim χ^plan
  publishes the one Successful Gate Crossing on Commit;

ResourcePlacementPlan_b
  performs only the declared owner-locus / placement changes of existing
  resource occurrences; it does not create a new revision or D_res incidence;

CapabilityPlan_b
  carries the direct boundary capability relocations, attenuations, derivations,
  or source retirements required by the transfer contract;

GateDeliveryPlanSet_b
  carries the exact prospective informational-delivery declarations obtained by
  closing the Gate's statically declared `Deliver` transfer slots against exact
  transaction sources; it creates no source artifact and commits no support or
  availability merely by existing;

LocalOccurrencePlanSet_b
  carries every resource lifecycle or derivation effect, ordinary primary
  capability mutation, and classified projection creation declared by the
  enclosed Action Occurrence contracts;

ManifestPlan_b
  records the bound transfer manifest and carriage facts; it is not an
  independent resource, authority, projection-creation, or crossing channel;

StructuralRecordPlan_b
  carries only the bounded structural records permitted by the Gate schema;

CommitConditions_b
  is fixed to the empty family in current Core (§4.2); it contributes neither
  a further executable commitment guard nor a successful semantic effect.
```

No resource creation, lifecycle advance, retirement, or derivation; no primary
capability-state mutation; no classified projection creation; and no boundary
crossing may commit through an undeclared envelope channel.

In particular, the current envelope has **no direct boundary-level classified
projection-creation channel outside `LocalOccurrencePlanSet_b`**. A future
extension that needs such a channel must add it explicitly to the envelope and
to the static Gate contract before any verdict is known; it may not be inferred
from `GateDeliveryPlanSet_b` or from a positive verdict.

## 4.2 Exhaustive current-Core commit-condition formation

For every retained current-Core Boundary Transaction `b`, form the exact
component:

```text
CommitConditions_b := ∅.
```

There is no additional independent envelope-level guard family in current
Core. **This does not waive** source closure, Gate admission/G1/G2, retained
claim validity, realization fidelity, Atomic closure validity, readiness,
any declared boundary semantic check, or all-or-none publication. Those
obligations retain their pre-existing owners; none is reclassified as an
empty `Check_b`, and the empty coordinate is not a second guard evaluator.

A future nonempty coordinate requires an explicit pre-verdict declaration
source, a finite formation rule and an owned commitment/evaluation meaning.
Neither an undeclared `Cond(g)` read nor a later runtime predicate may be
smuggled into this coordinate. The empty family transports uniquely under
corresponding typed admissions and is preserved by boundary refinement.

## 4.3 Prepared manifest shape and exact post-YES binding (M-EXACT)

The pre-query `ManifestShape(g,β_xfer^plan)` of [Boundary Transfer Contract](boundary-transfer-contract.md)
§8 is not the fully bound `ManifestPlan_b` of §4. Once the guarded body and
`StructuralRecordPlan_b` have admitted, Layer K first uniquely closes all
required Deliver sources (§8) and then forms:

```text
ManifestPlan_b := BindManifest_b(ManifestShape(g,β_xfer^plan), ClosedSource_b).
```

`BindManifest_b` is finite and source-determined. It retains exactly one
entry per positioned transfer slot and no extra entries. A member whose
prepared source is an `ExactCarrierRef(s)` is copied unchanged with its typed
source and manifest fields; a member whose prepared source is a
`PlannedBoundarySourceRole(s)` receives `ClosedSource_b(s)` (§8), validated
against the prepared role and the static slot.
A missing, duplicate, wrong-kind, wrong-member or unclosed required source
rejects the Gate probe. No committed content is read, selected or created.

**Typed source readout.** Each bound Deliver entry has one read-only typed
source designation:

```text
ManifestSourceDesignation_b(s) :=
  ClosedSource_b(s)                     for an entry whose prepared source
                                        was PlannedBoundarySourceRole(s);
  BoundArtifact(TransferSlotId(s), c)   for an entry copied unchanged from
                                        ExactCarrierRef(s) naming c.
```

The readout leaves every stored entry as formed: an exact entry keeps the
representation it was copied with, and the readout is a definitional function
of that stored binding, not a decoder applied at Layer E. By §8 CLOSE-EXACT,
`ManifestSourceDesignation_b(s) = ClosedSource_b(s)` for every Deliver slot of
every retained `b`. A downstream owner that compares the manifest with the
closed source, the realized support carrier or a delivery item citation compares
these designations, not raw stored fields.

For the first-scope same-b non-attestation record-sourced Deliver slot `s`,
whose uniquely closed source is `BoundaryRecord(RecordPlanRef(b,j))`, its
bound manifest entry has the **typed** fields:

```text
ManifestSlot_b(s) = (
  slot         := (GateKey(g), TransferSlotId(s)),
  mode         := Deliver,
  source_kind  := BoundaryRecord,
  source_ref   := RecordPlanRef(b,j)
).
```

This is a component of the existing `ManifestPlan_b`, not a new envelope
coordinate, carrier, primary effect, fresh identity, or reference to a
committed Observation. The `slot` above is **positioned**, unlike the static
schema-level disclosure matcher `(GateSchemaId(g),TransferSlotId(s))`.
This first-scope entry form admits no new source class. Entries for every
other mode and source form are those of the copy rule above, with all of
their declared payload-manifest fields.

The reservation `χ^plan` and any typed prospective manifest designation
derived from it do not dereference the future committed manifest.
On Atomic Success the committed manifest must be copied from the retained
`ManifestPlan_b` by its independently owned crossing-publication contract;
this subsection neither performs that E publication nor grants any
manifest presentation permission.

## 5. Crossing plan

The crossing-name claim contributes one `Disc(χ)` if and only if the whole
envelope commits.

No subsystem may publish the crossing identity or `Disc` before all payload and
ownership postconditions are ready.

## 6. Carrier relocation plan

`ResourcePlacementPlan_b` may relocate ownership of a live resource identity from `λ⁻` to
`λ⁺`. Relocation alone preserves the current occurrence; the Atomic envelope
may also commit one separately admitted contained version `Advance`.

Such relocation:

```text
changes unique owner locus on commit
does not by itself create a new revision
does not by itself create D_res
does not leave an independently live source copy
```

A lifecycle advance, content transformation, or derived output belongs to a
separately declared local Action Occurrence plan.

When a Relocate slot has an authorized receiving-side contained `Advance`,
the complete Atomic poststate composes compatible writes, not sequential
precommit effects: the boundary placement assigns unique owner `λ⁺`, and the
contained Action's output-owner clause independently assigns `loc(τ)=λ⁺`.
The two owner writes **agree** by the receiving-side locus restriction. The Action alone
supplies the `V`/content transition from `(r,k)` to `(r,k+1)`; the boundary
plan neither emits another `V` nor creates an extra current/source copy. For a revision-free contained plan, the
post-commit current occurrence is unchanged. `Retire` through that same slot's
receiving destination role is excluded at admission by the Boundary Transfer
Contract §3 rule.

## 7. Capability plan

`CapabilityPlan_b` is the finite transaction-native capability-effect family
induced by the Gate's bound ownable capability transfer declarations. Every
entry is grounded in `Xfer(g)` and may implement, according to the declared
transfer contract:

```text
relocation of one existing token
provenance-preserving derivation of receiving-side tokens
attenuation or source retirement required by that transfer
```

There is no independent Boundary-Transaction capability-mutation channel outside
this transfer-grounded family and the ordinary `AuthMut` effects owned by
contained Action Occurrences. In particular, an empty `Xfer(g)` induces an empty
`CapabilityPlan_b`.

These are planned primary authority mutations and must satisfy Authority Conservation on commit. Every entry that produces a capability output from represented source tokens — whether declared as a `Derive` transfer instance, an attenuation, or any other source-backed output of this plan — retains the exact `Src_xfer`, `Out_xfer`, governing frame, source dispositions, provenance relation, and distinct-source envelope-dominance injection required by [Boundary Transfer Contract](boundary-transfer-contract.md) §11. This discharges the typed-witness obligation that [Authority Conservation](authority-conservation.md) §6 places on boundary and coordinated source-backed transformations, which is stated for the transformation and not for the transfer-slot label. Layer E may not reconstruct that witness from endpoint similarity.

A `Relocate` entry produces no capability output and therefore carries no derivation witness; it carries the exclusive source transfer claim and the owner change fixed by [Boundary Transfer Contract](boundary-transfer-contract.md) §11.

Every bound ownable capability source carrier is also covered by the transaction's staged capability transfer claims. Those claims are separate from Gate-admission authority reservations and discharge costs and commit no capability-state mutation merely by existing.

**Static output-entry formation (bounded current Core).** For an ownable
`Derive` transfer slot `s`, the Gate's static `binding_constraints` may contain a
finite, typed `CapOutputEntrySpec_g(s,k)`, where
`k : CapOutputEntryKind = Derive | Attenuate`. `CapOutputEntryKind` is an
**output-entry kind**, not a new transfer mode. Each such specification is fixed
in the Gate's declared `Xfer(g)` before the bounded query, and includes the
finite ordered output-position family, K-typed output-record shapes (without
new `CapId` values), the declared source-index roles, and terminal-disposition
obligations. These are structural contract data, not a private-runtime output.
No `Relocate` or `Deliver` slot forms an output-producing specification. The
bounded current-Core route for direct capability outputs is limited to these two kinds; any other
output-producing form requires a separately declared and reviewed formation
rule, not an inferred key.

For a retained plan, an output-producing entry `e` of `CapabilityPlan_b` is
formed **only** by binding one of those static specifications against the exact
pre-query carrier references and the [Boundary Transfer Contract](boundary-transfer-contract.md) §11
witness. Its structural key is
`EntryKey_b(e) = (TransferSlotId(s_e), CapOutputEntryKind(e))`, with at most one
output-producing entry per slot ([Boundary Transfer Contract](boundary-transfer-contract.md) §3), and its
output positions are `(s_e,k,i)` for `i ∈ Index(Out_e)`. Every source index in
`image(m_e)` designates the slot's own bound carrier `β_xfer^plan(s_e)`
([Boundary Transfer Contract](boundary-transfer-contract.md) §11, source containment), so
`Index(Out_e) = {0}` in current Core. The K-closed `Out_e[i]` record shape and exact bound witness
are frozen before the envelope is retained. The filled-in fresh `CapId` is
supplied separately by §10.4. Neither an outcome, a record's raw spelling, nor
Layer E may create a new entry kind, entry key or output position. These
static formation restrictions are **additional rules**, not
consequences of the three transfer modes.

**Boundary global source injection (BGSI).** A retained plan satisfies BGSI
when the exact source tokens of all its direct output positions are pairwise
distinct, none is the live carrier of a `Relocate` entry, and none is a
contained `AuthMut` transforming source. The first two clauses follow from the
formation rules above with [Boundary Transfer Contract](boundary-transfer-contract.md) §§3, 7, 11: one
output-producing entry per slot, source containment, and distinct ownable
carriers across slots. The third follows from the exclusivity of the slot's
transfer claim against body authority reservations; Canonical Lifting Fold
§7.5 states that derivation and performs the explicit finite check. BGSI is
a derived validity condition instantiating [Authority Conservation](authority-conservation.md) §3 and
[Linear Use Discipline](linear-use-discipline.md) §2, not an independent authority axiom. A transfer
claim alone does not establish it: without source containment an entry could
name a source that no slot binds and no claim protects.

## 8. Gate delivery plan set

Let `DeliverSlots(g)` be the ordered subfamily of `Xfer(g)` whose transfer mode
is `Deliver`. After the Gate verdict is `YES`, the guarded body fully admits,
and `StructuralRecordPlan_b` is fixed, Layer K closes every retained Deliver slot
against exactly one admitted source.

For `s in DeliverSlots(g)`, define the structurally identified declaration:

```text
DeliveryDeclarationId(b,s) := (BoundaryTxnPlanId b, TransferSlotId(s)).
```

The corresponding **closed Gate delivery plan** is:

```text
GateDeliveryPlan_b(s) = (
  DeliveryDeclarationId(b,s),
  TransferSlotId(s),
  GateKey(g),
  GateEvaluationRef ε̂,
  ClosedSource_b(s),
  source_locus_b(s),
  receiving_locus_b(s),
  destination_role(s),
  disclosure_class(s),
  provenance_policy(s),
  delivery_view_role_b(s),
  support_role_b(s)
).
```

`ClosedSource_b(s)` must be the unique exact source admitted by the transaction
for the slot's fixed `source_role`. The current source forms are:

```text
BoundArtifact(TransferSlotId(s), CarrierRef)
  an already represented exact non-ownable artifact bound by beta_xfer^plan;

BoundaryRecord(RecordPlanRef)
  one exact bounded record / portable-attestation source retained by
  StructuralRecordPlan_b and permitted by the Gate's record schemas;

ContainedProjection(ActionOccurrenceId tau, ProjectionDeclaration pi)
  the exact classified projection plan of one contained admitted Action
  occurrence, with producer locus equal to source_locus_b(s).
```

For a `Deliver` slot whose binding is an `ExactCarrierRef(s)` naming the
non-ownable carrier `c`, closure is immediate and reads nothing:
`ClosedSource_b(s) := BoundArtifact(TransferSlotId(s), c)` (**CLOSE-EXACT**).
A pre-query `PlannedBoundarySourceRole(s)` is not itself a closed source. It must
resolve uniquely to one of these exact forms after body admission. Missing,
ambiguous, type-incompatible, disclosure-incompatible, or provenance-incompatible
resolution makes envelope construction fail and the complete Gate probe is
discarded. Projection declaration identity without the producing
`ActionOccurrenceId` is insufficient.

Define the finite family:

```text
GateDeliveryPlanSet_b
  = < GateDeliveryPlan_b(s) | s in DeliverSlots(g) >
```

in the static transfer-slot order. There is exactly one plan per retained
`Deliver` slot and no plan without such a slot. Side/portable record schemas may
constrain the source but cannot add a plan independently of `Xfer(g)`.

The family is prospective contract structure. It does not create a projection,
record, attestation, crossing, authority fact, committed carriage support,
DeliveryCommitment, effective delivery, or receiving-locus availability. Layer R
realizes its support and Layer E may commit that already-declared support only if
the whole Boundary Transaction succeeds.

A new classified projection remains represented separately as a planned `PO`
contribution of one contained Action Occurrence.

### 8.1 Exact plan-field formation and derived views

For the existing twelve-field tuple in §8, use these constructors:

```text
source_locus_b(s)       := λ⁻(g)
receiving_locus_b(s)    := λ⁺(g)
delivery_view_role_b(s) := destschema_s
support_role_b(s)       := sup(b, DeliveryDeclarationId(b,s))
```

The `sup(b,d)` expression denotes a **K-level structural support-role key**,
not the Layer R support node `sup_R(d)` or a committed support anchor. These
identities must be transported, not interchanged. `class(s)` is the slot's declared disclosure-class **name** (`DName`), or `⊥` when absent. Its interpretation is `DiscOf_{P_K}(class(s))` ([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §2.2b). The `GateDeliverySupport` item key preserves the declared name. The attached
`GateDeliverViewSpec_g(s)` is the static tuple `(selector_s,destschema_s,steps_s)`
of [Boundary Transfer Contract](boundary-transfer-contract.md) §3.1. It is not a thirteenth field of the §8
tuple unless an explicit future schema revision makes it one.

For each closed exact source `S=ClosedSource_b(s)`, define a **partial typed
source lookup** `Den_{P_K}(selector_s,S)` with these source-specific cases:

```text
BoundArtifact(s,c):
  require exact admission-visible committed non-ownable structural-Observation
  identity o_c, immutable Obs_{P_K}(o_c), exact profile identity, and
  PolicySnapshot.TransferSourceSupport(o_c,GateKey(g),TransferSlotId(s));
  ArtifactView -> its fixed artifact_view_{P_K}(o_c);
  ContractView(k) -> the uniquely declared view of k in o_c's source contract.

BoundaryRecord(RecordPlanRef(b,j)):
  require the complete retained typed GateRecordObsPlan_b(j) of §10.3;
  ArtifactView -> exact declared artifact_view of that one member;
  ContractView(k) -> a uniquely named reduced view from that member's
  production/presentation contract, if any.

ContainedProjection(τ,π):
  undefined in current Core pending source-owner projection
  Observation field typing; later rules must be supplied by that owner.
```

The lookup reads the exact **declared or committed immutable source-typing
record**, never `Presents_P`, a payload, future execution, `FlowGraph`, a
visibility snapshot, an unowned value, or a schema set as an arbitrary view.
An undefined lookup discards the Gate probe. The presently supported Core Gate-delivery source class
includes only the first two cases and requires a declared source-contract key
for every `ContractView(k)`.

After unique closure derive:

```text
v_s := Den_{P_K}(selector_s,S)
w_s := ⟦steps_s⟧_{P_K}(v_s)
GateDeliverySupportItemKey_b(s) :=
  (GateDeliverySupport,destschema_s,class(s)).
```

`v_s,w_s` are derived plan typing, not current §8 tuple fields, and neither
is selected at commit. The retained plan contains a named derived typing subrecord:

```text
DeliveryTyping_b(s) = (SourceTypingRef_b(s), v_s, w_s).
```

`SourceTypingRef_b(s)` is the exact typed reference to a committed immutable
Observation metadata record or a retained `GateRecordObsPlan_b(j)`; it is not
new authority, evidence or an independent certificate. The actual admission
proves the source metadata and policy checks against its complete frame;
Layer R preserves `ExactAdmissionFrameRef` and downstream `RTypingCert`
verification re-runs admission on that frame. The frame-free portion of
`RTypeOK` checks the retained values and static transform, not an independent
permission claim. `w_s ≼_{P_K} v_s` follows when the sequence is well typed
under `VStatic(P_K)` and SEQ-NA. The Boundary Transaction carries
one exact Gate delivery plan per Deliver slot; no independently deliverable
record or attestation is introduced here.

### 8.2 Gate DeliveryId name-supply claim

For every retained `Deliver` slot `s` of `b`, Layer K attaches exactly one
**typed prospective Gate-delivery identity claim** to its exact
`DeliveryDeclarationId(b,s)`:

```text
GateDeliveryIdClaim_b(s) : FreshClaim[DeliveryId]
key(GateDeliveryIdClaim_b(s)) = (b, TransferSlotId(s), DeliveryId)
```

This is a fresh-**name supply obligation**, not a committed `DeliveryId`,
publication, item, support role, or thirteenth coordinate of the twelve-field
`GateDeliveryPlan_b(s)`. It is represented by the retained transaction's fixed
fresh-claim family: a `KLedger.FreshClaims` entry induced by `BoundaryTxnPlan(b)`
(Staged Admission Ledger §1.1), carried into `Theta(q_b)`'s staged-claim
footprint (Realized Execution Problem §2.4). It is a member of `GateProspectiveIds(b)`
(§10.4). It must be well formed, namespace-compatible and disjoint from all
other typed fresh claims when admission retains the transaction. Missing or
multiply formed supply discards the Gate probe; it is not repaired at Layer E.

Upon Atomic Success only, the unique corresponding `GDRoleKey(b,s)` consumes
that fixed typed supply to publish one fresh `DeliveryId(d)`. The fresh identity
is determined up to permitted typed renaming; its concrete value was not a
committed observation at K. On noncommit/failure the prospective claim is
released without a semantic `DeliveryId`. This clause does not change the
source view, `DeliveryTyping`, availability, `DeliveryCommitment` content other
than its identity, or the exact semantics of `GateDeliveryPlanSet_b`.

The name-supply claim is part of the **admitted/realized problem** for
`Realized Execution Problem` §2.3. The Layer E closure may neither invent
an additional identity nor derive a fresh-name entitlement from a successful
Gate verdict. See `Commit Contract Event Schema` §3.1.

### 8.3 Historical crossing-record source designation (first route)

For an exact `BoundArtifact(TransferSlotId(s),CarrierRef)` whose record is an
imported **non-attestation Gate crossing record**, `CarrierRef` resolves to
one admission-visible structural-record import entry of the already-fixed
Complete Admission Frame. Its exact source is designated by the pair
`(EpisodeId_source, ObservationId_source)`, not a bare `ObservationId`.
`SourceTypingRef_b(s)` and `DeliveryTyping_b(s)` must refer to the same
resolved record/metadata, never to a different entry with an equal view.

The importing frame supplies the independently established imported entry, including the complete immutable generic typing of Complete Admission Frame §2.1. For the historical non-attestation crossing-record Deliver branch of `ExactHistoricalCrossingLineage`, §8.1 forms `Den` from the exact artifact view of this entry; the other selectors of §8.1 do not confer permission for this tag. The Canonical Lifting Fold post-YES check consumes the exact immutable classification, producing locus, portability, and scope of the same entry; no view-equality substitution is permitted. This is the typed lookup and retained-reference rule, not a second permission judgment.
That entry is neither produced by Boundary Transaction Envelope nor inferred from possession or
`EvidenceSupport_F`. Pre-query source binding still validates only the
bound carrier reference's type and identity as already required by §8.
Post-YES `G2` checks source metadata, same-object designation, immutable
scope, recipient policy and the exact
`TransferSourceSupport_F(o,GateKey(g),TransferSlotId(s))` declaration.
A failed source resolution or any failed binding/policy check discards the
entire Gate probe. No new source constructor, pre-query permission lookup,
attestation-import rule, or delivery authority is created here.

## 9. Contained local occurrence plans

`LocalOccurrencePlanSet_b` is a finite family of admitted ordinary Action
Occurrence contracts at `λ⁻` or `λ⁺` included in the transaction.

Each occurrence:

```text
retains its own ActionOccurrenceId
retains one ordinary locus
retains local D_res incidence only
is classified independently after successful commitment
```

The envelope groups their commitment. It does not fuse their identities.

## 10. Structural-record plan

### 10.0 Exact member keys

For the complete finite `StructuralRecordPlan_b`, every retained member has a
unique typed reference `RecordPlanRef(b,j)`. The index `j` is schema- and
binding-grounded, representable by `(member_declaration,
optional binding_role_index)`. The assignment is injective **over the whole
plan**, including across member subfamilies and repeated instances. Each
repeated instance must have a distinct retained binding-role index. Names are
formed from stable semantic/structural anchors, not iteration order or
constructor branches that disappear. Corresponding typed admissions transport
`j` under their fresh-name isomorphism. `GateAttestationPlanRef(b,j)` is its
distinct typed attestation subfamily reference; prospective `ObservationId`
and commit-event identity remain separate. A restriction that one certificate
profile places on record schemas is **not** a general admissibility rule.

The plan may include bounded records declared by the Gate schema, including
typed provenance and later crossing-record fields.

Structural records do not become capabilities, resource ancestry, or classified
projections merely by being retained.

### 10.3 Complete Gate-record Observation production

Every retained `j ∈ StructuralRecordPlan_b` denotes exactly one prospective
structural Observation production role. There is **no retained non-Observation
record subfamily**. Evaluation records from discarded probes are outside this
plan. Each member requires a source-owned total production template:

```text
GateRecordObsPlan_b(j) = (
  RecordPlanRef(b,j),
  prospective ObservationId: GateRecordObsIdClaim_b(j), or
    GateAttestationObsIdPlan(b,j) for an attestation member (§10.4),
  schema_P, role_P, payload_view_P, artifact_view_P,
  classification_P, origin, producer_locus,
  initial_availability_policy_P, assurance_class_P, episode_scope_P
)
```

The template has all eleven `Obs_P` coordinates once the prospective id is published;
all non-identity values are fixed by admitted declarations or explicit
functions of retained typed sources. For crossing records and Gate
attestations, `origin` is the prospective crossing name reserved in §3,
resolved to the actual `GateCrossingId` only on the same atomic successful
commit; no independent crossing may be selected. Record schema membership alone does not
pick a unique `artifact_view`. Every member declares one exact
`ArtifactViewDecl(j)` and one production locus of sort `Locus`. In current
Core that locus is `λ⁻(g)` for a presenting-side member and `λ⁺(g)` for a
receiving-side member; a member produced at any other locus (for example a
boundary interface) has no current-Core formation and fails `G2_record`. This
is one of the current-Core Gate record limits, not a normal-form claim about every
boundary-produced record.

For attestation members, specialize §10.1's complete generic Observation
production specification, retaining its prospective ObservationId, exact
crossing/record success source, Gate-specific scopes and reliance-provenance
rule. Their producing side must be explicitly declared in the
`AttestationProductionSchema` (the positive witness chooses `λ⁻(g)`). Every non-attestation
member has exactly one typed prospective identity claim formed at admission:

```text
GateRecordObsIdClaim_b(j) : FreshClaim[ObservationId]
key(GateRecordObsIdClaim_b(j)) = (b, RecordPlanRef(b,j), ObservationId)
```

It is a fresh-name supply obligation, not a committed `ObservationId`, a
publication, or a thirteenth plan field. Missing or multiply formed supply fails
`G2_record`. On Atomic Success only `StructuralRecordRoleKey(b,j)` consumes it and
publishes the member's Observation under that identity. On noncommit it is
released and no `ObservationId` is published. An attestation member has no such
claim; its `GateAttestationObsIdPlan(b,j)` is the identity. Layer E allocates no
Gate-record Observation identity.

Production, classified visibility, source availability, evidence use, and
`Deliver` remain separate. A receiving-side local record's mere production
neither provides its view at the presenting locus nor makes every Gate delivery
from it ill-typed.

### 10.3.1 First non-attestation producer scope formation

For `j ∈ StructuralRecordPlan_b \ GateAttestationPlanSet_b`, the producing
Gate's exact side-record schema fixes `GateRecordEpisodeUseMode(g,j)` at
K-time (§10.3 and [Gate Schema](gate-schema.md) §11.2). Form its one immutable
`episode_scope_P(j)` as follows:

```text
CurrentProducingEpisode
  -> episode_scope_P(j) = EpisodeId_F

NoProducerEpisodeRestriction
  -> episode_scope_P(j) = NoProducerEpisodeRestriction
```

The latter is an **explicitly tagged non-`EpisodeId` value** of the
non-attestation Gate-record episode-*use* scope language. It leaves the
producing episode and the namespace of `ObservationId` fixed by the actual
producing Gate/crossing, never by the permitted-use field. An existing
nominal `EpisodeId` value is read exactly as before; no legacy record is
retyped into the new constructor. The scope mode is fixed in the retained
record plan and published unchanged on Atomic Success; declared failure
publishes neither the record nor a replacement scope.

`G2_record` requires that this mode is formed by the exact producing schema,
that the retained record's field matches the resulting value, that the
complete record plan remains well-typed under the selected `P_K` schema
and declared producer scope mode, and that no non-attestation member is
silently formed with a third scope value.
A missing producer declaration is **not** an unrestricted declaration.
Attestation members are excluded and no attestation scope constructor is
introduced.

`NoProducerEpisodeRestriction` says only that the producer imposes no
additional **episode identity** restriction on lawful later use. It does
not establish historical import, transfer-source policy, recipient
eligibility, carriage, Base, evidence support, authority, availability,
delivery commitment, or delivery effectiveness. All those checks remain
independent.

### 10.4 Gate-native prospective identity family

The **Gate-native** identities of `b` are those published by the Gate
transaction's own success roles, not by a contained ordinary occurrence. They are
fixed before Layer E:

```text
GateProspectiveIds(b) =
    { χ^plan }                                                          §3
  ⊎ { GateAttestationObsIdPlan(b,j) | j ∈ GateAttestationPlanSet_b }    §10.1
  ⊎ { GateRecordObsIdClaim_b(j)     | j ∈ StructuralRecordPlan_b
                                         \ GateAttestationPlanSet_b }   §10.3
  ⊎ { GateDeliveryIdClaim_b(s)      | s ∈ DeliverSlots(g) }              §8.2
  ⊎ { GateCapOutClaim_b(s,k,i)       | (s,k,i) direct output position } §7
```

```text
PID-FIX    each member is formed at admission, exactly one per index, before
           the transaction is retained;
PID-DISJ   the supplied values of the members are pairwise distinct; each is
           distinct from the supplied value of every retained fresh claim
           outside the family and from every name the frame's FreshNameState
           marks unavailable (Complete Admission Frame §7);
PID-PRES   realization, re-admission and execution correspondence preserve each
           member exactly, up to the typed renaming of Typed Admission
           Equivalence; none is reallocated, fused, split or rebound;
PID-USE    on Atomic Success each member is consumed by exactly one success
           role: the crossing publication (χ), the attestation role (§10.1),
           StructuralRecordRoleKey(b,j), GDRoleKey(b,s), or
           BoundaryDARoleKey(b,s,k,i) for a direct output position;
PID-REL    on Atomic DeclaredFailure, blocked noncommit or discarded
           precommit probe every unconsumed member is released and none
           is published.
```

Each member has a **key** and a **supplied value**:

| Member | Key | Supplied value |
|---|---|---|
| crossing name | `b` | `χ^plan` (§3) |
| attestation identity | `GateAttestationPlanRef(b,j)` | `GateAttestationObsIdPlan(b,j)` (§10.1) |
| record identity claim | `(b, RecordPlanRef(b,j), ObservationId)` | the claim's typed fresh `ObservationId` (§10.3) |
| delivery identity claim | `(b, TransferSlotId(s), DeliveryId)` | the claim's typed fresh `DeliveryId` (§8.2) |
| boundary capability output identity claim | `(b, TransferSlotId(s), k, i, CapId)` | `CapOut^plan_b(s,k,i) : CapId`, the supplied value of `GateCapOutClaim_b(s,k,i)` (§7) |

Keys are structural and are never published as semantic identities. A key,
or a component of one such as `b` or `RecordPlanRef(b,j)`, may still occur as
a typed reference value inside committed content: `Crossing(χ)` carries `b`,
and the bound manifest of §4.3 carries `RecordPlanRef(b,j)`. Such an
occurrence publishes no identity and allocates nothing. A supplied value becomes a committed
semantic identity (`GateCrossingId`, `ObservationId`, `DeliveryId`) only on
Atomic Success, through the member's one consuming role. Event identities
`(q_b,RoleKey)` are neither keys nor values. Membership allocates nothing: an
attestation member's value is its existing `GateAttestationObsIdPlan(b,j)`, and
no further claim is formed for it. That value is reserved, with its retained plan
member, as one plan-reserved entry of `KLedger.FreshClaims` (Staged Admission
Ledger §1.1, no orphan fresh claim); this entry is what PID-USE consumes and
PID-REL releases.

**Scope.** The family covers the crossing name, every
structural-record identity, every Gate delivery identity, and each fresh
`CapId` of a statically formed direct capability-output position of `b`.
Precisely one `GateCapOutClaim_b(s,k,i) : FreshClaim[CapId]` is created from the
frame's typed `FreshNameState` for each such position. PID-FIX, PID-DISJ,
PID-PRES, PID-USE and PID-REL apply without exception: the supplied `CapId`
is published by exactly one `BoundaryDARoleKey(b,s,k,i)` on Atomic Success,
and is released without publication on DeclaredFailure or blocked noncommit.
This staged claim gives an identity **only**, no authority or precommit token.
Its capacity source remains the §11 injection fixed in §7. A `Relocate`
preserves the existing token identity and creates no output claim.

Identities published by a contained ordinary occurrence are not members:
planned resource outputs `β_out^plan`, reserved output capabilities
`AuthOut^plan`, reserved projection identities `ProjObsIdPlan_τ(π)`, and
local-delivery identities. Their source, consumer, and finalization rules
remain owned by their ordinary occurrence contracts; a contained local
delivery's `DeliveryId` is the supplied value of its `LocalDeliveryIdClaim`
([Action Occurrence](action-occurrence.md)). Every published identity
must independently satisfy [Realized Execution Problem](realized-execution-problem.md) §2.3.

`GateProspectiveIds(b)` adds no authority, view, availability, item or support
role. A downstream note that must protect Gate-native prospective identities
cites this family rather than enumerating its current members.

## 11. Atomicity

At the envelope successful-effect publication layer there are exactly two
dispositions:

```text
Commit:
  every declared crossing, transfer, ownership, authority, Gate delivery,
  local occurrence, and structural-record postcondition commits.

NonCommit:
  none of those successful postconditions commits.
```

Their relationship to Layer E terminal semantics is:

```text
Layer E Success
  -> Commit;

Layer E DeclaredFailure(C)
  -> NonCommit;

operational abort before semantic commitment
  -> no Layer E terminal result and no Commit.
```

`NonCommit` is not a third Layer E semantic outcome and is not itself a
transaction failure class.

No valid state contains a receiver-side carrier without the crossing, the
crossing without required delivery, or one required payload effect without its
companions.

## 12. Staged-claim finalization

On Commit, Gate and payload-operation footprints follow the successful claim finalization fixed by the transaction contract.

On NonCommit, every provisional staged claim owned by the transaction is
released according to its fixed noncommit claim finalization: authority reservations,
ownable capability transfer claims, resource claims, and fresh-name claims. A
separately admitted declared failure may apply only the failure claim finalization
already fixed by its own commit contract; noncommitment cannot silently spend,
relocate, retire, publish, or retain an otherwise uncommitted staged object.

## 13. Ownership, linearity, and provenance

The committed post-state must preserve Unique Ownership, Linear Use Discipline,
and Authority Conservation.

For every relocated ownable carrier, source ownership ends in the same semantic
transaction that destination ownership begins.

A carrier first entering represented ETC state through the envelope receives an
explicit boundary-origin category.

## 14. Primary-effect projection

After commitment, the transaction contributes:

```text
one DC contribution for Disc(χ)
plus every separately committed LS, LE, LC, DA, or PO contribution
```

Cross-boundary manifest membership does not hide local lifecycle, authority, or
projection effects.

## 15. Realization boundary

Layer R represents `BTxnPlan(b)` as one atomic commit group.

That representation is still a plan. It is not a Successful Gate Crossing until
Layer E commits it.

## 16. Implementation neutrality

The theory does not require one storage engine transaction, process, or machine.
It requires externally committed semantic behavior equivalent to the all-or-
nothing envelope.

## 10.1 Gate-attestation structural-record plans

`StructuralRecordPlan_b` contains a distinguished finite subfamily:

```text
GateAttestationPlanSet_b ⊆ StructuralRecordPlan_b.
```

For each member `j`:

```text
GateAttestationPlan_b(j) = (
  GateAttestationPlanRef(b,j),
  GateAttestationObsIdPlan(b,j),
  AttestationProductionSchemaRef,
  source-crossing/record success role,
  attested-fact declaration,
  generic Observation production specification,
  Gate-specific scope / assurance / validity / portability metadata,
  reliance-provenance rule inputs
).
```

`GateAttestationPlanRef` identifies the structural-record plan member. `GateAttestationObsIdPlan` is the separately fixed prospective semantic `ObservationId` to be published on successful atomic commitment. Neither is the Layer-E event identity.

The complete immutable generic Observation production specification includes the exact `episode_scope_P` value or a fixed functional rule uniquely determining it from the retained plan inputs. Gate-specific `scope(a)` is a separate coordinate.

Every plan is closed before Layer E from the Gate schema, the exact accepted `GateEvaluationRef`, the prospective crossing/record role, and other retained transaction inputs. Layer E has no freedom to choose a different Observation identity, source role, reliance-provenance value, or scope.

## 10.2 Attestation production / portability / delivery separation

A Gate-attestation structural-record plan authorizes only the declared successful artifact production role. It does not itself authorize boundary information delivery.

```text
AttestationProductionSchema
  ≠ PortableRecordSchema
  ≠ Xfer Deliver authorization
  ≠ GateDeliveryPlan_b
```

and:

```text
produced
  ≠ portable-eligible
  ≠ scheduled for delivery
  ≠ delivered
  ≠ available.
```

If an `Xfer(g)` `Deliver` slot names the planned attestation as its exact transaction source, the corresponding `GateDeliveryPlanSet_b` member points to the exact `GateAttestationPlanRef`/structural-record source role. The planned Gate delivery route remains exclusive.

This note describes the prospective role through generic Observation/structural-record machinery and [Gate Schema](gate-schema.md); it must not depend on the downstream [Gate Attestation](gate-attestation.md) definition.

## 17. Exact evaluation reference

`BTxnPlan(b)` carries the exact `GateEvaluationRef` of the accepted evaluation that caused the plan to be retained. No Boundary Transaction object may replace it with a bare local `GateEvaluationId`.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Authority Conservation](authority-conservation.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Episode Scope](episode-scope.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md) · [Gate Schema](gate-schema.md) · [Linear Use Discipline](linear-use-discipline.md) · [Observation Artifact](observation-artifact.md) · [Unique Ownership](unique-ownership.md)

**Used as a prerequisite by**

[Admitted Pattern Structure](admitted-pattern-structure.md) · [Aggregate Generator Projection](aggregate-generator-projection.md) · [Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Bounded Boundary Record](bounded-boundary-record.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Complete Admission Frame](complete-admission-frame.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Delegate Adequacy](delegate-adequacy.md) · [FlowGraph Node Families](flowgraph-node-families.md) · [Gate Adequacy](gate-adequacy.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md) · [Layer E Fresh-Identity Support Stability](layer-e-fresh-identity-support-stability.md) · [Primary Effect Projection](primary-effect-projection.md) · [Realization Commit Groups](realization-commit-groups.md) · [Realization Footprint](realization-footprint.md) · [Realized Execution Problem](realized-execution-problem.md) · [Reference Realization Existence](reference-realization-existence.md) · [Semantic Commit Step](semantic-commit-step.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Admission Equivalence](typed-admission-equivalence.md) · [Typed Delivery](typed-delivery.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
