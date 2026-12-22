[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Requirement Satisfaction

## 1. Definition

Let:

```text
Gamma_A^avail
  = Gamma_{lambda_A}(Sigma_A)
```

be the actual Available local capability family fixed by one
[Local Admission Comparison View](local-admission-comparison-view.md) `A`.

For any finite presented subfamily:

```text
Delta subseteq Gamma_A^avail,
```

write:

```text
Delta ⊨adm[A] Q
```

iff there exists a complete injective aggregate **fresh match** from the slots
of `Q` to `Delta` under that same fixed view.

Every tested slot belongs to the candidate profile fixed by `A`. The same match
induces the role-discharge map from [Linear Requirement Profile](linear-requirement-profile.md).

Ordinary requirement satisfaction at the actual input is the special case:

```text
Gamma_A^avail ⊨adm[A] Q.
```

A presented `Delta` is a mathematical subfamily of one actual Available view,
not an alternative committed capability state.

A token already in `Reserved` state is not a member of this fresh-match family.
If an already selected footprint must later be checked while reserved, that is a
retained-match validity problem, not a second satisfaction judgment.

## 2. Multiplicity

Distinct slots require distinct tokens. The empty profile is satisfied by the
unique empty match when the candidate declares no authority-use roles.

## 3. Embedding monotonicity

If:

```text
Delta_1 ⪯ctx_adm[A] Delta_2
and Delta_1 ⊨adm[A] Q,
```

for presented subfamilies of one actual `Gamma_A^avail`, then:

```text
Delta_2 ⊨adm[A] Q.
```

Compose the two injections. The role-discharge map is transported slotwise.
This is a same-view combinatorial theorem. No cross-state conclusion follows.

## 4. One-way structural bridge

For the structural frame `B_A` carried by `A`:

```text
Delta ⊨adm[A] Q
  =>
records_A(Delta) |=env[B_A] probe_projection(Q).
```

The same injective match witnesses the projected demand profile. The converse
fails because probe projection forgets operational restrictions, state,
ownership, availability, and role assignment.

## 5. Satisfaction region

For fixed `A` and `Q`:

```text
Sat_A(Q)
  =
{ Delta subseteq Gamma_A^avail | Delta ⊨adm[A] Q }.
```

This family of presented subfamilies is upward-closed under
`⪯ctx_adm[A]`.

It is **not** a family of alternative capability states indexed by one fixed
`A`. Cross-state capability variation belongs to
[Layer K Contextual Admission Semantics](layer-k-contextual-admission-semantics.md). This same-view result does not imply
whole-Pattern admission monotonicity.

## 6. Not full admission

Requirement satisfaction establishes only the capability-authority component.
Resource, evidence, Gate, structural, deployer-policy, and other declared
conditions remain separate.

---

**Declared prerequisites**

[Demand Profile Satisfaction](demand-profile-satisfaction.md) · [Linear Capability Context Embedding](linear-capability-context-embedding.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Local Admission Comparison View](local-admission-comparison-view.md) · [Local Capability Context](local-capability-context.md)

**Used as a prerequisite by**

[Admission Determinism](admission-determinism.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
