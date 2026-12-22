[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Canonical Probe Basis Separates Capability Envelopes

## 1. Statement

For every probe-complete authority comparison frame `B`:

```text
DIM-SEP[B]
FSEP[B]
HALL-SEP[B]
```

all hold.

Here `DIM-SEP[B]` means that whenever:

```text
kappa_1 ⋠env[B] kappa_2,
```

some canonical lower-bound atom is satisfied by `kappa_1` and not by
`kappa_2`.

## 2. Dimension separation

> **Proof**
> Assume `kappa_1 ⋠env[B] kappa_2`. At least one defining clause of envelope
> dominance fails.
>
> - If `ENV-AUTH` fails, use
>   `AuthAtLeast_B(auth_B(kappa_1))`.
> - If `ENV-SCOPE` fails, choose
>   `u in scope_B(kappa_1) \ scope_B(kappa_2)` and use
>   `ScopeAllows_B(u)`.
> - If `ENV-CONSTRAINT` fails, choose
>   `u in constraint_permits_B(kappa_1) \ constraint_permits_B(kappa_2)` and use
>   `ConstraintAllows_B(u)`.
> - If `ENV-BUDGET` fails, use
>   `UseBudgetAtLeast_B(use_budget_B(kappa_1))`.
> - If `ENV-DEPTH` fails, use
>   `DelegationDepthAtLeast_B(delegation_depth_B(kappa_1))`.
> - If `ENV-VALIDITY`, `ENV-RETENTION`, `ENV-TARGET`, or `ENV-LOCALITY` fails,
>   choose a member of the corresponding set difference and use its canonical
>   membership atom.
>
> In every case the chosen atom is satisfied by `kappa_1` and not by
> `kappa_2`. Probe completeness guarantees that the atom belongs to
> `AtomLang_B`. Therefore `DIM-SEP[B]`. □

Under the current single-spend root, `ENV-BUDGET` cannot fail; the case remains
valid for any later lifecycle extension preserving the frame interface.

## 3. Finite separation

> **Proof**
> Fix one finite tagged comparison family `T` and one member `alpha`.
> For every `beta in T` with:
>
> ```text
> alpha ⋠env[B] beta,
> ```
>
> choose a separating canonical atom `d_beta` by §2. The family of such
> nondominators is finite. Let `p_alpha` be the finite conjunction of all
> chosen atoms. If there are no nondominators, use the one-atom slot `Top_B`.
>
> `alpha` satisfies `p_alpha`. Every dominator of `alpha` satisfies every
> conjunct by probe monotonicity. Each nondominator `beta` fails its own
> conjunct `d_beta`. Tags do not affect atom satisfaction. Thus `p_alpha` is
> the finite separating slot required by `FSEP[B]`. □

## 4. Hall separation

By [Hall-Defect Separation Characterizes Capability Envelope Embedding](hall-defect-separation-characterizes-capability-envelope-embedding.md):

```text
FSEP[B] => HALL-SEP[B].
```

Therefore every current ETC governing frame supports finite profile completeness
for capability-envelope embedding.

## 5. Meaning

The canonical probe basis does not reduce operational admission to structural
lower bounds. It proves only that every structural strengthening declared by the
current nine-dimensional `Env_B` is visible to the conservation language.

Complete capability provenance remains a separate support relation. Exact
targets, maximum bounds, identity requirements, nondelegability, current
ownership, and reservation state may remain operational restrictions rather than
canonical conservation atoms.

---

**Declared prerequisites**

[Authority Comparison Frame](authority-comparison-frame.md) · [Capability Envelope Dominance](capability-envelope-dominance.md) · [Demand Profile Satisfaction](demand-profile-satisfaction.md) · [Hall-Defect Separation Characterizes Capability Envelope Embedding](hall-defect-separation-characterizes-capability-envelope-embedding.md) · [Linear Demand Profile](linear-demand-profile.md)

**Used as a prerequisite by**

[Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
