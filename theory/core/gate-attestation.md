[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Gate Attestation

## 1. Definition

A **Gate Attestation** is a distinguished portable bounded [Observation Artifact](observation-artifact.md) produced by one successful committed Gate crossing from one exact committed `BoundaryCrossingRecord`.

For Gate-attestation-role artifact `a`:

```text
AttestationId(a) := GateAttestationIdView(ObservationId(a)).
```

The Gate-specific semantic fields are:

```text
source_record(a)
attested_facts(a)
scope(a)
assurance_class(a)
validity_window(a)
portability_policy(a)
reliance_provenance(a)
```

`AttestationId` is not independently allocated.

The **attestation validity window** is the bounded applicability parameter `validity_window(a)` fixed for the artifact under its admitted production specification. Its type and interpretation must be specified wherever a comparison or use depends on them. The field alone supplies no clock, interval order, acceptance decision or proof of non-revocation. It is distinct from the scope of the claim, portability eligibility and capability lifetime.

## 2. Crossing-only source and source anchor

`source_record(a)` is exactly one committed `BoundaryCrossingRecord` produced by the same atomic successful Boundary Transaction that produces `a`.

Define the **attestation source anchor**:

```text
Src(a) = (
  source_record(a),
  GateCrossingId(source_record(a)),
  GateEvaluationRef(source_record(a)),
  GateKey(source_record(a)),
  ObligationId(source_record(a)),
  TransferManifestRef(source_record(a)),
  VerdictRef(source_record(a)),
  SnapshotId(source_record(a))
).
```

Every component is a projection of one exact source record or its owned committed history. `Src(a)` is total and functional for every Gate Attestation.

A `BoundaryEvaluationRecord` cannot source a Gate Attestation.

## 3. Source provenance and reliance provenance

**Source provenance** is the historical provenance determined by `Src(a)` and the exact successful crossing history. It is not independently authored and cannot be rebound to an unrelated record, verdict, log, or crossing.

`reliance_provenance(a)` is separate bounded immutable policy-facing metadata fixed by the admitted Gate-attestation production schema's functional `RelianceProvenanceRule`. It may identify an issuer/verifier/trust/assurance class that a later declared acceptance policy is allowed to inspect.

`reliance_provenance(a)` is not authority and is not a second historical source. Current Theory imposes no universal equality or derivability relation between it and source provenance beyond the local consistency rules of the selected production schema.

## 4. Observation origin and scopes

For a Gate Attestation:

```text
origin(a) = GateCrossingId(source_record(a)).
```

The generic immutable Observation coordinate `episode_scope_P(a)` governs carrier-level historical/cross-episode reuse permitted by the selected Observation schema/profile.

The Gate-specific `scope(a)` governs the attestation's claim/audience/applicability conditions. Later use requires both the generic Observation reuse scope and the attestation-slot scope predicate. Neither scope widens the other.

## 5. Semantic source resolution is not disclosure

The semantic account resolves:

```text
source_record(a)
  -> GateEvaluationRef(source_record(a))
  -> exact source Gate Evaluation Occurrence
  -> declared source QueryInput.
```

No bare `GateEvaluationId`, `ObservationId`, or `AttestationId` lookup is used.

Exact source designation is not source-context visibility. A recipient does not thereby receive the source QueryInput, obligation body, private witness, capability assignments, hidden topology, or evaluator state.

## 6. Attested facts

`attested_facts(a)` is the exact bounded fact family permitted by the producing `AttestationProductionSchema` and the committed source record. It may include declared facts such as the committed crossing identity, positioned Gate, bounded verdict/result classification, transfer-manifest facts, or other schema-authorized boundary facts.

The artifact attests no additional hidden source fact merely because that fact is semantically associated with the source history.

## 7. Evidence, not authority

A Gate Attestation may satisfy a later declared evidence predicate or attestation-use slot. It never creates or transfers capability authority merely by existing, being carried, being available, or being accepted as evidence.

## 8. Portability and delivery

`portability_policy(a)` and the generic Observation classification describe bounded portability/recipient eligibility. They do not authorize a Gate `Deliver` slot, create a `GateDeliveryPlan`, commit a delivery, or make the artifact locally available.

Gate delivery remains exclusively governed by the planned Gate delivery route:

```text
Xfer Deliver slot
  -> exact GateDeliveryPlanSet_b member
  -> realized prospective support
  -> committed support
  -> DeliveryCommitment
  -> effective delivery
  -> availability.
```

## 9. Production cardinality

For one successful crossing `χ`, define the finite family:

```text
ProducedGateAttestations(χ)
  := { a | a is a GateAttestation and source_record(a) is the crossing record of χ }.
```

The family may be empty, singleton, or contain several distinct artifacts produced by distinct admitted Gate-attestation structural-record plans.

## 10. Immutability and non-laundering

Faithful carry or representation transport preserves the underlying Observation identity, exact source record/`Src`, source provenance, reliance provenance, attested facts, scopes, assurance, validity, and portability fields under the declared typed correspondence.

No later layer may preserve the public-looking artifact while rebinding its historical source or its independently produced reliance-provenance metadata.

---

**Declared prerequisites**

[Authority Conservation](authority-conservation.md) · [Bounded Boundary Record](bounded-boundary-record.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Episode Scope](episode-scope.md) · [Observation Artifact](observation-artifact.md)

**Used as a prerequisite by**

[Asymmetric Boundary Observability](asymmetric-boundary-observability.md) · [Boundary-Fact Verification Without Interior Disclosure](boundary-fact-verification-without-interior-disclosure.md) · [Obligation Truth Layers](obligation-truth-layers.md) · [Observable Slice](observable-slice.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md) · [Typed Attestation Requirement](typed-attestation-requirement.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
