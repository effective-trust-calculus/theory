[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Structural Separability

## 1. Statement

Fix lawful visibility interpretation `P` and visibility snapshot `VS`. Let `D1`
and `D2` be distinct realized domains, and let `v : View_P` be a semantic view
sourced from internal structure of `D1`.

Let `lambda_2` be a locus associated with `D2`. Suppose:

```text
v is not Base-available at lambda_2;
no committed Observation Artifact or external introduction produces a
  compatible view as Base at lambda_2;
no finite effective DeliveryCommitment chain carries a compatible view into
  lambda_2;
every cross-domain support path must factor through a Successful Gate Crossing.
```

Then:

```text
not Avail_P,VS(v,lambda_2).
```

In particular, a crossing between the domains reveals only its declared bounded
side views and payload items, not the remaining private interior of `D1`.

## 2. Proof

> **Proof**
> By [Gate-Cut Separation](gate-cut-separation.md), no `F_int` path connects distinct realized
> domains. This is not a claim of causal independence: a non-carrying
> `ControlDependency` may relate them in `F_dep`.
>
> By [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md), every non-Base availability
> judgment has a finite witness consisting of effective uses of committed
> DeliveryCommitments. Every cross-domain segment of such a witness contains a
> Successful Gate Crossing and exact committed carrier support.
>
> The hypotheses exclude a Base introduction, separately produced compatible
> view, or effective Gate-factored delivery into `lambda_2`.
> [Boundary View Boundedness](boundary-view-boundedness.md) prevents the mere crossing record from expanding
> into arbitrary internal views. [Ordinary Effect Visibility Locality](ordinary-effect-visibility-locality.md) prevents
> local structural observations from becoming domain-global absent explicit Base
> or delivery rules. [Resource Content Non-Disclosure](resource-content-non-disclosure.md) prevents identity,
> lifecycle, ancestry, or boundary metadata from being transformed by delivery
> into resource-content views.
>
> Therefore no finite availability witness reaches `lambda_2`. □

## 3. What may cross

The theorem permits explicit bounded structural disclosures, including:

```text
classified projections;
bounded boundary records;
Gate attestations;
opaque handles;
declared external facts;
profile-valid redactions of already available views;
```

when represented by a valid committed production or Base rule and, where
cross-locus, an effective Gate-factored DeliveryCommitment.

## 4. No physical-side-channel claim

The theorem concerns ETC-semantic views represented by the selected profile. It
does not prove that an implementation leaks no information through:

```text
wall-clock timing;
packet size or traffic shape;
memory access patterns;
operating-system or application logs;
network metadata;
power or electromagnetic effects;
undeclared deployment diagnostics.
```

Such channels enter ETC comparison only when represented by an applicable
deployment observation policy. Evaluator-interaction channels are addressed by
Gate Query Interaction Semantics and [Query Observation Policy](query-observation-policy.md), not by this
theorem alone.

---

**Declared prerequisites**

[Boundary View Boundedness](boundary-view-boundedness.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Gate-Cut Separation](gate-cut-separation.md) · [Observable Slice](observable-slice.md) · [Ordinary Effect Visibility Locality](ordinary-effect-visibility-locality.md) · [Resource Content Non-Disclosure](resource-content-non-disclosure.md)

**Used as a prerequisite by**

[Boundary-Fact Verification Without Interior Disclosure](boundary-fact-verification-without-interior-disclosure.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
