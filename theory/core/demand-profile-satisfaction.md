[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Demand Profile Satisfaction

## 1. Definition

```text
Delta |=env[B] P
```

iff there is a complete injective envelope match from `Slots(P)` into the finite
indexed envelope family `Delta`.

This is structural testing only. It authorizes no effect and reserves nothing.

## 2. Cardinality

For the universal `n`-line profile `P_n`:

```text
Delta |=env[B] P_n iff |Index(Delta)| >= n.
```

## 3. Envelope-embedding monotonicity

If:

```text
Delta_1 ⪯ctx_env[B] Delta_2
and Delta_1 |=env[B] P,
```

then:

```text
Delta_2 |=env[B] P.
```

Compose the envelope embedding with the profile match and use probe-test
soundness from [Linear Demand Profile](linear-demand-profile.md).

## 4. Probe-projection soundness

Let `A` be one [Local Admission Comparison View](local-admission-comparison-view.md) with structurally valid
candidate frame `B_A`, and assume every atom used by the candidate profile is
well formed under that frame. Then:

```text
Gamma ⊨adm[A] Q
  =>
records_A(Gamma) |=env[B_A] probe_projection(Q).
```

The operational match already satisfies every structural demand slot. The
converse fails because the projection forgets operational restrictions, state,
role assignment, ownership, and availability.

## 5. Distinction

```text
Requirement Satisfaction
  operational and state-relative;

Demand Profile Satisfaction
  structural and state-free.
```

---

**Declared prerequisites**

[Authority Comparison Frame](authority-comparison-frame.md) · [Capability Envelope Dominance](capability-envelope-dominance.md) · [Linear Demand Profile](linear-demand-profile.md) · [Linear Requirement Profile](linear-requirement-profile.md) · [Local Admission Comparison View](local-admission-comparison-view.md)

**Used as a prerequisite by**

[Authority Conservation](authority-conservation.md) · [Canonical Probe Basis Separates Capability Envelopes](canonical-probe-basis-separates-capability-envelopes.md) · [Hall-Defect Separation Characterizes Capability Envelope Embedding](hall-defect-separation-characterizes-capability-envelope-embedding.md) · [Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md) · [Requirement Satisfaction](requirement-satisfaction.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
