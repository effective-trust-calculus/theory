[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Linear Requirement Profile

## 1. Operational requirement slot

An operational requirement slot is:

```text
q = (DemandSlot_q, Restrictions_q, Roles_q)
```

where:

```text
DemandSlot_q
  is a structural lower-bound demand slot from Linear Demand Profile;

Restrictions_q
  is a finite family of declared operational compatibility predicates;

Roles_q
  is a finite nonempty family of semantic authority-use role identifiers.
```

See [Linear Demand Profile](linear-demand-profile.md).

`Restrictions_q` may include represented conditions that are not upward-closed
in authority strength, such as:

```text
exact declared target;
nondelegability;
a maximum permitted delegation depth;
retention prohibited;
required capability identity when explicitly part of the contract;
other typed compatibility restrictions.
```

These restrictions are not used to define envelope strength or conservation.

Each restriction term is interpreted **token-locally** by the fixed
operational-predicate interpretation of [Local Admission Comparison View](local-admission-comparison-view.md). For
the term `t` and its declared resolved non-supply arguments `xi_t`, the view
supplies:

```text
OpRestrictTrue_A(kappa,t;xi_t).
```

Define the slot-level conjunction here:

```text
RestrictOK[A](kappa,q)
  iff
forall t in Restrictions_q.
  OpRestrictTrue_A(kappa,t;xi_t).
```

Thus `RestrictOK` is owned by the requirement-slot definition rather than by the
view. The view owns only the generic language interpretation.

The interpretation may inspect represented facts about the tested token itself,
including exact identity or its own declared owner/use/reservation relation when
the operational language permits that question. It may not inspect the
surrounding capability population, other tokens' availability/ownership/liveness,
aggregate capability counts/order, other tokens' reservations, or a selected
token for another slot.

Restriction terms also may not inspect ambient unrepresented state.

## 2. Role assignment

`Roles_q` records which declared semantic authority-use sites are discharged by
the token matched to slot `q`.

Roles do **not** add an independent hidden token-envelope eligibility predicate.
Every authority, scope, locality, provenance, target, or reuse condition required
for those roles must appear in `DemandSlot_q` or `Restrictions_q`.

A well-formed candidate profile assigns each declared authority-use role to
exactly one slot. If one conceptual use requires two independent authority lines,
the candidate declares two distinct role identifiers and places them in distinct
slots.

## 3. Profile

A linear requirement profile is a finite ordered family of operational slots
with distinct `SlotId`s. The empty profile is permitted only for a candidate with
no declared authority-use roles.

One token matched to one slot may discharge every role in `Roles_q`. Distinct
slots require distinct tokens.

## 4. Fresh operational eligibility

For one [Local Admission Comparison View](local-admission-comparison-view.md) `A`:

```text
Eligible[A](kappa,q)
```

is the **fresh-match** eligibility judgment. It holds iff:

```text
STRUCTURAL
  every atom of DemandSlot_q belongs to AtomLang_{B_A}, and
  EnvEligible[B_A](kappa,DemandSlot_q);

RESTRICTIONS
  RestrictOK[A](kappa,q);

EXISTENCE
  kappa exists and is live in A's semantic view;

OWNERSHIP
  kappa is owned at lambda_A;

AVAILABILITY
  state_A(kappa) = Available.
```

A `Reserved` or `Spent` token is not eligible for a new aggregate match.

This does not make a retained reservation semantically meaningless. After a
match has already been selected and reserved by a retained staging origin, a
separate downstream validity judgment may check that **same selected token**
against the same slot while requiring the exact reservation to remain live. That
later check is revalidation, not requirement satisfaction and not a new match.

## 5. Aggregate fresh match and role discharge

Let:

```text
Gamma_A^avail
```

be the Available local capability family fixed by `A`. For any finite presented
token subfamily:

```text
Delta subseteq Gamma_A^avail,
```

a complete aggregate match over `Delta` is an injection:

```text
mu : Slots(Q) -> Delta
```

with `Eligible[A](mu(q),q)` for every slot.

Ordinary admission uses the actual family `Gamma_A^avail`; explicit subfamilies
are used only for same-view mathematical comparison.

The match induces the role-discharge map:

```text
role_token_mu(r) = mu(q)
  for the unique q with r in Roles_q.
```

The capability footprint is `image(mu)` and is reserved transactionally by
downstream admission after the match has been selected.

## 6. Probe projection

Define:

```text
probe_projection(Q)
  = <DemandSlot_q : q in Q>.
```

The projection preserves order and slot identity while forgetting operational
restrictions and role assignment.

It is not a semantic equivalence or profile subsumption. The structural
satisfaction layer supplies its downstream one-way soundness property.

## 7. Canonical selection

This definition does not choose among feasible aggregate matches. Canonical
selection is downstream and must solve the complete matching problem rather than
apply an unproved greedy rule.

---

**Declared prerequisites**

[Capability Token](capability-token.md) · [Linear Demand Profile](linear-demand-profile.md) · [Local Admission Comparison View](local-admission-comparison-view.md)

**Used as a prerequisite by**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Admission Determinism](admission-determinism.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Demand Profile Satisfaction](demand-profile-satisfaction.md) · [Gate Schema](gate-schema.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Linear Capability Context Embedding](linear-capability-context-embedding.md) · [Pattern Structural Identity](pattern-structural-identity.md) · [Requirement Satisfaction](requirement-satisfaction.md) · [Routing Reification](routing-reification.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
