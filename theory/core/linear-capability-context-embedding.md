[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Linear Capability Context Embedding

## 1. State-relative token dominance

Fix one [Local Admission Comparison View](local-admission-comparison-view.md) `A`. Define:

```text
kappa_1 ⪯adm[A] kappa_2
```

when, for every declared operational requirement slot `q` in `A`:

```text
Eligible[A](kappa_1,q) => Eligible[A](kappa_2,q).
```

The relation is reflexive and transitive within one fixed view.

Role identifiers do not contribute an undeclared token predicate. They are
discharged by the slot-to-token match after eligibility succeeds.

## 2. State-relative presented-family embedding

Let `Gamma_A^avail` be the actual Available local capability family fixed by
`A`.

For two finite presented token subfamilies:

```text
Delta_1 subseteq Gamma_A^avail
Delta_2 subseteq Gamma_A^avail,
```

write:

```text
Delta_1 ⪯ctx_adm[A] Delta_2
```

iff there exists an injection:

```text
m : Delta_1 -> Delta_2
```

with:

```text
kappa ⪯adm[A] m(kappa)
```

for every member.

Injectivity preserves linear multiplicity. The relation is a preorder over
presented subfamilies **inside one actual fixed fresh-match view**. `Delta_1`
and `Delta_2` are not alternative committed capability states.

## 3. Same-view boundary

`Eligible[A]` includes structural demand under `B_A`, token-local operational
restrictions, existence, liveness, ownership, and fresh availability.
Therefore this relation may not compare pre- and post-transition contexts, two
different committed capability states, or two different local admission views.

A retained Reserved token is outside this preorder because it is not a member of
`Gamma_A^avail`; validating an already selected reserved footprint is a distinct
downstream judgment and performs no substitution.

Cross-state structural authority comparison uses `⪯env[B]` from
[Capability Envelope Dominance](capability-envelope-dominance.md). Contextual variation of committed capability
state is owned separately by [Layer K Contextual Admission Semantics](layer-k-contextual-admission-semantics.md).

## 4. Naming discipline

```text
⪯adm[A]  operational, state-relative, behavioral;
⪯env[B]  structural, state-free, intensional;
<=cap    cross-Pattern typed authority/provenance witness.
```

---

**Declared prerequisites**

[Capability Envelope Dominance](capability-envelope-dominance.md) · [Capability Token](capability-token.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Local Admission Comparison View](local-admission-comparison-view.md) · [Local Capability Context](local-capability-context.md)

**Used as a prerequisite by**

[Requirement Satisfaction](requirement-satisfaction.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
