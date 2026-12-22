[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Hall-Defect Separation Characterizes Capability Envelope Embedding

## 1. Hall defects

Fix structurally valid `B`. For finite indexed envelope families `Delta_1`,
`Delta_2` and a subset `S` of `Index(Delta_1)`, define:

```text
N(S) = {
  j in Index(Delta_2)
  |
  exists i in S . Delta_1[i] ⪯env[B] Delta_2[j]
}.
```

`S` is a Hall defect when:

```text
|N(S)| < |S|.
```

## 2. Hall criterion

```text
Delta_1 ⋠ctx_env[B] Delta_2
```

iff some `S subseteq Index(Delta_1)` is a Hall defect.

> **Proof**
> Construct the finite bipartite graph whose left vertices are
> `Index(Delta_1)`, whose right vertices are `Index(Delta_2)`, and whose edges
> are the envelope-dominance pairs. A context embedding is exactly a matching
> covering every left vertex. The equivalence is Hall's finite matching theorem.
> □

## 3. Separation condition

```text
HALL-SEP[B]
```

holds when every Hall defect for every finite pair is witnessed by some demand
profile `P` with:

```text
Delta_1 |=env[B] P
and
Delta_2 ⊭env[B] P.
```

## 4. Characterization

`HALL-SEP[B]` is equivalent to:

```text
(for every P, Delta_1 |=env[B] P => Delta_2 |=env[B] P)
  =>
Delta_1 ⪯ctx_env[B] Delta_2
```

for all finite family pairs.

> **Proof**
> If `HALL-SEP[B]` holds and no embedding exists, §2 supplies a Hall defect and
> §3 supplies a profile preserved by neither implication, contradiction.
>
> Conversely, if every profile-preservation implication forces an embedding,
> apply the contrapositive to any Hall defect supplied by §2. □

## 5. Sufficient separation properties

Define:

```text
PSLOT[B]
  each token record has one finite globally principal probe slot;

FSEP[B]
  within every finite tagged comparison family T, each member alpha has a
  finite probe slot satisfied by alpha and by every dominator of alpha in T,
  but by no member of T that fails to dominate alpha.
```

Then:

```text
PSLOT[B] => FSEP[B] => HALL-SEP[B].
```

> **Proof of `FSEP => HALL-SEP`**
> Let `S` be a Hall defect for `Delta_1,Delta_2`. Form the finite tagged
> comparison family containing both endpoint families. For every `i in S`,
> choose its finite separating slot `p_i` from FSEP. Let `P_S` contain one
> distinct copy of `p_i` for every `i in S`.
>
> `Delta_1` satisfies `P_S` by matching each slot to its source entry.
> Any match of `P_S` into `Delta_2` must send each slot to a dominator of the
> corresponding source, hence into `N(S)`. Since `|N(S)| < |S|`, no injective
> match exists. Thus the Hall defect is profile-witnessed. □

`PSLOT => FSEP` is immediate by restricting a global principal slot to a finite
comparison family.

## 6. Demand-invisible dimensions

If there are records `kappa_hi`, `kappa_lo` such that:

```text
kappa_lo ⪯env[B] kappa_hi;
kappa_hi ⋠env[B] kappa_lo;
kappa_hi and kappa_lo satisfy the same entire AtomLang_B theory,
```

then singleton families witness failure of `HALL-SEP[B]`.

The absence of one specially named atom is not by itself a refutation: other
atoms or finite conjunctions may separate the records.

## 7. Scope

The theorem is finite and language-relative. It does not prove `HALL-SEP` for an
arbitrary structurally valid frame. [Canonical Probe Basis Separates Capability Envelopes](canonical-probe-basis-separates-capability-envelopes.md) proves it for current ETC probe-complete frames.

---

**Declared prerequisites**

[Authority Comparison Frame](authority-comparison-frame.md) · [Capability Envelope Dominance](capability-envelope-dominance.md) · [Demand Profile Satisfaction](demand-profile-satisfaction.md) · [Linear Demand Profile](linear-demand-profile.md)

**Used as a prerequisite by**

[Canonical Probe Basis Separates Capability Envelopes](canonical-probe-basis-separates-capability-envelopes.md) · [Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
