[Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)

# Report → Gate → Archive

[Reading conventions](CONVENTIONS.md) · [Complete term index](../reference/TERMS.md)

## Can the receiving lab archive this result?

The sending lab wants to share a measurement while keeping its calibration log private. The receiving lab wants to archive that measurement only if it can establish that the instrument was calibrated at sampling time. The Gate governs crossing the boundary. Archiving requires its own admitted operation and capability at the destination.

Suppose the evaluator answers **YES**. Has the second lab received the measurement?

**No conclusion about receipt follows yet.** Imagine the transaction aborts after that answer and before commit. The attempted crossing transfers no payload and produces no successful crossing record. The evaluator’s answer and the transfer answer different questions.

### Follow the measurement

1. **What was checked?** Fix the obligation and query. “The instrument had a valid calibration at sampling time” differs from “The instrument has a valid calibration today.” Keep the instrument and time in the declared query context. See [Obligation Truth Layers](../theory/core/obligation-truth-layers.md) §§1–4.
2. **What does YES establish?** Positive witness soundness takes YES to witness validity. A soundness argument must then connect a valid witness to the truth of the obligation. A valid witness alone tells us nothing about whether the evaluator ran.
3. **What crossed?** Check authority on each side and the outcome of the transaction. Compare [Successful Gate Crossing](../theory/core/successful-gate-crossing.md) with [Gate Non-Success and Non-Commitment](../theory/core/gate-non-success-and-non-commitment.md). A refusal can leave a logical query to account for even though no measurement crossed.
4. **What can a later lab rely on?** Suppose a committed crossing produces a [Gate Attestation](../theory/core/gate-attestation.md). Identify its exact source record, the facts it covers and the intended use. The attestation can cover calibration without conveying the raw calibration log or conferring authority over the instrument.

### Keep both requirements

One candidate arrangement keeps the raw log at the sending lab. Its declared evaluator checks the relevant evidence. A successful crossing produces a scoped attestation. A committed typed delivery must make the required view available to the archive service before it relies on that evidence. The service uses its own capability to write the measurement.

Try removing one ingredient at a time.

| Change | What breaks? |
|---|---|
| The attestation names a different instrument. | The required fact is missing even if the artifact is valid. |
| The service is an eligible recipient but has no available view. | Eligibility alone gives it no usable evidence. |
| The service has the evidence but lacks the required capability. | The evidence cannot authorize the write. |

The attestation lets us ask for a narrower fact than the whole log. To establish confidentiality for an actual arrangement, also check its other disclosures and what the observer can infer. This sketch leaves those checks open.

### Why an earlier episode matters

Suppose the archive relies on the exact attestation produced earlier in a fixed protocol. Trace each reliance edge back to its source. If every edge leads to a strictly earlier position, the chain cannot circle back to the archive’s own decision. The truth of the starting evidence still needs justification.

[Staged Attestation Groundedness](../theory/core/staged-attestation-groundedness.md) §§6–8 adds positive witness soundness, the applicable obligation soundness route, exact typed reliance and preservation of sources within the protocol. Under those hypotheses the covered attestations are grounded relative to the initial artifacts. The result does not cover arbitrary chains across protocols.

This is an illustration of the judgments. A deployment would still need to justify how the calibration evidence represents the physical instrument.


### What if the archive fails?

Suppose the crossing and the archive operation belong to separate commit groups, with the archive later in causal order. If the crossing commits and the archive operation then declares failure, the earlier crossing is still part of committed history. Compare that case with an abort before the crossing commits. Both can leave the archive without a new entry. Only one has a successful crossing record.

[Try the experiments](../examples/README.md) · [Browse the glossary](CORE_CONCEPTS.md)

[Home](../README.md) · [Reading paths](../theory/core/README.md) · [Terms](../reference/TERMS.md) · [Sources](../reference/README.md)
