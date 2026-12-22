[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Declared Episode Carry

## 1. Carry manifest

For consecutive episodes `E_i` and `E_(i+1)`, an **episode carry manifest** is a
finite family of typed items:

```text
CarryItem = (
  source semantic origin,
  optional concrete presentable carrier,
  exact source and destination semantic views where informational carry occurs,
  source locus,
  recipient locus,
  transfer or persistence mode,
  authority/provenance treatment,
  disclosure class name (DName, or the applicable no-disclosure case),
  assurance reference,
  disclosure treatment
).
```

A disclosure treatment selects the applicable existing presentation or delivery schema, a separately declared initial-source introduction under §3, or the existing explicit no-presentation outcome. `NoDisclosure` is not a fourth carrier ontology. An initial-source treatment is neither a presentation schema nor a delivery schema. It identifies the finite family of exact introduction declarations authorized for that member; it does not introduce an available view by itself. A source-side disclosure-class name is interpreted under the fixed profile by the applicable static disclosure-name interface; its interpreted value is derived, not a second freely assignable coordinate. It is not identified with the complete immutable Observation classification. Existing formed presentation/delivery treatments retain their meaning.

An exact member designation is a reference to one member of this finite manifest for this consecutive boundary; it need not be a new global identity. A treatment may cite such a member designation but may not require recursively embedding the complete item inside itself.

## 2. Committed source requirement

A carry item must derive from a committed result of `E_i` or from an explicitly
represented external boundary input. Planned, aborted, blocked, or failed
successful outputs cannot be carried as though they committed.

## 3. Same-locus persistence

A resource or capability remaining at the same locus enters the next committed
frame only through its ordinary lifecycle and authority rules.

A same-locus carried semantic view enters the next episode's initial Base family only through one
manifest-authorized initial Base source together with one fixed profile-valid visibility
declaration selecting that source. This pair belongs to the next episode's fixed
[Visibility Seed/declaration input](visibility-snapshot.md); host-process retention does
not create such a source or declaration. To attribute a Base introduction to a carry item, independently establish exact member-to-source/declaration correspondence and agreement with the item’s declared destination view meaning and recipient locus. A different independently authorized local Base is not an additional introduction attributable to this item.

### 3.1 Manifest-authorized initial source formation

For the declared consecutive boundary, an initial introduction description `α` determines the exact source and target episodes, manifest member designation, target seed role, source referent, destination view, recipient locus and Base introduction schema. Fields already determined by the item or role are checked by exact correspondence, not chosen a second time.

`A ⊢ IntroAuthEntitled(α)` denotes the proposition, relative to the explicitly represented authorization basis A of this boundary, that the complete exact introduction α is permitted. A includes the applicable authorization policy or contract and the inputs/evidence it requires; there is no second unrepresented authorization contract. Write `IntroAuthEntitled(α)` only when A is fixed and understood. Formation requires the explicitly represented basis and an independently justified instance of that proposition. The basis must be bound to this exact introduction and its declared context; a basis for a different role, subject or boundary does not suffice. The authorization mechanism and its justification are inputs: this definition does not mandate capability consumption, a certificate system, a privileged declarant, or any other specific mechanism. A may be an explicitly declared protocol-level trust policy that entitles the listed introductions in its stated scope. Internal consistency of α, source access, or mere manifest membership without such an independently specified basis does not establish entitlement. A and α are fixed at the consecutive boundary before admission of the target episode; neither entitlement nor source formation may depend on the target episode’s subsequent execution. The proposition grants no further authority, use, or presentation.

For the same-locus, single-member manifest-authorized initial source route referring to an actual committed Observation, the source formation procedure must receive authentic source history or independently adequate evidence of its exact committed publication, original episode, immutable typing and source origin (SEED-FAITH), and exact accessible source/readout and verification operands sufficient for that judgment (SEED-ACCESS). It must establish the applicable source production contract. These are source-supply/conformance conditions, not a universal authentication or retrieval algorithm. Independently verify the following:

- the consecutive boundary and exact declared manifest-member incidence;
- `IntroAuthEntitled(α)` for the exact introduction, and agreement of member, role, source, destination, and introduction schema;
- the exact committed source, its original producing episode, immutable source-native typing, and all applicable recipient, classification, provenance, scope, portability and assurance restrictions;
- that the source locus and recipient locus agree; for this selected artifact-view source route, the declared source view is semantically equivalent under the fixed profile to the actual immutable artifact view of the exact committed Observation, and the destination is no more informative than the declared source view;
- that the fixed initial-source description and the fixed declaration have the exact authorized introduction meaning.

For this route the formed source carries its own exact target role and `InitialFrame` source class, the committed referent and immutable typing, exactly one authorizing manifest member whose incidence was verified, and the declared initial origin of the role. Its original production origin is preserved separately. This is a source-formation judgment before visibility interpretation, not a history lookup or eligibility callback in the selected profile. Every supplied source of this route requires this formation; apparent field eligibility cannot authenticate it. The single-member restriction is the scope of this source constructor, not a universal uniqueness axiom for all possible introduction contracts. It does not imply at most one role per manifest item. Missing or inconsistent formation rejects the proposed source; an independently formed existing source remains subject to the fixed profile's eligibility and interpretation checks. No prior source availability is required for this independent initial introduction. No current capability or resource effect, new Observation publication, or effective delivery is inferred. This rule does not form a cross-locus initial-source introduction; §4 governs the separately declared cross-locus routes.

The selected rule supplies an interface for this same-locus, single-member, artifact-view committed-Observation route. A different source-view contract requires its own independently justified formation rule; artifact-view equivalence is a sufficient supported source form here, not a universal restriction on informational carry. Other source kinds, multiple-authorizer routes and other forms of introduction require their own independently justified source contracts; the interface does not imply that the selected producer-locus example or a particular authorization implementation is necessary for every future route.

## 4. Cross-locus carry

Cross-locus carrier movement requires an appropriate Successful Gate Crossing
and exact transfer-manifest membership.

Cross-locus informational availability additionally requires either:

```text
a destination carrier-presentation fact selected by a fixed next-episode Base
declaration as an initial Base source;
or
an effective DeliveryCommitment whose source view is available and whose
cross-domain support is Gate-factored.
```

To attribute either §4 route to an exact carry item, establish its correspondence to that item and its declared subject/carrier, source/destination view meanings and loci. For the presentation route, the actual destination presentation and fixed eligible Base declaration must select that exact carrier-presentation source, with the declared destination view at the recipient locus under the applicable `Presents_P` contract. For the delivery route, the actual committed delivery must realize that item's exact declared source and receiving views and loci, source and contract correspondence, and applicable committed support; effectiveness remains a separate source-availability judgment. A view/locus match alone does not establish attribution to a particular carry item. This is an exact correspondence requirement, not a prescribed evidence representation or a new presentation/delivery constructor. Other independently authorized local Base introductions, committed deliveries and subsequent computation are not thereby attributed to this item and need not be listed in its manifest.

For every informational carry item (including §3), the destination view may be equal to or less informative than its declared source view. The committed-Observation source-view formation rule of §3.1 applies only to its stated route; other routes retain their applicable existing source contracts. Declared inter-episode carry may not amplify it. The effective-delivery route independently requires its own available source view. This does not impose that availability prerequisite on the independently authorized same-locus initial-source route.

## 5. Capability carry

A capability token may persist, move, or be derived only through its declared
lifecycle and authority-provenance rules. A spent token is never revived by the
carry manifest.

Availability of a capability view is not possession of the token, and token
movement does not disclose every associated capability view.

## 6. No ambient inter-episode state

The next episode may not receive undeclared memory, hidden planner state,
runtime globals, private witness material, or opaque interior facts merely
because the host process retained them.

## 7. Observation source and Gate-attestation witness preservation

Every carried Observation retains its exact Observation identity, original producing episode and origin, immutable generic typing, original profile, complete classification and scope. A newly introduced source role has its own introduction identity/origin; it does not rebase the Observation's original production. Generic preservation grants neither authorization to carry nor any additional authority. The following Gate-attestation requirements are additional.

A carry item that carries a Gate-attestation-role Observation Artifact from concrete protocol episode `E_i` to a later episode also carries the exact same-protocol source-episode witness required by [Staged Attestation Groundedness](staged-attestation-groundedness.md).

Repeated carry preserves the original source episode of the attestation's exact source crossing. It does not rebase that witness to the most recent carrier episode.

Carry preserves the exact `ObservationId`, the Gate-attestation typed identity view, `source_record`, `Src`, immutable generic Observation fields including `episode_scope_P`, and the bounded reliance-provenance metadata. Carry grants no authority and widens neither generic Observation scope nor Gate-specific attestation scope.

---

**Declared prerequisites**

[Episode Scope](episode-scope.md) · [Local Capability Context](local-capability-context.md) · [Presentable Semantic Carrier](presentable-semantic-carrier.md) · [Semantic Execution Trace](semantic-execution-trace.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Delivery](typed-delivery.md) · [Visibility Snapshot](visibility-snapshot.md)

**Used as a prerequisite by**

[Frozen Episode Protocol](frozen-episode-protocol.md) · [No Cross-Episode Authority Laundering](no-cross-episode-authority-laundering.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md) · [Staged Carry Disclosure Boundedness](staged-carry-disclosure-boundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
