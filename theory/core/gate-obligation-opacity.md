[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Gate Obligation Opacity

## 1. Universal statement

For every visibility interpretation `P` claiming ETC lawfulness and every Gate schema `g`,
distinguish:

```text
ObligationId(g):
  stable opaque reference;

ObligationBody(g):
  semantic content evaluated by the declared obligation mechanism.
```

The existence, structural visibility, or local availability of `GateKey(g)` or
`ObligationId(g)` does not imply availability of any body-bearing view of
`ObligationBody(g)`.

This is a universal ETC privacy requirement. The concrete schemas used to
represent an opaque reference or an authorized bounded body projection are
profile-relative.

## 2. Profile-relative obligation-view policy

For each Gate schema, the application selects a finite policy from the lawful
schema language of `P`:

```text
ObligationViewPolicy_P(g).
```

For observer locus `lambda`, that policy may authorize one or more exact bounded
views:

```text
ObligationView_P(g,lambda) : View_P.
```

The default unauthorized surface contains at most an opaque reference and any
separately declared public classification. Even that surface becomes locally
available only through a valid Base introduction or effective Typed Delivery.

## 3. Explicit disclosure requirement

A richer view of the obligation body requires a separately declared production
effect, such as a classified projection or bounded boundary record, fixing:

```text
source and payload schema;
authority requirement;
classification and assurance;
recipient scope;
episode scope;
and any required Gate transfer role.
```

Once produced, that bounded view may be delivered under ordinary non-amplifying
Typed Delivery rules.

Gate participation, verdict acceptance, transaction admission, or Successful
Gate Crossing alone is not the production effect.

## 4. Why this remains a root privacy commitment

The obligation body is static contract metadata. It may reveal:

```text
requested authority;
protected resource types;
expected evidence;
business or policy rules;
reachable continuation structure.
```

Dynamic carriage and delivery rules cannot determine which body views may exist
unless the theory first requires opacity and the selected profile supplies
bounded schemas satisfying it.

## 5. Non-effects

Opacity does not mean that the obligation is undefined, uncheckable, or hidden
from its declared evaluator.

It means ETC does not infer observer availability of body content from:

```text
structural reference;
Gate evaluation;
positive verdict;
Successful Gate Crossing;
attestation existence;
or shared implementation placement.
```

## 6. Scope

This axiom constrains ETC-semantic disclosure under every lawful profile.

It does not by itself prevent an incorrect deployment from leaking obligation
content through logs, timing, packet size, traffic shape, memory access, power,
or another unrepresented physical side channel. Such channels enter ETC
comparison only when represented by an applicable deployment observation policy.

---

**Declared prerequisites**

[Gate Schema](gate-schema.md) · [Locus](locus.md) · [Semantic View and Disclosure Class](semantic-view-and-disclosure-class.md)

**Used as a prerequisite by**

[Abstract Visibility Interpretation](abstract-visibility-interpretation.md) · [Asymmetric Boundary Observability](asymmetric-boundary-observability.md) · [Boundary View Boundedness](boundary-view-boundedness.md) · [Boundary-Fact Verification Without Interior Disclosure](boundary-fact-verification-without-interior-disclosure.md) · [Complete Admission Frame](complete-admission-frame.md) · [Obligation Truth Layers](obligation-truth-layers.md) · [Root Commitments Do Not Entail Ontology Closure](root-commitments-do-not-entail-ontology-closure.md) · [Staged Carry Disclosure Boundedness](staged-carry-disclosure-boundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
