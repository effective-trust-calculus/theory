[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Frozen-Episode Staged Protocol Soundness

## Statement

A finite Frozen Episode Protocol is sound when every episode and carry manifest
satisfies the current well-formedness, execution-closure, topology, authority,
and disclosure requirements. The invariant concerns actual completed episode prefixes and their formed next boundaries. No existence of a next complete frame or terminating run follows solely from this theorem.

Define the inter-episode invariant `Inv(j)` after episode `j`:

```text
every live resource occurrence has one owner locus and lawful lifecycle history;
every live capability has one owner, represented provenance, and no spent-token revival;
every concrete presentable carrier carried across an episode boundary corresponds to its exact source and declared carry-manifest entry; a target-formed historical reference or preparation-bound interface is not persistence or movement of a concrete presentable carrier;
no carried evidence or value grants authority absent a carried capability rule;
every successful boundary movement has its crossing and exact manifest;
next-episode initial Base and carry-attributable availability contain only the exact authorized carried destination views and local Base views, with any further committed local computation/delivery consequences governed by their own contracts;
episode j's frozen Pattern and realized graph are not retroactively changed;
the next complete frame is derived only from the next episode's declared Pattern, the previous committed state, the declared carry manifest, explicit represented external inputs, fixed policy and verdict snapshots, and the protocol's one fixed visibility-profile binding.
```

## Proof

> **Proof**
> Base episode well-formedness establishes `Inv(0)`. Assume `Inv(j)` and an actual next completed episode satisfying the stated premises. Fold Canonicity, Realization Soundness/Uniqueness, and Execution Confluence supply the applicable admission/realization and committed-result correspondence for that episode. These results do not supply a missing execution or next-frame construction. No Cross-Episode Authority Laundering
> preserves capability provenance, ownership, and no-revival. The carry
> manifest and lifecycle rules preserve resource identity and exact carried
> concrete-carrier incidence. In the historical structural-import route, Frozen Episode Protocol §2.5 and its exact import rules establish the target-formed reference; it is not an additional carried concrete carrier. Source formation under Declared Episode Carry §3.1 preserves immutable source identity and consumes the independently supplied introduction entitlement. The separate carrier-presentation Base and effective-delivery routes of §4 use their own contracts. Cross-Episode
> Structural-Freeze Discipline freezes the completed episode and constrains the next
> Pattern. Staged Carry Disclosure Boundedness supplies the route-specific carry and initial-Base confinement clause; effective deliveries independently satisfy their source-availability premises. Later local computation and its derived views remain subject to their own contracts.
> Per-episode [Frozen Episode Protocol](frozen-episode-protocol.md) §2 well-formedness supplies the complete
> source closure for the next frame: the next declared Pattern, previous committed
> state, declared carry manifest, explicit represented external inputs, the
> fixed policy and verdict snapshots, and the protocol's one visibility-profile
> binding. These facts establish every line of
> `Inv(j+1)`. Finite induction proves the result for the complete protocol. □

## What is not proved

The theorem does not certify planner correctness, semantic quality of generated
Patterns, opaque interiors, oracle soundness, obligation truth, or unbounded
protocol termination.

---

**Declared prerequisites**

[Canonical Realization Uniqueness](canonical-realization-uniqueness.md) · [Cross-Episode Structural-Freeze Discipline](cross-episode-structural-freeze-discipline.md) · [Execution Confluence](execution-confluence.md) · [Fold Canonicity](fold-canonicity.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [No Cross-Episode Authority Laundering](no-cross-episode-authority-laundering.md) · [Realization Soundness](realization-soundness.md) · [Staged Carry Disclosure Boundedness](staged-carry-disclosure-boundedness.md)

**Used as a prerequisite by**

[Staged Attestation Groundedness](staged-attestation-groundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
