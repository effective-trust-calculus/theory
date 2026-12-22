[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Resource Content Non-Disclosure

## 1. Statement

Let `P` be a lawful visibility interpretation that represents a content-bearing
view `v_content` of resource occurrence `ρ`.

Suppose, for locus `λ`:

```text
no view equivalent to v_content is Base-available at λ;

no produced Observation Artifact made Base-available at λ has an artifact or
payload view equivalent to v_content;

no finite chain of effective delivery commitments ends at λ with a receiving
view equivalent to v_content.
```

Then:

```text
[v_content]_≃P ∉ obs_P,VS(λ).
```

The conclusion remains true even when `λ` can observe views concerning:

```text
ResourceId(ρ)
revision metadata
lifecycle metadata
D_res ancestry involving ρ
an ActionOccurrence involving ρ
a Gate crossing that transferred another declared view
```

## 2. Proof

Assume `[v_content]_≃P` belongs to `obs_P,VS(λ)`.

Then some `v ≃_P v_content` satisfies:

```text
Avail_P,VS(v,λ).
```

By [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md), this availability has one finite
witness beginning at a Base fact and followed by zero or more effective delivery
commitments.

The hypotheses exclude a Base conclusion equivalent to `v_content` at `λ` and
exclude a produced local Observation Artifact with that view.

Every delivery transform is non-amplifying by [Typed Delivery](typed-delivery.md). Identity,
lifecycle, lineage, provenance, and boundary-record views are incomparable with
resource-content views by the typed-separation law in
[Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md) unless an explicit profile rule says
otherwise. No such producing or delivery chain is present by hypothesis.

Therefore no finite visibility witness can end in a view equivalent to
`v_content` at `λ`, contradiction. □

## 3. Derivation is not content carriage

```text
i --τ-->_D o
```

states semantic ancestry. It does not state that an observer can inspect either
endpoint's private content.

A lineage or derivation view and a resource-content view remain distinct typed
families unless the selected profile explicitly declares a lawful observation
production connecting them.

## 4. Delivery cannot synthesize content

Delivery may preserve or reduce an already available content-bearing view.

It cannot turn identity, metadata, lineage, or crossing information into a richer
content view.

A new content projection requires a separately committed projection or
observation-production effect.

## 5. Ownership and authority

Ownership, possession, or authority may permit an ActionSpec to use a resource
under its declared contract.

Those relations do not insert every content view into an observable slice. The
profile must provide an exact local presentation or observation rule.

## 6. Boundary transfer

A Boundary Transaction may intentionally transfer a ResourceCarrier or commit a
content-view delivery.

This theorem permits those cases when the exact carrier presentation or content
view and recipient are declared and committed.

It forbids inference from the mere existence of a crossing or transferred
identity.

---

**Declared prerequisites**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Classified Projection Observation](classified-projection-observation.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md) · [Typed Delivery](typed-delivery.md)

**Used as a prerequisite by**

[Structural Separability](structural-separability.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
