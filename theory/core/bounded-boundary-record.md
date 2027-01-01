[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Bounded Boundary Record

## 1. Definition

A **bounded boundary record** is a Structural Observation produced under one
Gate schema's `RecordSchema`.

Two primary families are:

```text
BoundaryEvaluationRecord(ε̂)
BoundaryCrossingRecord(χ)
```

The first records a bounded evaluation outcome. The second records a successful
committed crossing.

## 2. Evaluation record

A persistent evaluation record may include:

```text
GateSchemaId
GateKey
GateEvaluationRef ε̂
SnapshotId
verdict class
VerdictRef
schema-declared non-success reason class
schema-declared verdict provenance class
```

The exact `GateEvaluationRef` is the persistent source designation. An
explicitly episode-local observer view may expose the local
`GateEvaluationId ε`, the episode-local second component of `ε̂`, but that projection is not a persistent key
and may not be used to reconstruct the episode scope.

A `NO`, `UNKNOWN`, or abort record is not a crossing record.

## 3. Crossing record

For one Successful Gate Crossing `χ`, `Crossing(χ)` is the committed semantic
crossing fact. `BoundaryCrossingRecord(χ)` is the separately typed bounded
Structural Observation Artifact derived from that fact.

Its semantic record core contains the exact crossing identity and preserves the
same exact source-evaluation reference:

```text
BoundaryCrossingRecord(χ) = (
  GateCrossingId χ,
  GateEvaluationRef ε̂,
  GateKey,
  ObligationId,
  SnapshotId,
  VerdictRef,
  exact transfer-manifest reference,
  required atomic commit grounding,
  other bounded fields declared by the Gate schema
).
```

The `GateEvaluationRef ε̂` component of `BoundaryCrossingRecord(χ)` is
exactly the `GateEvaluationRef ε̂` component already carried by
`Crossing(χ)`. For a record governed by the producer rule §3.2, the
"required atomic commit grounding" coordinate is the **role-only**
`RecordPublicationRole` designation, not the full `(q,RoleKey)` event address.
Its exact committed publisher must be established separately.

The record's concrete observer-facing views may omit fields according to the
declared record-view schemas. Omission from a view does not erase the semantic
record's exact source designation.

### 3.1 Crossing-record role and content ownership

`GateCrossingRecord` is the `role_P` of a `BoundaryCrossingRecord(χ)`, a
crossing-record specialization of `BoundaryRecord` in [Observation Artifact](observation-artifact.md)
§3, and is disjoint from `GateAttestation`. This classification adds no new
coordinate to `Obs_P` and creates no additional record-publication role.

[Commit Contract Event Schema](commit-contract-event-schema.md) §5.1 is the **sole owner** of the
`RecordPublicationRole` sort, the injective formation
`StructuralRecordRoleKey(b,j)`, its Success-only event role, and the
publication identity `(q_b,StructuralRecordRoleKey(b,j))`. This section owns
**record-content obligations**, not that role-key constructor. The committed
record and the event publishing it are distinct objects.

### 3.2 GR-ROLE — general crossing-record grounding law

For any retained structural-record member `j` with
`role_P(GateRecordObsPlan_b(j)) = GateCrossingRecord`, the exact content
specification has the role-only grounding coordinate:

```text
grounding(core(o)) : RecordPublicationRole
grounding(core(o)) = StructuralRecordRoleKey(b,j).          (GR-ROLE)
```

On Atomic Success, the uniquely designated Commit Contract Event Schema §5.1 record-publication role
publishes `o` with this value. On noncommit no such record is published. The
value is a **structural role designation**, not the committed event's full
identity, an `ObservationId`, an assertion of `Publishes(e,o)`, a precommit
read, or evidence that Success occurred. The actual event identity is
`(q_b,StructuralRecordRoleKey(b,j))`; the two must not be conflated.

GR-ROLE applies to *all* committed crossing records covered by this producer
law, including records whose schema declares additional fields. It does not
fix those other fields, modify the attestation subfamily, or retroactively
reinterpret older source histories using a different grounding representation.

A faithful historical producer must satisfy this source law independently;
merely finding the corresponding role spelling inside a record does not
establish that a selected event actually published the record.

### 3.3 CRSpec — exact first-scope crossing-record core

Define the narrow **first-scope core class** of a member `j` by the conjunction:

```text
W1Scope(b)                            (Commit Contract Event Schema §3.3)
j ∈ StructuralRecordPlan_b \ GateAttestationPlanSet_b
role_P(GateRecordObsPlan_b(j)) = GateCrossingRecord
the declared side-record schema admits exactly the eight semantic core fields
below, with no additional semantic core field.
```

For such a member, the admitted transaction and retained YES evaluation form
one immutable **K-owned specification**:

```text
CRSpec_b(j) = (
  GateCrossingId      := χ^plan,
  GateEvaluationRef   := exact accepted ε̂,
  GateKey             := GateKey(g),
  ObligationId        := ObligationId(g),
  SnapshotId          := SnapshotId_ε,
  VerdictRef          := VerdictRef_ε,
  TransferManifestRef := ManifestOf(χ^plan),
  grounding           := StructuralRecordRoleKey(b,j)
).
```

Each of the eight positions is typed by the positive Gate side-record schema;
the record-schema owner must admit the exact `GateEvaluationRef` (not merely a
local GateEvaluationId), the manifest designation sort, and
`RecordPublicationRole`. The `χ^plan` is the **existing supplied value** of the
retained crossing-name claim, not a fresh identity formed here. `SnapshotId_ε`
and `VerdictRef_ε` are fixed K evaluation provenance, not E publication
supplies. `RecordPlanRef(b,j)` is the exact member designation; two equal-view
siblings cannot be exchanged.

Define `σ_b` solely as *publication-status notation* on the already supplied
crossing value when and only when the Atomic group succeeds:

```text
σ_b(χ^plan) = χ
σ_b(ManifestOf(χ^plan)) = ManifestOf(χ)
σ_b(x) = x          for other already fixed fields.
```

It makes no runtime choice, substitution of source, value lookup, new
identity, or read of an already committed manifest. When noncommit occurs,
`σ_b(CRSpec_b(j))` has **no committed-record interpretation**.

**GR-CORE (first-scope publication).** If the complete Atomic group succeeds,
its Commit Contract Event Schema §5.1 role commits exactly one `Obs_P(o)` as prescribed by
`GateRecordObsPlan_b(j)` and with its *entire* eight-coordinate semantic core:

```text
core(o) = σ_b(CRSpec_b(j)).             (GR-CORE)
```

No ninth core field, another record member, a replacement verdict, a new
manifest identity or an E-time self-reference may be supplied. This equality
constrains immutable semantic content, **not** physical serialization or what
a visibility profile permits an observer to inspect. Outside this exact
first-scope class GR-CORE asserts no complete core constructor; GR-ROLE alone
constrains the grounding field where it applies.

### 3.4 Typed prospective manifest designation

`ManifestOf(χ^plan) : ManifestDesig` is an exact finite designation formed from
the supplied crossing value alone, within the transfer-manifest-reference
field class of [Gate Schema](gate-schema.md) §13. It is **not** `ManifestPlan_b`, the
committed `Manifest_χ` or its contents, and it allocates nothing. On successful
publication by `GXRoleKey(b)` it designates that crossing's *exact copied*
`Manifest_χ` ([Successful Gate Crossing](successful-gate-crossing.md) §§3, 6); on noncommit it has no
committed referent. Neither K nor E dereferences a future manifest to construct
this field. A record's citation of this designation adds no causal edge by
itself; [Semantic Execution Trace](semantic-execution-trace.md) supplies the actual generators.

### 3.5 Source, presentation and historical boundaries

The specification and role grounding neither introduce a Base fact nor imply
source availability, recipient delivery, record import, authority, or
presentation. The mandatory same-step record/crossing association is enforced
by the independently owned publication template and Atomic outcome. PS-M
remains open for the manifest and delivery citations; bounded observer views
may hide record core positions under the declared record-view schema.

A historical import must establish the selected producer event and record
from authentic, accessible committed history and an explicit producer-law
premise (Frozen Episode Protocol §2.5, downstream); matching the grounding field alone
is insufficient. This section supplies no general old-schema migration,
attestation-grounding law, or unconditional existence proof.

## 4. Separate side views

One Gate schema may declare:

```text
RecordView⁻(g)
RecordView⁺(g)
```

for presenting and receiving sides.

The views may overlap without being equal.

A third-party or portable view requires a separately declared schema.

## 5. Boundedness

The record does not automatically contain:

```text
obligation body
hidden witness or proof
full presenting capability assignment
full receiving capability assignment
private resource content
private continuation structure
unlisted transfer-manifest payloads
internal topology of either side
```

## 6. Structural role

A boundary record states the represented Gate evaluation or crossing facts within
its assurance class.

It is not a capability and does not itself perform a transfer.

## 7. Failure records

A schema may produce a bounded non-success record. Such a record must not contain
fields that would have existed only after successful payload commitment, such as
a semantic GateCrossingId.

---

**Declared prerequisites**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Episode Scope](episode-scope.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Schema](gate-schema.md) · [Structural Observation](structural-observation.md) · [Successful Gate Crossing](successful-gate-crossing.md)

**Used as a prerequisite by**

[Asymmetric Boundary Observability](asymmetric-boundary-observability.md) · [Atomic Boundary Semantic Contract](atomic-boundary-semantic-contract.md) · [Boundary View Boundedness](boundary-view-boundedness.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Gate Attestation](gate-attestation.md) · [Typed Attestation Requirement](typed-attestation-requirement.md) · [Within-Episode Attestation Independence](within-episode-attestation-independence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
