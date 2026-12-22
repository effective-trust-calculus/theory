[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Observable Slice

## 1. Evidence-bearing locus slice

For visibility interpretation `P`, Visibility Snapshot `VS`, and locus `λ`, the
**evidence-bearing observable slice** is:

```text
ObsEvidence_P,VS(λ)
  =
{ (v,w) |
  Avail_P,VS(v,λ)
  and w is one finite availability witness for (v,λ) }.
```

An implementation may store one witness, several witnesses, or enough
support to reconstruct one. Witness packaging is not part of extensional
observer knowledge.

## 2. Extensional locus slice

The primary representation-independent observable slice is:

```text
obs_P,VS(λ)
  =
{ [v]_≃P |
  Avail_P,VS(v,λ) }.
```

Thus the slice contains semantic view-equivalence classes rather than raw struct
representations.

When `P` is fixed, write:

```text
obs_VS(λ).
```

## 3. Typed contents

A slice may contain profile-supported views such as:

```text
local structural observations
classified projection observations
bounded boundary records
Gate attestations
explicit local resource or capability views
delivered declared facts or opaque handles
```

It contains exact views, not unrestricted access to their source objects.

## 4. Domain-indexed aggregation

For realized domain `D`, define only the locality-preserving aggregation:

```text
obs_VS(D)
  =
{ (λ,[v]_≃P) |
  λ is incident to an ordinary node of D
  and Avail_VS(v,λ) }.
```

The locus label is retained.

Do not infer:

```text
v available at one locus associated with D
  =>
v available at every locus or node of D.
```

## 5. Represented universe

`Views_P(VS)` is the finite represented view support defined by
[Visibility Snapshot](visibility-snapshot.md).

Only views actually named by the snapshot's committed carriage, Base,
observation, presentation, record, and delivery structures belong to this
universe.

The profile's entire abstract schema universe is not presumed represented in one
snapshot.

## 6. Private complement

Relative to the represented universe, the private complement at `λ` is:

```text
Priv_P,VS(λ)
  =
{ [v]_≃P |
  v ∈ Views_P(VS)
  and [v]_≃P ∉ obs_P,VS(λ) }.
```

This is an ETC-semantic non-availability statement. It is not a guarantee
against timing, electromagnetic leakage, malicious logs, traffic analysis, or
another physical side channel outside the model.

## 7. No authority or ownership closure

Membership in `obs_VS(λ)` does not imply authority, ownership, possession, or
admissibility.

Conversely, authority, ownership, or possession does not imply membership for
every possible view.

## 8. Snapshot dependence

Observable slices may grow or change as committed execution produces Base facts,
Observation Artifacts, and delivery commitments whose sources become available.

They are not fixed solely by static Pattern membership, realized-domain
connectivity, trace display policy, or implementation topology.

---

**Declared prerequisites**

[Gate Attestation](gate-attestation.md) · [Local View Availability](local-view-availability.md) · [Realized Domain](realized-domain.md) · [Visibility Snapshot](visibility-snapshot.md)

**Used as a prerequisite by**

[Boundary-Fact Verification Without Interior Disclosure](boundary-fact-verification-without-interior-disclosure.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Per-Locus Observable Slice Equivalence](per-locus-observable-slice-equivalence.md) · [Structural Separability](structural-separability.md) · [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
