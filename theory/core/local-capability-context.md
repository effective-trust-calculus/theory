[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Local Capability Context

## 1. Definition

For committed state `Σ` and locus `λ`, the **local available capability
context** is:

```text
Γ_λ(Σ)
  =
{ κ |
  κ is live,
  state_Σ(κ) = Available,
  owns_Σ(λ,κ)
}
```

The context is a finite family of distinct capability tokens.

Token identity preserves multiplicity. Two equivalent tokens remain two members
when their `CapId`s differ.

This Available family is the capability codomain for a **fresh** aggregate
requirement match.

## 2. Staged capability envelope

During one transactional admission attempt, the procedure may maintain a broader
staged capability envelope:

```text
Γ^stage_λ
```

containing locally represented Available tokens together with locally
represented Reserved tokens and their exact exclusive reservation status.

This staged envelope is not a fresh-match context. In particular:

```text
Gamma_lambda(Sigma) subseteq Gamma^stage_lambda;

Reserved token in Gamma^stage_lambda
  does not imply
fresh eligibility for another requirement slot.
```

A Reserved token may be consulted only when validating the **same previously
selected footprint** that induced its reservation. Such a check must preserve
the exact selected token identity and reservation origin; it is revalidation,
not rematching.

A staged reservation is not published as a committed discharge until the
corresponding operation commits.

## 3. Global capability state

A global authority state may be represented as a locus-indexed family:

```text
Γ*(Σ) : Locus -> LocalCapabilityState
```

subject to [Unique Ownership](unique-ownership.md).

A token occurs as owned at one locus only.

## 4. Locality rule

A token that exists elsewhere in the global authority state is not automatically
available in `Γ_λ`.

Distinction:

```text
global token existence
  !=
local possession
  !=
local availability
  !=
retained reservation.
```

A later Delegate or boundary rule may move or derive capability authority between
loci. Until that transition commits, the source and destination contexts do not
both possess independently usable copies.

## 5. Context equality

Two local contexts are equal when they contain the same live token identities
with the same token records and use states.

A later extensional equivalence may quotient fresh token names while preserving:

```text
authority
scope
constraints
provenance
slot assignment
use state
owner locus
```

Raw authority-label equality is not context equality.

## 6. Context is not all local state

`Γ_λ` contains Available local capability authority only.

It does not contain:

```text
resources
private content
observations
Gate verdicts
residual syntax
runtime scheduler state
```

Those may be separate admission inputs under later rules.

---

**Declared prerequisites**

[Capability Token](capability-token.md) · [Linear Use Discipline](linear-use-discipline.md) · [Locus](locus.md) · [Unique Ownership](unique-ownership.md)

**Used as a prerequisite by**

[Authority Conservation](authority-conservation.md) · [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Committed Admission State Capability Separation](committed-admission-state-capability-separation.md) · [Complete Admission Frame](complete-admission-frame.md) · [Declared Episode Carry](declared-episode-carry.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Linear Capability Context Embedding](linear-capability-context-embedding.md) · [Local Admission Comparison View](local-admission-comparison-view.md) · [No Cross-Episode Authority Laundering](no-cross-episode-authority-laundering.md) · [Requirement Satisfaction](requirement-satisfaction.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
