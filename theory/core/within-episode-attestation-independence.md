[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Within-Episode Attestation Independence

## Statement

For one current ETC admission/execution episode, no Gate evaluation prepared in that episode can rely on a Gate Attestation produced by a crossing of that same episode.

Equivalently, if `χ₁ ≺ χ₂` in the exact-artifact relation of [Typed Attestation Requirement](typed-attestation-requirement.md), the crossing that produced the witnessing relied-upon artifact cannot belong to the same current episode as `χ₂`.

## Proof

> **Proof**
> The complete admission frame, including `Artifacts_F`, is fixed before Layer K begins. Each accepted Gate evaluation fixes its exact `EvidenceUseMap_ε̂` and therefore every attestation referent it relies upon.
>
> Layer K produces no committed crossing and no Gate Attestation. Layer R likewise produces no committed Gate Attestation. A Gate Attestation from a current-episode crossing exists only after the atomic Layer E commit that publishes that crossing, its record, and the predeclared Observation artifact.
>
> Therefore no artifact produced by a crossing of the current episode was present in the fixed evidence snapshot from which a current-episode `AttBinding` could select it. Exact-artifact binding prevents a later registry or identifier lookup from changing the referent. Hence a same-episode attestation-dependency edge is impossible. □

## Consequence

Recursive attestation reliance must start from artifacts already supplied to the fixed episode through initial evidence, prior-episode carry, or another explicit historical import route. This theorem does not itself prove that every such route supplies the source-episode witness needed by staged groundedness; those routes are constrained by [Frozen Episode Protocol](frozen-episode-protocol.md), [Declared Episode Carry](declared-episode-carry.md), and [Declared Admission Evidence Support](declared-admission-evidence-support.md).

## Scope

The theorem depends on fixed-frame admission and exact artifact binding, not on global uniqueness of `ObservationId`, `AttestationId`, `EpisodeId`, or `GateEvaluationId` spellings.

---

**Declared prerequisites**

[Bounded Boundary Record](bounded-boundary-record.md) · [Episode Scope](episode-scope.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Layer R Realization Contract](layer-r-realization-contract.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Attestation Requirement](typed-attestation-requirement.md)

**Used as a prerequisite by**

[Staged Attestation Groundedness](staged-attestation-groundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
