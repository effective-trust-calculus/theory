[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Observation Artifact

## 1. Definition

Under visibility interpretation `P`, an **Observation Artifact** is an
identity-bearing classified semantic record:

```text
Obs_P(o) = (
  ObservationId(o),
  schema_P(o),
  role_P(o),
  payload_view_P(o),
  artifact_view_P(o),
  classification_P(o),
  origin(o),
  producer_locus(o),
  initial_availability_policy_P(o),
  assurance_class_P(o),
  episode_scope_P(o)
)
```

It records or discloses exactly the bounded semantic content declared by its
schema.

### 1.1 Commit-time typing index

An Observation Artifact committed by a pipeline-derived execution is typed
under the exact profile `P_R` retained by that execution's realization-typing
certificate. Its `_P` fields are `_P_R` fields, fixed at commit and never
retyped. For a classified projection artifact, `schema_P_R(o)` and
`classification_P_R(o)` are the projection schema and classification checked
at admission by check V1 of ActionSpec Semantic Contract §13 under
`P_K = P_R`. For a Gate record or attestation artifact, the Gate item check
`G1` (Canonical Lifting Fold §7.5) types the record item's view and forms its
record schema in `ObservationSchema_P_K`, with a declared classification
compatible with it. Under S28 the Gate record fields (payload and
artifact views, availability policy, assurance class, episode scope and
producing locus) are fixed by `GateRecordObsPlan_b(j)` and checked by G2
before a retained transaction can commit. An
initial artifact declared by an episode frame is typed under that frame's
`P_K`. A later snapshot under a profile `Q ≠ P_R` does not read these fields
(Visibility Snapshot §2); used-view agreement
([Visibility Profile Selection Contract](visibility-profile-selection-contract.md) §6) is only a necessary screen for a
future bridge. This is owner
choice OC-4 (adopted in the scoped Option A decision): commit-time typing rather than per-snapshot retyping,
consistent with the fixing of `source_view(d)` at commit by Commit Contract
Event Schema §3.

### 1.2 Gate member-specific typing formation

For every retained `StructuralRecordPlan_b` member, `GateRecordObsPlan_b(j)`
([Boundary Transaction Envelope](boundary-transaction-envelope.md) §10.3) must supply a complete generic
Observation production specification before commitment. A record schema and
an `ItemView(GateRecord,...)` value do not alone determine its artifact view,
producer locus, availability policy or episode scope. The successful event
role publishes exactly the eleven-field Observation described by the retained
member plan, with the fixed selected profile `P_R=P_K`; it cannot select a
view or producing side from private runtime content. One plan member denotes
one Observation production role. Attestation prospective identities retain
their established exact `GateAttestationObsIdPlan`; no generic second
attestation identity is allocated. Production alone is not a Base source or
local availability. The original §1.1 paragraph documents the historical
SQ6-R3 gap. This §1.2 states the S28 formation requirement.

## 2. Identity

```text
ObservationId(o) : ObservationId
```

is stable within the artifact's declared scope.

Observation identity is distinct from:

```text
ResourceId
CapabilityId
ActionOccurrenceId
GateEvaluationId
GateCrossingId
FlowGraph NodeId
semantic trace event identity
```

### 2.1 Producing-episode identity versus permitted-use episode scope (first scope)

For every committed Observation `o`, its episode-local semantic identity is in the
fiber of its **actual producing episode**. Where it is subsequently designated
from another episode, an exact history route supplies that producing `EpisodeId`
together with `ObservationId(o)`. A field describing which episodes may use `o`
cannot rebase its production identity or substitute for the source episode in
a persistent designation.

In particular, the generic immutable `episode_scope_P(o)` is a declaration
that constrains permitted **uses**, not a universal lookup key for the
`ObservationId` namespace. In the familiar nominal case its value equals the
producing episode's identity, but that equality must not be generalized into
the claim that every future permitted-use value *is* the producing episode.
The specialized Gate structural-record formation and interpretation, if
adopted, must keep a non-nominal permitted-use value distinct from the
producing episode identity anchored by its exact successful origin.

This clarification supplies no general scope-value grammar, import, or
permission rule for other Observation roles and does not alter the immutable
eleven-coordinate Observation tuple.

## 3. Schema and role

`schema_P(o)` belongs to the observation-schema language supplied by `P`.

Distinguished ETC observation roles include:

```text
StructuralObservation
ProjectionObservation
BoundaryRecord
GateAttestation
```

These roles are theorem-relevant. They need not be the complete concrete enum of
every lawful profile.

A profile may add another observation schema only with explicit payload,
classification, origin, assurance, and availability constraints. Such constraints
govern whether a separate fixed visibility Base declaration is lawful; the
observation schema does not itself publish a Base fact.

## 4. Payload view

```text
payload_view_P(o) : View_P
```

is the complete semantic payload represented by the artifact.

The artifact does not expose every fact associated with its origin or referent.

## 5. Artifact view

```text
artifact_view_P(o) : View_P
```

is the exact view made available when `ObservationCarrier(o)` is presented under
the artifact's declared presentation schema.

It includes only the identity, metadata, and payload content permitted by the
schema.

The profile must relate `artifact_view_P(o)` and `payload_view_P(o)` explicitly.
No observer receives the source object's other views merely by receiving the
artifact.

## 6. Classification

```text
classification_P(o)
```

specifies the disclosure class, eligible recipients or scopes, portability, and
other profile-defined restrictions.

For a Gate-produced record, the record plan declares the classification on
**that Observation** (not on its selected `View_P` type). A permitted form for
its recipient component is a finite side-relative specification using
`presenting` and `receiving`, resolved against the Gate's exact declared loci
`λ⁻(g)` and `λ⁺(g)` before `G2_record` and recipient validation. A profile's
`class_P`/`disc_P` view metadata remain separate and must be compatible as
required by the selected profile. A different artifact may have the same view
but different recipient eligibility. No change to an artifact's classification
is licensed by transforming or redacting its delivered view.

The resolution is performed **once**, against the producing Gate, when the
record plan is formed. The committed `classification_P(o)` stores the resolved
finite locus set and is immutable under §1.1. A later Gate that delivers `o` as a
committed source checks its own receiving locus against that stored set; it
never re-resolves `presenting` or `receiving` against its own loci.

Classification is not authority. It constrains availability and delivery.

**First-scope Gate record disclosure name (O1).** The record member declares `DName(c_j)` (or `⊥`); its formed disclosure class is `dc(c_j) := DiscOf_{P_K}(DName(c_j))` when defined. The class label `ClassLabel(c_j)` and a view's `disc_{P_K}(v)` remain different sorts. A missing interpretation fails a required Gate-source match. The complete immutable `c_j`—including the producing-side-resolved recipient set, portability, scope and other restrictions—is still checked independently. A class pair does not reclassify an artifact by delivery.

## 7. Origin

```text
origin(o)
```

identifies the committed semantic effect or declared external source responsible
for the artifact.

Possible origin families include:

```text
ActionOccurrenceId
GateEvaluationId for a bounded evaluation record
GateCrossingId
BoundaryTxnPlanId together with committed crossing identity
committed declared-failure occurrence
initial semantic frame
explicit external boundary source
```

Origin is a provenance anchor: the immediate represented source datum for the
artifact. It is not the artifact's complete provenance graph and is not proof of
truth beyond the artifact's assurance class.

## 8. Production

Write:

```text
Produced_VS(o)
```

when the artifact is included in the commit-closed Visibility Snapshot with its
required semantic origin.

Layer K admission, Layer R realization, planned record creation, and an
implementation log entry do not produce an Observation Artifact.

An operational abort that publishes no semantic event cannot be an observation
origin.

## 9. Production and availability are separate

Production and local availability are distinct facts:

```text
Produced_VS(o)
AvailObs_VS(o,λ)
```

The committed observation-production role may be selected by one fixed visibility Base declaration as an `ObservationProduction` Base source. The observation schema and `initial_availability_policy_P(o)` constrain whether that source/declaration pair is lawful and what view/locus meaning it may have; neither field independently publishes a Base fact. Production alone does not imply global, domain-wide, or even producer-local availability.

## 10. Observation availability

Define:

```text
AvailObs_VS(o,λ)
  iff
Avail_VS(artifact_view_P(o),λ).
```

A profile may separately deliver or present a reduced payload view without
presenting the complete artifact view, but that must be named by its own view and
schema.

## 11. Observations are not resources by default

Observation Artifacts do not automatically use resource ownership, revision,
lifecycle, or linear-consumption rules.

A profile or application may wrap an observation in a ResourceCarrier, but that
is a separate modeled object and presentation rule.

## 12. Observations are not capabilities

An observation may state that authority existed or may satisfy a later evidence
predicate.

It does not authorize future action unless a separate capability or obligation
rule explicitly supplies that authority.

## 13. Immutability

For one `ObservationId`, the following are immutable:

```text
schema and role
payload view
artifact view
origin
classification
assurance class
episode scope
```

A changed projection, classification, assurance statement, or payload requires a
new artifact identity or a separately declared versioning discipline.

## 14. Gate-attestation identity specialization

When an Observation Artifact has the distinguished `GateAttestation` role, its semantic artifact identity remains its one `ObservationId`.

Domain-specific notation may expose:

```text
AttestationId(a) := GateAttestationIdView(ObservationId(a)).
```

`AttestationId` is not independently allocated. Equality of the typed view is exactly equality of the underlying Observation identity modulo the declared representation equivalence. `ObservationId` uniqueness remains scope-relative; neither `ObservationId` nor `AttestationId` becomes a protocol-global lookup key.

The successful publication event identity that produces the artifact is separate from the artifact identity.

The generic immutable `episode_scope_P(a)` remains part of the complete Observation artifact. A Gate-attestation-specific claim/audience `scope(a)` is a distinct coordinate supplied by the Gate-attestation schema. Lawful later reuse must satisfy both; neither widens the other.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [Locus](locus.md) · [Presentable Semantic Carrier](presentable-semantic-carrier.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md) · [Visibility Profile Selection Contract](visibility-profile-selection-contract.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Classified Projection Observation](classified-projection-observation.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Gate Attestation](gate-attestation.md) · [Gate Schema](gate-schema.md) · [Local View Availability](local-view-availability.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Structural Observation](structural-observation.md) · [Visibility Snapshot](visibility-snapshot.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
