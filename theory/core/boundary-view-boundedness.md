[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Boundary View Boundedness

## 1. Statement

Let `P` be a lawful visibility interpretation and let crossing `χ` commit under
Gate instance `g`.

The presenting and receiving observable slices gain at most the exact semantic
content introduced by:

```text
View⁻_P(χ,g)
View⁺_P(χ,g)
```

through their declared Base or delivery rules, together with any additional
committed transfer presentations, Observation Artifacts, or Typed Deliveries
explicitly named by the transaction and application contracts.

The crossing alone does not make available:

```text
ObligationBody(g)
hidden witness material
full capability assignments
private resource contents
private continuation structure
unlisted manifest items
internal topology of either side
```

## 2. Proof

By [Asymmetric Boundary Observability](asymmetric-boundary-observability.md), immediate side availability is limited
to the profile-valid side views actually introduced by committed boundary-record
production or Typed Delivery.

[Gate Obligation Opacity](gate-obligation-opacity.md) excludes the obligation body absent an explicit
projection. [Witness Boundary Minimality](witness-boundary-minimality.md) excludes hidden witness material from
the Gate-facing record.

Any additional nonlocal view requires a finite availability witness. By
[Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md), that witness begins at an exact
Base source and proceeds through committed delivery commitments. By
[Typed Delivery](typed-delivery.md), delivery cannot amplify a source into a richer or unrelated
view.

The crossing record and declared manifest items do not name the excluded views,
and no undeclared item is compatible with them under the profile's default-deny
and typed-separation laws.

Therefore the side slices do not acquire those views from the crossing alone. □

## 3. Third parties

A third party receives no view of the crossing fact unless a bounded record, attestation, or
projection view is explicitly produced, committed, and delivered or made Base at
that locus.

Even then, the third party receives only the exact artifact or reduced view named
by the commitment.

## 4. Carrier movement

Transfer of a ResourceCarrier or CapabilityCarrier may change ownership,
possession, or authority according to the Boundary Transaction.

It does not reveal every view of that carrier.

Only views introduced by the selected carrier-presentation policy or a separate
Typed Delivery enter the destination observable slice.

---

**Declared prerequisites**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Asymmetric Boundary Observability](asymmetric-boundary-observability.md) · [Bounded Boundary Record](bounded-boundary-record.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Gate Obligation Opacity](gate-obligation-opacity.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

**Used as a prerequisite by**

[Boundary-Fact Verification Without Interior Disclosure](boundary-fact-verification-without-interior-disclosure.md) · [Staged Carry Disclosure Boundedness](staged-carry-disclosure-boundedness.md) · [Structural Separability](structural-separability.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
