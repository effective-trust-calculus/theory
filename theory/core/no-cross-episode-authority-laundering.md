[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# No Cross-Episode Authority Laundering

## Statement

In a well-formed Frozen Episode Protocol, no capability or authority available in
episode `E_(i+1)` may arise solely because the host retained or reconstructed it
across the episode boundary.

Every such authority must be:

```text
a still-live same-locus token from committed state
an explicitly moved or derived token with valid provenance
a declared external boundary input
```

## Proof

> **Proof**
> [Declared Episode Carry](declared-episode-carry.md) admits only committed carriers and explicit
> authority/provenance treatment. [Linear Use Discipline](linear-use-discipline.md) prevents spent tokens
> from becoming Available again. [Authority Conservation](authority-conservation.md) forbids internally
> creating authority outside the presenting support. Cross-locus movement or
> derivation is represented by the corresponding successful boundary and
> authority effects. Therefore undeclared inter-episode retention cannot enlarge
> the next
> local capability context. □

---

**Declared prerequisites**

[Authority Conservation](authority-conservation.md) · [Declared Episode Carry](declared-episode-carry.md) · [Linear Use Discipline](linear-use-discipline.md) · [Local Capability Context](local-capability-context.md) · [Successful Gate Crossing](successful-gate-crossing.md)

**Used as a prerequisite by**

[Frozen-Episode Staged Protocol Soundness](frozen-episode-staged-protocol-soundness.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
