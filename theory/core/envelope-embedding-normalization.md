[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Envelope Embedding Normalization

## 1. Statement

Let `B` be one structurally valid authority comparison frame. Let:

```text
Delta_1 = U ⊎ X
Delta_2 = U ⊎ Y
```

be finite indexed families with `U` a literally shared indexed subfamily:

```text
Delta_1|U = Delta_2|U = U.
```

Thus the same index set carries identical entries on both sides. The disjoint-union
notation refers to index disjointness only; no equality of `X` and `Y` payloads is
assumed.

If:

```text
Delta_1 ⪯ctx_env[B] Delta_2,
```

then there exists an envelope-dominance-preserving injection `m'` such that:

```text
(a) m'(u) = u for every index u in U;
(b) m' restricts to an injection X -> Y.
```

Consequently:

```text
|X| <= |Y|,
```

and every member of `X` is dominated by a distinct member of `Y`.

## 2. Proof

> **Proof**
> Let `m` be any injective envelope-dominance-preserving map
> `Delta_1 -> Delta_2`. Define:
>
> ```text
> Fix(m) = { u in U | m(u) = u }.
> ```
>
> If `Fix(m)=U`, set `m':=m`. Otherwise choose `u in U \ Fix(m)`.
>
> **Case 1: `u` is not in `image(m)`.**
>
> Redirect `u` to itself and leave every other image unchanged. Dominance holds
> by reflexivity and injectivity is preserved because `u` was unused.
>
> **Case 2: `u=m(x)` for some `x != u`.**
>
> Swap the two images:
>
> ```text
> m_hat(u) := u;
> m_hat(x) := m(u).
> ```
>
> From the original map:
>
> ```text
> Delta_1[x] ⪯env[B] Delta_2[u]
> and
> Delta_1[u] = Delta_2[u] ⪯env[B] Delta_2[m(u)].
> ```
>
> Transitivity gives the required dominance for the redirected `x`; dominance
> for `u` is reflexivity. The swap preserves injectivity.
>
> In either case `u` becomes fixed and no previously fixed entry is displaced.
> The only other changed argument in Case 2 cannot have been fixed, because its
> old image was `u` while its index differs from `u`.
>
> Each step strictly increases `|Fix(m)|`. Finiteness yields a map fixing all
> of `U` after at most `|U|` steps.
>
> Since the normalized map is injective and maps `U` onto `U`, every index of
> `X` must land outside `U`, hence in `Y`. Restriction gives (b). □

## 3. Scope

The lemma uses only:

```text
reflexivity;
transitivity;
finiteness;
one literally shared indexed subfamily.
```

It does not use probe expressiveness, Authority Conservation, or any property of
the transition that produced the endpoint families.

---

**Declared prerequisites**

[Capability Envelope Dominance](capability-envelope-dominance.md)

**Used as a prerequisite by**

[Internal Transformation Embedding Contractiveness](internal-transformation-embedding-contractiveness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
