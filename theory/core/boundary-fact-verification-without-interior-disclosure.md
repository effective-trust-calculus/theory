[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Boundary-Fact Verification Without Interior Disclosure

## 1. Statement

Let valid Gate Attestation `a` be available at locus `λ`.

Then `λ` may establish exactly the attested boundary facts contained in:

```text
attested_facts(a)
```

within the artifact's scope and assurance class, without thereby obtaining:

```text
the full obligation body
the hidden witness or proof
the presenting capability assignment
the receiving capability assignment
private resource contents
private internal topology
opaque computation interiors
```

## 2. Proof

By [Gate Attestation](gate-attestation.md), the artifact payload is exactly its finite
`attested_facts` set together with bounded scope, provenance, and assurance
metadata. Availability of the artifact places that view in `obs_VS(λ)`.

[Boundary View Boundedness](boundary-view-boundedness.md) excludes the listed hidden boundary contents from
the source crossing views unless separately projected. [Gate Obligation Opacity](gate-obligation-opacity.md) excludes the obligation body, and [Witness Boundary Minimality](witness-boundary-minimality.md)
excludes hidden witness material. [Structural Separability](structural-separability.md) excludes undeclared
interior views of other domains.

Therefore the attested boundary facts are available while the excluded interiors
are not made available by the attestation alone. □

## 3. Scope of “verify”

Here **verify** means:

```text
establish the represented attestation-scoped conclusion
under the artifact's declared assurance class
```

This theorem does not prove:

```text
YES verdict implies obligation truth
the evaluator is sound
the opaque service was correct
the attestation remains valid after expiry or revocation
```

Those require later obligation, oracle, and assurance theory.

## 4. Chained attestations

A later obligation may accept one or more attestations as witness material.

That can support a bounded verification chain without revealing intermediate
witnesses or domain interiors. It still does not turn the attestation chain into
a capability chain or prove more than the declared assurance composition rule.

---

**Declared prerequisites**

[Boundary View Boundedness](boundary-view-boundedness.md) · [Gate Attestation](gate-attestation.md) · [Gate Obligation Opacity](gate-obligation-opacity.md) · [Observable Slice](observable-slice.md) · [Structural Separability](structural-separability.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
