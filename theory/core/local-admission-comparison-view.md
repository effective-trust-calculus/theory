[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Local Admission Comparison View

## 1. Purpose

Operational token comparison needs one fully explicit local index fixing state,
locus, policy, structural interpretation, slot family, and any transaction-local
facts that may be relevant to later validation. Canonical lifting may derive this
index from its complete frame and staged ledger, but those higher-level
structures are not prerequisites of the definition.

The view distinguishes:

```text
fresh authority selection
  from
retained-reservation validation.
```

A Reserved token represented in the transaction view is not thereby eligible
for a new requirement match.

## 2. Definition

A **local admission comparison view** is:

```text
A = (
  Sigma_A,
  lambda_A,
  episode_A,
  policy_interpretation_A,
  B_A,
  declared_slot_family_A,
  operational_predicate_interpretation_A,
  transaction_view_A,
  canonical_orders_A
).
```

It contains:

```text
one local committed or transaction-local semantic-state presentation;
the ordinary local Available capability family at lambda_A;
represented reservation facts relevant to already retained staged authority;
one fixed episode and policy interpretation;
one fixed structural authority comparison frame B_A;
the declared requirement-slot family for the candidate;
the permitted operational predicate language;
canonical slot and token orders.
```

### 2.1 Available capability family

The view fixes one exact finite Available capability family:

```text
Gamma_A^avail
  :=
Gamma_{lambda_A}(Sigma_A).
```

This is the fresh-match capability family of the view.

`transaction_view_A` does **not** enlarge `Gamma_A^avail`. In particular, a
token whose use state is `Reserved` is not a member of the fresh-match family,
even when that reservation belongs to the same retained transaction or staged
origin.

A Reserved token may be inspected later only by a separate retained-match
validation judgment over an already selected footprint. That judgment may use
`transaction_view_A` to establish exact reservation continuity; it does not
perform a new match or substitute another token.

Thus:

```text
represented staged reservation
  !=
fresh local availability.
```

## 3. Structural frame alignment

`B_A` is total, structurally valid, and fixed by the view. Every atom used by
the candidate is well formed—upward-closed under `⪯env[B_A]`—in the sense of
[Linear Demand Profile](linear-demand-profile.md). The frame satisfies:

```text
lambda_{B_A}  = lambda_A;
episode_{B_A} = episode_A;
policy_snapshot_{B_A} is the structural projection of
  policy_interpretation_A, including the represented-data valuation and defaults;
anchor_input_A is the declared anchor-input projection of represented view data;
comparison_anchor_{B_A} is resolved by the anchor-resolution rule fixed by
  policy_interpretation_A from anchor_input_A;
Sig_{B_A} and AtomLang_{B_A} are fixed by the same policy interpretation.
```

The candidate supplies the particular structural demand atoms and operational
restriction terms in its declared slots. It does not author `Sig_{B_A}`,
`AtomLang_{B_A}`, the authority preorder, represented-data valuation/defaults,
or the interpretation of those restriction terms.

The anchor-input projection is fixed by the policy interpretation and is
**requirement-profile neutral**. It may use represented state, locus, episode,
policy-owned anchor context, and any separately declared future `AnchorRef`, but
it may not inspect:

```text
declared_slot_family_A;
Use / Req declarations;
structural demand atoms or operational restriction terms;
role-to-slot assignment;
a selected match or reservation chosen by satisfying those requirements;
the current local capability-token population as authority supply;
availability, ownership, or liveness facts whose only semantic role is to
  describe that surrounding capability supply;
staged capability reservations or retained-reservation permissions;
predicates reconstructed solely from those forbidden supply coordinates.
```

Consequently, if two well-formed views are identical except for
`declared_slot_family_A`, then their `anchor_input`, effective comparison anchor,
`B_A`, and every other policy-owned interpretation field are identical. This
slot-family-neutrality law is what permits a candidate requirement family and a
deployer requirement profile to be compared under one fixed yardstick.

The current ActionSpec and Gate schema cores contain no comparison-anchor field.
Therefore no current candidate supplies a raw admission anchor. A future
candidate anchor reference is lawful only if it is an explicit represented
contract field and `policy_interpretation_A` resolves it through its fixed
anchor policy. A candidate-provided reference never redefines the yardstick.

Every structural demand slot in `declared_slot_family_A` is interpreted under
this same `B_A`, and every atom appearing in such a slot belongs to
`AtomLang_{B_A}`. No theorem may silently replace it with another frame.

An operational admission view need not expose the entire canonical conservation
probe basis. If the same `B_A` is also used as a governing conservation frame or
as a complete structural comparison frame, it must additionally satisfy the
probe-completeness requirement of [Authority Comparison Frame](authority-comparison-frame.md).



**S29 structural anchor confinement.** The anchor input may use the represented committed-local state, locus, episode and policy-owned anchor context already permitted by §3, including the permitted represented-data valuation/defaults; it may not read `Ovl_g`, a relocated resource's provisional receiving role, a sibling transfer slot, or staged/retained reservations. The anchor remains requirement-profile neutral and does not read the Action's declared demand/slot family, selected match, or forbidden capability-supply coordinates. These are requirements on the **supported policy-interpretation domain**, not a theorem for all conceivable future policies. Within that domain, `B_A` is total and structurally valid for **every well-formed contained-Action view**, regardless of its eventual admission result.
## 4. Records projection

For any finite presented token family:

```text
Delta subseteq Gamma_A^avail,
```

define:

```text
records_A(Delta)
```

as the indexed family obtained by forgetting current owner, liveness,
availability, and reservation state while retaining the underlying token records
and family multiplicity.

This is a comparison projection. It does not make an unavailable token usable
and does not enlarge `Gamma_A^avail`.

## 5. Transaction view

`transaction_view_A` records transaction-local and staged facts represented at
the comparison point. Capability reservations carried there are **validation
facts about already selected authority**, not fresh capability supply.

In particular:

```text
a Reserved token never enters Gamma_A^avail;
transaction_view_A never authorizes a second aggregate match over that token;
reservation identity may be consulted only when validating the exact retained
  match that induced the reservation.
```

Inside an accepted Gate probe, `transaction_view_A` additionally supplies the
staged **same-transaction permission and scope** under which this candidate may
use a lawful transaction-local resource or boundary binding. It does not carry
that binding. The carrier is `Sigma_A`, which section 2 defines as one local
committed **or transaction-local** semantic-state presentation, projected in the Gate case from
the transaction-local frame of [Complete Admission Frame](complete-admission-frame.md). This split is
required by [Ordinary Resource Locality](ordinary-resource-locality.md) section 2.2 and used by the proof of
[Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md):

```text
carrier of a transaction-local receiving binding   Sigma_A
same-transaction permission/scope for its use      transaction_view_A
capability-reservation validation facts            transaction_view_A
```

No non-capability binding turns a Reserved capability into fresh authority, and
no permission/scope fact carried here is itself a resource or capability.

## 6. Operational predicate interpretation

The view owns the fixed denotation of the operational-restriction **language**.
For any well-typed declared restriction term `t`, tested token `κ`, and the
term's declared resolved non-supply argument tuple `ξ`, write:

```text
OpRestrictTrue_A(κ,t;ξ).
```

This is a language-interpretation primitive of the view; it does not quantify
over a `Linear Requirement Profile` or import that definition as a premise. A
downstream requirement slot supplies its own finite `Restrictions_q` family and
aggregates these term judgments.

Operational-term evaluation is **token-local**. Its denotation may inspect:

```text
the tested token κ and its admission-visible token record;
κ's own represented owner/use/reservation facts when the restriction language
  explicitly asks about them;
the declared resolved non-supply arguments ξ;
the non-capability represented context lawfully available to the candidate;
the fixed policy-owned operational-predicate interpretation.
```

It may not inspect:

```text
the identities, count, order, envelopes, availability, ownership, or liveness
  of other capability tokens merely because they are present in A;
aggregate predicates over the surrounding Available capability family;
other tokens' staged reservations;
other tokens' retained-reservation permissions;
or a selected aggregate match / another slot's selected token.
```

Thus a restriction language may express facts such as exact CapId,
nondelegability, an upper delegation bound, retention prohibition, exact target,
or the tested token's own declared reservation condition. It may not use one
token's eligibility test as an observer of the surrounding authority population.

This token-locality law is independent of the supply-neutrality rule for
`anchor_input_A`: the former governs operational-term denotation; the latter
governs structural comparison-anchor resolution.



**S29 operational confinement.** A contained Action's declared operational term may inspect a transaction-presented resource only through that Action's own exact **resolved, declared non-supply argument tuple** `ξ`, with the term and argument role declared by its template. It may not inspect the frame's ambient unbound transfer slots, other Actions' input bindings, or unrelated receiving resource roles by mere scope membership. This restricts predicate observations, not reference resolution.
## 7. Fixed-view law

Every relation indexed by one `A` uses the same semantic or staged state, locus,
policy, structural frame, slot family, and transaction view. No theorem may
compare two different views while suppressing the index.

## 8. Relation to the complete frame

Canonical lifting derives `A` from its [Complete Admission Frame](complete-admission-frame.md), current
staged ledger, structural position, locus, and candidate profile. The complete
frame owns the modeled inputs; this note owns only the local comparison index.

---

**Declared prerequisites**

[Authority Comparison Frame](authority-comparison-frame.md) · [Capability Token](capability-token.md) · [Local Capability Context](local-capability-context.md) · [Locus](locus.md)

**Used as a prerequisite by**

[Admission Determinism](admission-determinism.md) · [Authority Conservation](authority-conservation.md) · [Demand Profile Satisfaction](demand-profile-satisfaction.md) · [Gate Schema](gate-schema.md) · [Gate Transaction-Local Resource Locality](gate-transaction-local-resource-locality.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Linear Capability Context Embedding](linear-capability-context-embedding.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Ordinary Resource Locality](ordinary-resource-locality.md) · [Requirement Satisfaction](requirement-satisfaction.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
