[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Witness Boundary Minimality

## 1. Universal statement

For every visibility interpretation `P` claiming ETC lawfulness, the Gate-facing semantic
interface may inspect, branch on, retain, produce, and publish only the fields
declared by [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) and the selected lawful schemas.

Hidden witness material includes any undeclared:

```text
proof transcript;
credential chain;
cryptographic secret;
private evidence;
capability assignment;
oracle implementation state;
opaque service interior;
rich semantic justification.
```

Such material is not part of any Gate-facing view merely because it influenced
the evaluator.

## 2. Minimal verdict interface

The bounded result has the fields of Bounded Gate Verdict Interface §6, including the reason class and deployment snapshot only where declared. Assurance is not an additional verdict field.

A `YES` verdict does not carry the witness that produced it. Availability of the
verdict view does not imply availability of a proof, credential, evidence, or
private-evaluator view.

The concrete verdict and reference view schemas may vary across lawful profiles.
The separation from hidden witness material may not.

## 3. Recording boundary

Gate evaluation records, crossing records, and attestations may cite an opaque
`VerdictRef`, exact bounded source identity, or declared assurance class.

They may not copy hidden witness content into structural records or rely on a
view-family comparison that identifies a verdict, record, or attestation with
its witness interior.

## 4. Intentional disclosure

A system may intentionally expose witness or proof material only through a
separate declared production contract. That contract must fix:

```text
source;
payload view;
classification;
authority requirement;
recipient scope;
episode scope;
and boundary transfer role where applicable.
```

The resulting bounded Observation Artifact is distinct from the Gate verdict.
Later availability at another locus requires ordinary Typed Delivery and cannot
amplify the produced view.

The Gate verdict interface itself is not Observe.

## 5. Truth and soundness

Witness minimality does not prove that a positive verdict is true, sound, or
adequately justified.

It bounds what ETC receives and exposes at the interface. Obligation and
evaluator soundness require their own premises.

## 6. Implementation scope

An implementation may internally process rich witness material. To conform to
this axiom, that material must not affect ETC-semantic state, trace, Base facts,
DeliveryCommitments, records, or attestations except through declared bounded
fields and separately admitted disclosures.

---

**Declared prerequisites**

[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Classified Projection Observation](classified-projection-observation.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Asymmetric Boundary Observability](asymmetric-boundary-observability.md) · [Boundary View Boundedness](boundary-view-boundedness.md) · [Boundary-Fact Verification Without Interior Disclosure](boundary-fact-verification-without-interior-disclosure.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Obligation Evaluator](obligation-evaluator.md) · [Outbound Gate Query View Boundedness](outbound-gate-query-view-boundedness.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Staged Carry Disclosure Boundedness](staged-carry-disclosure-boundedness.md) · [Verdict Interface Necessity](verdict-interface-necessity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
