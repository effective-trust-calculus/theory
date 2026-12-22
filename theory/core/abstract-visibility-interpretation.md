[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Abstract Visibility Interpretation

## 1. Purpose

ETC fixes the semantic laws of visibility without fixing one universal concrete
Rust enum, record vocabulary, or policy language.

A **visibility interpretation** supplies the profile-relative structures needed
to interpret committed ETC history as locus-indexed semantic availability.

Write:

```text
P : VisibilityInterpretation
```

for one such profile.

A profile may be richer or poorer than another. It is lawful only when it
satisfies the interface and laws in this definition.

[Gate Obligation Opacity](gate-obligation-opacity.md) and [Witness Boundary Minimality](witness-boundary-minimality.md) are constituent
privacy laws of this interface, not downstream consequences of choosing a
profile.

## 2. Abstract signature

A visibility interpretation supplies at least:

```text
P = (
  View_P,
  ≃_P,
  family_P,
  class_P,
  disc_P,
  DiscOf_P, DiscInterp_P, ArtifactViewDiscCompat_P,
  ≼_P,
  Compatible_P,
  CarrierPresentation_P,
  DeliveryTransform_P,
  BaseIntroduction_P,
  BaseEligible_P,
  BaseInterpret_P,
  ObservationSchema_P,
  DeliverySchema_P,
  CarriageSupportPresentation_P,
  CarriageSupportTransport_P
)
```

where:

```text
View_P:
  the profile's semantic-view universe;

≃_P:
  semantic equivalence of view representations;

family_P, class_P, disc_P:
  typed view-family, view-class, and disclosure metadata;

≼_P:
  the information preorder, where v1 ≼_P v2 means that v1 reveals no more
  semantic content than v2;

Compatible_P:
  compatibility of a view with a declared carriage, observation, presentation,
  or delivery schema;

CarrierPresentation_P:
  which exact views may be introduced by presentation or possession of a
  presentable semantic carrier at a declared interface;

DeliveryTransform_P:
  the finite typed transformations permitted inside a delivery commitment;

BaseIntroduction_P:
  the admissible finite witness schemas for Base availability;

BaseEligible_P:
  the profile instance of the Base-source eligibility operation typed by
  Visibility Snapshot;

BaseInterpret_P:
  the profile instance of the source-preserving Base interpretation operation
  typed by Visibility Snapshot;

ObservationSchema_P:
  the finite schema language for producing Observation Artifacts;

DeliverySchema_P:
  the finite schema language for committing typed deliveries;

CarriageSupportPresentation_P:
  the profile's concrete finite representation language for committed carriage
  support, conforming to Committed Carriage Support;

CarriageSupportTransport_P:
  the profile's admissible finite witness language for `I_Carry(P,R)` whenever
  surrounding realization/execution representation theory supplies a
  carriage-support representation frame `R` satisfying the hypotheses required
  by Committed Carriage Support. Every claimed transport obeys the theory-owned transport algebra, support-core preservation,
  and Expansion Coherence laws. The profile does not manufacture `R` from
  presentation similarity, and an expansion witness does not require both
  descriptions to be materialized in one FlowGraph.
```

See [Visibility Snapshot](visibility-snapshot.md) · [Committed Carriage Support](committed-carriage-support.md).

The profile supplies its declared schema families together with the typed
validation and compatibility judgments defined by this interface. A Pattern,
ActionSpec, Gate, deployment, or initial execution frame supplies the actual
declarations used in one execution problem.

**Static stratum and history-indexed remainder.** The components `View_P`,
`≃_P`, `family_P`, `class_P`, `disc_P`, `DiscOf_P`, `DiscInterp_P`,
`ArtifactViewDiscCompat_P`, `≼_P`, `Compatible_P`,
`DeliveryTransform_P`, `BaseIntroduction_P` (schemas only), `ObservationSchema_P`
and `DeliverySchema_P`, together with the ingress part of `CarrierPresentation_P`
(the tables `ResView_P` and `ItemView_P`), form the static visibility
signature `VisSig(P)` owned by [Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §2. Its
static laws, S1–S8 there, restate §§4.1–4.3 and §6 at step level and are checked
at admission by `VStatic`. `BaseEligible_P`, `BaseInterpret_P`,
`CarriageSupportPresentation_P`, `CarriageSupportTransport_P` and the rest of
`CarrierPresentation_P` form the history-indexed remainder. They are members of
the same immutable instance, pinned by `VProfileRef(P)`, and their laws (§2.1,
§§5, 8–12, 15) are instance checks of this note that `VStatic` does not
establish.

### 2.1 Base-source interpretation exactness

`BaseEligible_P(s,delta)` and `BaseInterpret_P(s,delta)` are the operations typed
by [Visibility Snapshot](visibility-snapshot.md) and instantiated by the selected profile. They are not
profile callbacks with access to arbitrary runtime state.

For fixed `P`, fixed `VisSeed`, and fixed `D_vis`, the Base-source interpretation must satisfy:

```text
BASE-SOURCE-DETERMINED
  BaseEligible_P(s,delta) depends only on the semantic fields of s and delta.

BASE-EXIST
  for every `delta in BaseDecls(D_vis)`, every exact existing source selected
  by `delta` and satisfying BaseEligible_P has one BaseInterpret_P result.

BASE-NO-INVENT
  every BaseFact_P in the snapshot is the interpretation of one exact eligible
  source/declaration pair.

BASE-NO-OMIT
  every exact eligible source/declaration pair selected by D_vis appears in the
  snapshot exactly once at the semantic-record level.

BASE-FUNCTIONAL
  one fixed eligible pair cannot produce two semantically different Base facts;
  only representation-equivalent finite witness encodings may differ.

BASE-SOURCE-PRESERVING
  BaseInterpret_P preserves the exact source_ref, BaseSourceClass,
  base_declaration_ref, target locus, introduction-schema meaning, and
  initial-or-committed origin fixed by the pair.

BASE-CLASS-UNIQUE
  every Base-eligible source has exactly one BaseSourceClass; the classes are
  disjoint and DeclaredBaseSupport cannot reclassify observation, carrier,
  delivery, or availability roles.

BASE-DECLARATION-NONALIAS
  fixed D_vis contains no two Base declarations that give one exact source two
  semantically equivalent Base explanations at the same locus under the same
  schema meaning.

BASE-ELIGIBILITY-NATURAL
  corresponding source/declaration pairs under a typed semantic correspondence
  that preserves the source/declaration fields fixed by this interface satisfy
  BaseEligible_P on one side iff they satisfy it on the other; fresh-name
  spelling or witness representation cannot change eligibility.

BASE-REPRESENTATION-NATURAL
  corresponding eligible source/declaration pairs under a typed semantic
  correspondence that preserves the source/declaration fields fixed by this
  interface produce corresponding Base facts and witness meanings.
```

Permitted Base-witness variation means only two finite encodings validated by
the same `BaseIntroduction_P` schema as carrying the same introduction-witness
meaning. This clause does not introduce a second witness-equivalence relation or
a discretionary choice of Base fact.

Neither operation may inspect:

```text
Avail_P,VS;
a DeliveryWitness or effective DeliverOcc;
a partially constructed BaseFacts family or Visibility Snapshot;
W_H or another carriage-support presentation choice;
unrelated K_rest records not named by the pair;
implementation logs, caches, renderer state, or executor worklists.
```

If a fixed declaration selects an existing source but the pair is invalid under
`BaseEligible_P`, the visibility input is malformed. `BuildVisibility_P` does
not interpret invalidity as optional omission.

A `DeliveryCommitment`, effective delivery, or availability derivation is never
an admissible Base source. A profile that wants a new root after delivery must
name a distinct Base-eligible semantic source or a later-episode initial source.

### 2.2 Fixed realization ingress and later interpretation

An admission frame selects one **complete** visibility interpretation `P_K` with an independently validated static formation witness under [Visibility Profile Selection Contract](visibility-profile-selection-contract.md). Its realization frame retains the *same* immutable `P_R=P_K` prospective-carriage typing parameter. This is selection of the *interface instance*, not early
execution of `BaseEligible`, `BaseInterpret`, delivery-schema acceptance,
committed-support presentations, or least availability. The complete
lawfulness obligation for `P_R` remains governed by this note and its
privacy, Base, schema, transport and finitary laws; simply writing
`P_R` in a frame does not discharge those laws.

The semantic `CarriageItem_(P_R)` / `View_(P_R)` typing of a realized graph
is fixed before execution. A later snapshot under `Q` applies the existing
`Q` laws to the immutable history. For `Q=P_R`, no cross-profile item
translation is needed, though Base, delivery, observation, and support
validation may still fail. For `Q ≠ P_R`, no arbitrary `CarriageItem_Q`
reinterpretation, Gate disclosure amplification or transport by `δ_V`
follows from the mere selection of `Q`. Any *new* same-history `Q` transport theorem would require
independent exact compatibility of used carriage, fixed support cores and
committed delivery fields, plus the existing `Q`-specific validation.
No `Q≠P_R` constructor, bridge or sufficiency theorem is added here. A same-history snapshot under `Q ≠ P_R` does not read items or committed fields typed under `P_R` unless the history uses no such item or field; any future bridge must at least satisfy used-view agreement on the used views and ingress keys, which is a necessary screen and not a bridge ([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §6; Visibility Snapshot §2; owner choice OC-5, adopted in the scoped Option A decision). Existing independently lawful snapshot uses remain governed by their existing rules; SQ6 does not promote them to cross-profile carriage retyping. Nor is an independent `κ` interface added.

This selection has no semantic ownership over the exact Base declaration
family, which remains fixed by application/deployment; `Q`-ineligible
existing selected Base sources cause rejection, not omission.

## 3. Theory-required objects

Every lawful profile must support the theory-level distinctions among:

```text
semantic fact existence
semantic view
presentable carrier
planned typed carriage
committed carriage support
Observation Artifact production
Base availability
delivery commitment
effective delivery
local availability
observable slice
```

A profile may represent these objects differently. It may not identify them in a
way that changes lawful histories or observer-relative conclusions.

## 4. View laws

The following laws are mandatory.

### 4.1 Equivalence

`≃_P` is an equivalence relation.

Every profile operation is well-defined under replacement by equivalent views.

### 4.2 Information preorder

`≼_P` is reflexive and transitive modulo `≃_P`.

If:

```text
v1 ≃_P v1'
v2 ≃_P v2'
v1 ≼_P v2
```

then:

```text
v1' ≼_P v2'.
```

### 4.3 Typed separation

Within one fixed visibility profile `P`, views in unrelated families of
`View_P` are incomparable and incompatible by default.

A cross-family comparison or transformation **inside that same profile** exists
only through an explicit typed rule supplied by `P`.

This clause does not define comparison between `View_P` and `View_Q` for
distinct visibility profiles. Cross-profile disclosure comparison is owned by
the disclosure comparison frame of *Locus-Indexed Disclosure Projection* (outside Core),
which supplies its own typed bridge between the two endpoint profile universes.

### 4.4 Disclosure separation

The information preorder does not itself authorize disclosure.

Recipient eligibility, classification, portability, episode scope, and Gate
slot eligibility remain separate declared conditions.

**O1-A1 first-scope non-inference.** Finite artifact/view disclosure compatibility is a separate conjunction, not a consequence of `≼_P` and not an authority or availability mechanism. Its table interpretation is owned by [Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §2.2b.

## 5. Default deny

No semantic availability is inferred from absence of a declaration.

In particular:

```text
no declared view
  => no ETC-semantic disclosure;

no exact eligible Base source/declaration interpretation and no effective delivery
  => no local availability;

no declared carriage item
  => graph adjacency carries no semantic information;

no recipient-compatible delivery contract
  => committed reachability creates no delivery.
```

## 6. No implicit amplification

A delivery transformation may preserve, redact, or repackage a view, but it must
satisfy:

```text
v_receive ≼_P v_source.
```

Delivery does not create a semantically richer view.

A new view not bounded by the source view requires a separately committed
observation-production, projection, derivation, or external-introduction rule.
That new artifact or Base fact may then serve as a source for later delivery.

The bare preorder does not itself create additional available views. A
transformation admitted by `DeliveryTransform_P` must appear inside a declared
Base introduction or delivery commitment.

## 7. Carrier-presentation boundedness

Presentation or possession of a ResourceCarrier, CapabilityCarrier, or
ObservationCarrier introduces only the exact views declared by
`CarrierPresentation_P` for that interface.

It does not imply:

```text
all content views of a resource
all authority facts about a capability
all provenance of an observation
permission to use the presented carrier
```

Carrier movement and information delivery remain distinct semantic roles.

## 8. Commit closure

Visibility is interpreted only from a commit-closed semantic prefix.

A lawful profile must reject any snapshot that treats the following as committed
visibility sources:

```text
Layer K admission alone
Layer R realization alone
an uncommitted carriage edge
a planned projection
a non-committing Gate evaluation
an operational abort that published no semantic event
an implementation log entry
```

Atomic commit groups contribute their successful semantic visibility surface
all-or-none.

Declared failure may contribute only the bounded semantic records declared by
its failure contract. It does not publish successful outputs or deliveries.

## 9. Gate factorization

Every delivery whose source and destination lie across represented domain
boundaries has committed support through the corresponding Boundary Transaction
and Successful Gate Crossing.

A Gate verdict, Gate evaluation, planned boundary node, or graph path without the
committed crossing is insufficient.

The **subject and origin** of a cross-boundary delivery must be represented
by a declared manifest, projection-delivery, record, or attestation item and
its exact committed compact carriage-support factor. The item's `ItemView_P`
types its carriage descriptor; it need not equal the `source_view` or
`receiving_view` of the committed `DeliveryCommitment`. The latter views are
fixed by the admitted delivery plan and retained in the committed
`CarrySuppCore`, subject to the selected profile's declared transform and
compatibility rules. Neither an item descriptor nor a support anchor alone
introduces local availability.

## 10. Least availability

For every well-formed snapshot under `P`, local availability is exactly the
least relation generated by:

```text
Base
Delivery
```

No executor, renderer, report, trace filter, or profile callback may add a third
implicit source of availability.

## 11. Finite semantic witnessability

Every positive Base fact, delivery commitment, and availability fact has a
finite typed witness.

A profile need not have a globally finite view universe. It must be
**snapshot-finitary**:

```text
for every finite committed snapshot,
only finitely many view occurrences, Base facts, Observation Artifacts,
delivery commitments, and availability conclusions are represented.
```

A cycle of delivery commitments with no Base source proves no availability.

A profile selected by a current-Core Complete Admission Frame is additionally
finitary-static ([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §3): its view
universe and static tables are finite, so admission-time typing is a finite
table computation.

## 12. Representation invariance

Presentations related by the applicable `~=carry[P,R]` transport of
[Committed Carriage Support](committed-carriage-support.md), together with the other permitted typed
representation changes,
induce Visibility Snapshots equivalent under [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md).

Therefore implementation choices permitted by these representation laws may vary in:

```text
identifier allocation
map or index structure
eager or lazy fixed-point computation
stored or reconstructed witnesses
direct versus reconstructed compact/carrier-exact support witness presentations
serialization and cache layout
```

provided the same profile-relative semantic facts and observable slices result.

## 13. Anti-collapse laws

For every lawful profile:

```text
semantic trace event ≠ Observation Artifact
graph reachability ≠ delivery
trace visibility ≠ local availability
view availability ≠ authority
view availability ≠ ownership
carrier possession ≠ all views of the carrier
Gate verdict ≠ Successful Gate Crossing
planned carriage ≠ committed delivery
DeliveryCommitment ≠ Base source
effective delivery ≠ Base source
availability derivation ≠ Base source
```

A profile may define explicit adapters or observation schemas between these
objects. It may not identify them by default.

## 14. Application freedom

Within a lawful profile, applications and deployments may choose:

```text
which observation schemas an Action invokes
which projections are produced
which recipient scopes are declared
which Gate records or attestations are portable
which redactions or delivery transformations admitted by `P` are requested
which typed deliveries a protocol contains
```

The profile validates these declarations. It does not choose them on the
application's behalf.

## 15. Visibility conformance

An implementation conforms to this interface only when it can expose or
reconstruct finite witnesses for:

```text
every Base introduction
every committed delivery support presentation and any compact-support expansion
every cross-domain Gate factor
every positive availability conclusion
its claimed Visibility Snapshot equivalences
```

Passing a renderer snapshot test or producing the expected trace text is not a
conformance argument.

## 16. Reference profiles

A reference profile is one concrete lawful instance of `P`.

It must declare:

```text
its concrete view and observation schemas
its Base-introduction rules
its delivery-transform language
its committed carriage-support presentation / transport / expansion language
its presentation policy
its unsupported cases
its snapshot-equivalence implementation
```

A reference profile is normative for the implementation that selects it. It is
not thereby the unique ontology of ETC.

---

**Declared prerequisites**

[Committed Carriage Support](committed-carriage-support.md) · [Gate Obligation Opacity](gate-obligation-opacity.md) · [Local View Availability](local-view-availability.md) · [Observation Artifact](observation-artifact.md) · [Presentable Semantic Carrier](presentable-semantic-carrier.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md) · [Typed Delivery](typed-delivery.md) · [Typed Semantic Carriage](typed-semantic-carriage.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md) · [Visibility Snapshot](visibility-snapshot.md) · [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

**Used as a prerequisite by**

[Boundary View Boundedness](boundary-view-boundedness.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Ordinary Effect Visibility Locality](ordinary-effect-visibility-locality.md) · [Resource Content Non-Disclosure](resource-content-non-disclosure.md) · [Visibility Base Source Exactness and Transport](visibility-base-source-exactness-and-transport.md) · [Visibility Snapshot Invariance](visibility-snapshot-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
