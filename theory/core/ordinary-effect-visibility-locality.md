[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Ordinary Effect Visibility Locality

## 1. Statement

Let `P` be a lawful visibility interpretation. Let ordinary Action Occurrence `τ`
commit at locus `λτ`, and let `sτ` be a Structural Observation produced from that
commitment.

If one fixed visibility Base declaration selects the exact committed observation-production source for `sτ`, and the lawful profile interprets that source/declaration pair as `artifact_view_P(sτ)` at `λτ`, then:

```text
AvailObs_VS(sτ,λτ).
```

For any other locus `λ` not covered by an explicit Base-introduction rule:

```text
AvailObs_VS(sτ,λ)
```

requires a finite chain of committed Typed Delivery commitments ending at `λ`.

## 2. Proof

By [Structural Observation](structural-observation.md), successful commitment may produce `sτ` only under
a declared bounded structural-record schema.

If the fixed declaration/source pair yields a producer-local source-indexed Base fact, the Base rule in [Local View Availability](local-view-availability.md) yields availability at `λτ`. The observation schema supplies the artifact/view semantics and policy constraints; it does not independently publish the Base fact.

For another locus `λ` not covered by Base, the least availability relation has no
applicable Base rule. By [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md), every
positive availability conclusion must therefore have a finite delivery witness.
Hence explicit committed delivery is required. □

## 3. Why producer visibility is conditional

A structural record schema need not make the observation initially available
at the producer. Under the parametric interface, a lawful schema may instead produce a
sealed artifact whose first local availability occurs only through a later Base
introduction or atomic delivery.

Accordingly, the theorem established here is the conditional
statement above. ETC does not universally require producer-local visibility of
every produced Observation Artifact.

## 4. Production qualification

Production alone does not require producer-local availability in every lawful
profile.

A profile may deliberately create an artifact whose initial interface is sealed
or whose first availability occurs through a later atomic delivery. The theorem is conditional on one fixed Base declaration selecting the exact
committed observation-production source and satisfying the selected schema and
profile constraints. The observation schema supplies the introduction meaning;
it does not itself publish or own the Base fact.

## 5. Realization footprint

The complete realization footprint of `τ` may be inspectable by an executor,
verifier, or implementation diagnostic under separate interfaces.

That representation-level access does not place every footprint fact into every
semantic observer's observable slice.

## 6. Explicit projection

An Observe operation may create a Classified Projection Observation about `τ`
and make that artifact available under its own schema.

That is a new primary projection effect, not automatic spreading of `sτ` or the
Action occurrence's private state.

---

**Declared prerequisites**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Action Occurrence Realization](action-occurrence-realization.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Local View Availability](local-view-availability.md) · [Structural Observation](structural-observation.md)

**Used as a prerequisite by**

[Structural Separability](structural-separability.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
