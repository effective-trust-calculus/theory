[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Internal Transformation Embedding Contractiveness

## 1. Setting

Fix a committed purely internal capability transformation `t` at one locus and
episode, with no boundary receipt, movement, or ordinary
reserve/discharge-only interpretation.

```text
Gamma_pre^env  = U ⊎ Src
Gamma_post^env = U ⊎ Out.
```

`Src` is reserved and disposed by `t`; every member of `Out` is a fresh
capability token; `U` is a literally shared untouched indexed family. Both
endpoints are interpreted under the same governing frame `B_t`.

## 2. Statement

### Part I — line-count conservation

```text
|Out| <= |Src|.
```

### Part II — envelope contractiveness

```text
Gamma_post^env ⪯ctx_env[B_t] Gamma_pre^env.
```

### Part III — normalized source accounting

An embedding may be chosen that fixes every entry of `U` and maps `Out`
injectively into `Src`, with each output envelope dominated by its distinct
source target.

The theorem is invariant under lawful typed renaming of fresh output `CapId`s.

## 3. Proof of Part I

Let:

```text
n = |Gamma_post^env|.
```

The post-family satisfies the universal `n`-line profile. Authority Conservation
transfers satisfaction to the pre-family, hence:

```text
|Gamma_pre^env| >= |Gamma_post^env|.
```

Cancel the common finite cardinality `|U|` to obtain:

```text
|Out| <= |Src|.
```

□

## 4. Proof of Part II

Because `B_t` is governing, it is probe-complete. By
[Canonical Probe Basis Separates Capability Envelopes](canonical-probe-basis-separates-capability-envelopes.md):

```text
HALL-SEP[B_t].
```

Assume no envelope embedding exists. The Hall characterization supplies a demand
profile satisfied by `Gamma_post^env` and not by `Gamma_pre^env`, contradicting
Authority Conservation §5. Therefore the embedding exists. □

## 5. Proof of Part III

Apply [Envelope Embedding Normalization](envelope-embedding-normalization.md) to:

```text
Delta_1 = U ⊎ Out;
Delta_2 = U ⊎ Src.
```

The normalized embedding fixes `U` and maps `Out` injectively into `Src`. Its
construction inspects no raw `CapId` spelling. □

## 6. General-frame qualification

Fix one alternative structurally valid, probe-incomplete mathematical comparison
frame `B` in the setting of §1, with the same finite indexed endpoint families
interpreted under `B`. Require that `U` remains literally shared, with identical
entries on both sides. Assume both:

```text
HALL-SEP[B];
for every finite role-free demand profile P under B,
  Gamma_post^env |=env[B] P => Gamma_pre^env |=env[B] P.
```

The second premise is local non-amplification **under this same alternative
frame**. Authority Conservation §5 supplies it for the governing frame, not
for an arbitrary alternative frame.

Under these premises Part II holds with `B` in place of `B_t`: if there were
no embedding, the Hall characterization would supply a separating demand
profile contradicting the second premise. Structural validity gives the
reflexivity and transitivity used by [Envelope Embedding Normalization](envelope-embedding-normalization.md);
with the finite families and literally shared `U`, its normalization gives
Part III under `B` as well. No conservation law for the alternative frame is
asserted by this qualification. Such a frame is not a current ETC governing
conservation frame.

## 7. Scope

The theorem says nothing about movement, boundary receipt, coordinated
multi-locus transformations, admission discharge, token identity preservation,
or infinite families.

---

**Declared prerequisites**

[Authority Comparison Frame](authority-comparison-frame.md) · [Authority Conservation](authority-conservation.md) · [Canonical Probe Basis Separates Capability Envelopes](canonical-probe-basis-separates-capability-envelopes.md) · [Capability Envelope Dominance](capability-envelope-dominance.md) · [Capability Token](capability-token.md) · [Demand Profile Satisfaction](demand-profile-satisfaction.md) · [Envelope Embedding Normalization](envelope-embedding-normalization.md) · [Hall-Defect Separation Characterizes Capability Envelope Embedding](hall-defect-separation-characterizes-capability-envelope-embedding.md) · [Linear Demand Profile](linear-demand-profile.md) · [Linear Use Discipline](linear-use-discipline.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
