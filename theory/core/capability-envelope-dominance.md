[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Capability Envelope Dominance

## 1. Envelope versus presented state

A token envelope is the represented authorization obtained from:

```text
Env_B(kappa)
```

under one [Authority Comparison Frame](authority-comparison-frame.md). Presented state additionally includes
existence, liveness, current owner, and `Available` / `Reserved` / `Spent` state.
Envelope comparison excludes those transient state relations.

## 2. Intensional envelope dominance

Fix a structurally valid frame `B`. Define:

```text
kappa_1 ⪯env[B] kappa_2
```

iff every clause below holds.

```text
ENV-AUTH
  auth_B(kappa_1) ⊑_A auth_B(kappa_2)

ENV-SCOPE
  scope_B(kappa_1) subseteq scope_B(kappa_2)

ENV-CONSTRAINT
  constraint_permits_B(kappa_1)
    subseteq constraint_permits_B(kappa_2)

ENV-BUDGET
  use_budget_B(kappa_1) <=budget use_budget_B(kappa_2)

ENV-DEPTH
  delegation_depth_B(kappa_1) <=depth delegation_depth_B(kappa_2)

ENV-VALIDITY
  validity_B(kappa_1) subseteq validity_B(kappa_2)

ENV-RETENTION
  retention_modes_B(kappa_1) subseteq retention_modes_B(kappa_2)

ENV-TARGET
  independent_targets_B(kappa_1)
    subseteq independent_targets_B(kappa_2)

ENV-LOCALITY
  localities_B(kappa_1) subseteq localities_B(kappa_2).
```

`CapId` contributes no envelope strength. Different fresh token identities may
carry equivalent envelopes while remaining distinct linear tokens.

### Current-root budget clause

Because every current capability token is single-spend:

```text
use_budget_B(kappa_1) = use_budget_B(kappa_2) = 1.
```

`ENV-BUDGET` is therefore automatic in the current root. It is stated explicitly
so a future token-lifecycle extension cannot change reuse semantics silently.

## 3. Preorder laws

Each scalar component is preordered and each set component is ordered by
inclusion. Therefore:

```text
kappa ⪯env[B] kappa;

kappa_1 ⪯env[B] kappa_2 and kappa_2 ⪯env[B] kappa_3
  => kappa_1 ⪯env[B] kappa_3.
```

No law compares different frames without a separately declared frame-alignment
witness.

## 4. Envelope families, tagged families, and embedding

An **envelope family** is a finite indexed family of token records. The family
index is mathematical bookkeeping; it is not a capability occurrence.

A **tagged comparison family** is a finite indexed family formed as a tagged
disjoint union of finitely many envelope families. `Env_B`, envelope dominance,
and every probe atom are evaluated on the underlying token record. Tags never
change satisfaction, never enter dominance, and carry no semantic authority.

Within one committed state, members remain distinguished by unique `CapId`s.
Endpoint tags may distinguish equal-looking records from different represented
families without identifying or duplicating them.

For finite families `Delta_1`, `Delta_2` under `B`:

```text
Delta_1 ⪯ctx_env[B] Delta_2
```

iff there is an injection:

```text
m : Index(Delta_1) -> Index(Delta_2)
```

such that:

```text
Delta_1[i] ⪯env[B] Delta_2[m(i)]
```

for every family index `i`.

The context relation is a preorder by identity and composition of injections.

## 5. State boundary

The relation compares token records, not endpoint occupancy. It does not evaluate
a spent source in the post-state or a not-yet-created output in the pre-state.
State-relative comparison would be respectively false or vacuous.

## 6. Canonical-probe soundness

Every canonical atom of [Authority Comparison Frame](authority-comparison-frame.md) is upward-closed under
`⪯env[B]`. Scalar-threshold atoms use preorder transitivity, set-membership atoms
use inclusion, and `Top_B` is immediate. Finite conjunction therefore preserves
dominance.

The converse for finite families follows for probe-complete frames from
[Canonical Probe Basis Separates Capability Envelopes](canonical-probe-basis-separates-capability-envelopes.md) and
[Hall-Defect Separation Characterizes Capability Envelope Embedding](hall-defect-separation-characterizes-capability-envelope-embedding.md).

## 7. Three nonidentified relations

```text
⪯adm[A]  state-relative operational eligibility dominance;
⪯env[B]  root-level structural envelope dominance;
<=cap    cross-Pattern typed authority/provenance witness.
```

They remain pairwise nonidentified. In particular, provenance support is compared
by `<=cap` and its `CAP-PROV` witness, not by `⪯env[B]`. An explicit aligned-frame
premise is required to derive structural envelope dominance from a `<=cap`
witness.

---

**Declared prerequisites**

[Authority Comparison Frame](authority-comparison-frame.md) · [Capability Token](capability-token.md)

**Used as a prerequisite by**

[Authority Conservation](authority-conservation.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Canonical Probe Basis Separates Capability Envelopes](canonical-probe-basis-separates-capability-envelopes.md) · [Demand Profile Satisfaction](demand-profile-satisfaction.md) · [Envelope Embedding Normalization](envelope-embedding-normalization.md) · [Hall-Defect Separation Characterizes Capability Envelope Embedding](hall-defect-separation-characterizes-capability-envelope-embedding.md) · [Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md) · [Linear Capability Context Embedding](linear-capability-context-embedding.md) · [Linear Demand Profile](linear-demand-profile.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
