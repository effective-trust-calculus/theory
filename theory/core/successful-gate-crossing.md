[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Successful Gate Crossing

## 1. Definition

A **Successful Gate Crossing** is one committed dynamic boundary event produced
when an accepted Gate evaluation's complete Boundary Transaction Envelope
commits.

Write:

```text
χ : GateCrossingId
```

for its semantic identity.

## 2. Identity publication

Let `χ^plan : GateCrossingId` be the prospective crossing name reserved by the admitted Boundary Transaction. If and only if the complete atomic transaction commits successfully, that exact reserved identity is published:

```text
χ = χ^plan.
```

Layer E does not choose a different crossing identity from scheduler state or another structurally determined fresh-name source. Abort or non-success publishes no `GateCrossingId`.

## 3. Committed crossing fact

The committed semantic crossing fact is:

```text
Crossing(χ) = (
  χ,
  BoundaryTxnPlanId b,
  GateKey(g),
  GateEvaluationRef ε̂,
  λ⁻(g),
  λ⁺(g),
  ObligationId(g),
  VerdictRef_ε,
  SnapshotId_ε,
  Manifest_χ,
  bounded provenance fields
).
```

Here:

```text
ε̂ = (EpisodeId η, local GateEvaluationId ε)
```

is exactly the scoped Gate-evaluation reference already carried by the admitted
Boundary Transaction. The `_ε` subscripts retain the existing episode-local
notation inside that fixed exact occurrence; they are not persistent lookup
keys.

**Bounded provenance fields (formation; S28/W1).** The
`bounded provenance fields` of `Crossing(χ)` are exactly the verdict
provenance class of the retained YES `VerdictResult` named by `VerdictRef_ε`
([Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) §6), within the family fixed by the
`provenance_policy` of `QuerySpec(g)` ([Gate Schema](gate-schema.md) §8). The value is copied
from that fixed result. It contains no witness, evidence content, payload or
full provenance graph. Layer E chooses none of it.

`Crossing(χ)` is the semantic fact published by successful atomic commitment.
It is distinct from the bounded Structural Observation Artifact
`BoundaryCrossingRecord(χ)` defined by [Bounded Boundary Record](bounded-boundary-record.md).

## 4. Preconditions

A crossing may commit only when:

```text
ε̂ designates the Accepted Gate Evaluation Occurrence retained by the admitted Boundary Transaction
the fixed verdict is YES
both local authority footprints remain valid and reserved
all transfer bindings satisfy Xfer(g)
all ownership, linearity, and conservation conditions hold
the complete Boundary Transaction Envelope commits atomically
```

## 5. Disc contribution

A successful crossing contributes exactly one:

```text
Disc(χ) = (
  χ,
  GateKey(g),
  λ⁻,
  λ⁺,
  Manifest_χ
)
```

It is not the static Gate schema, the YES verdict alone, a capability, a
projection artifact, or a resource-derivation incidence.

## 6. Manifest

`Manifest_χ` is the successfully committed binding of the transfer contract.

It records the transfer slots and typed carrier references needed for validation.
Private content remains governed by its own later visibility and disclosure
rules.

**Exact committed copy (M-COMMIT; S28/W1).** On Atomic
Success of the owning Boundary Transaction `b`, `Manifest_χ` is the exact
committed copy of the retained bound `ManifestPlan_b`
([Boundary Transaction Envelope](boundary-transaction-envelope.md) §4), entry for entry, up to the typed
renaming of corresponding admissions. Layer E selects, adds, removes or
rebinds no entry and reads no committed record to form it. The same value is
the manifest component of `Disc(χ)` (§5). On noncommit no `Manifest_χ` exists.
Exact retention of a reference value, such as a record plan-member reference,
grants no presentation of that field at either locus; presentation is decided
by the selected visibility profile.

## 7. Static Gate immutability

Success does not mutate the Gate schema into `Satisfied`, `Open`, or `Traversed`.

Dynamic history records that `χ` occurred through its GateKey.

## 8. Verdict limitation

The crossing proves at the Gate layer only that:

```text
the fixed bounded verdict was YES
the authority and transaction conditions succeeded
the declared boundary transaction committed
```

It does not by itself prove the underlying obligation true. That requires a
separate evaluator-soundness theorem.

## 9. Semantic crossing fact is not automatically observation

The record is a bounded structural semantic artifact.

Its existence does not make it globally visible, disclose its payload or witness,
or turn it into a classified projection.

## 10. Crossing history

For one GateKey, successful crossing identities form a causal or episode-relative
history:

```text
W_gate(g) = <χ1, χ2, ...>
```

Failed or non-committing evaluations are not members of this family.

## 11. No hidden payload effects

Every additional resource, authority, or projection effect committed with the
crossing remains separately represented and appears in its proper Primary Effect
Projection coordinate.

## 12. Exact source evaluation and planned attestations

The successful crossing retains the exact `GateEvaluationRef` carried by its admitted Boundary Transaction. Its `BoundaryCrossingRecord` therefore designates one exact source Gate Evaluation Occurrence without any bare-ID lookup.

The same atomic successful commit may also publish zero, one, or many predeclared Gate-attestation-role Observation Artifacts from `GateAttestationPlanSet_b`. Each such publication uses its plan's exact prospective `ObservationId`; failure publishes none of them.

---

**Declared prerequisites**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Episode Scope](episode-scope.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md) · [Gate Schema](gate-schema.md)

**Used as a prerequisite by**

[Boundary Transaction Realization](boundary-transaction-realization.md) · [Bounded Boundary Record](bounded-boundary-record.md) · [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Commit Contract Event Schema](commit-contract-event-schema.md) · [Declared Episode Carry](declared-episode-carry.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Gate Adequacy](gate-adequacy.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [No Cross-Episode Authority Laundering](no-cross-episode-authority-laundering.md) · [Primary Effect Projection](primary-effect-projection.md) · [Semantic Commit Step](semantic-commit-step.md) · [Semantic Executor State](semantic-executor-state.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md) · [Structural Observation](structural-observation.md) · [Typed Attestation Requirement](typed-attestation-requirement.md) · [Visibility Snapshot](visibility-snapshot.md) · [Within-Episode Attestation Independence](within-episode-attestation-independence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
