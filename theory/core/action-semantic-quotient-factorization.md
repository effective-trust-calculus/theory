[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Action Semantic Quotient Factorization

## 1. Statement

Fix one ActionSpec `a` with the semantic representation system `Rep_a` declared
by [ActionSpec Semantic Contract](actionspec-semantic-contract.md). Let:

```text
Sem_a : Input_a partial-> Result_a
```

be its deterministic partial evaluator on well-formed inputs, and write:

```text
Q_Input  : Input_a  -> Input_a  / ~=_Rep_a
Q_Result : Result_a -> Result_a / ~=_Result_a
```

for the quotient maps, writing `[iota]` for `Q_Input(iota)` and `[u]` for
`Q_Result(u)`. Every input class has a well-formed representative.

Then the following are equivalent.

### A. Representation naturality

For all well-formed `iota,iota'`:

```text
iota ~=_Rep_a iota'
```

implies equal domain membership and, when defined, equivalent results preserving
Success/failure class and every declared payload/support role
([ActionSpec Semantic Contract](actionspec-semantic-contract.md) §15.4).

### B. Quotient factorization

There exists a deterministic partial function:

```text
SemBar_a : Input_a / ~=_Rep_a  partial->  Result_a / ~=_Result_a
```

such that, as partial functions on well-formed inputs:

```text
Q_Result o Sem_a = SemBar_a o Q_Input,
```

that is, for every well-formed `iota`:

```text
(B1)  iota in Dom(Sem_a)  iff  [iota] in Dom(SemBar_a);
(B2)  if iota in Dom(Sem_a), then SemBar_a([iota]) = [Sem_a(iota)].
```

Any such `SemBar_a` is unique, and `Dom(SemBar_a) = Q_Input(Dom(Sem_a))`.

The domain clause (B1) is part of the factorization. The value clause (B2)
alone constrains `SemBar_a` only where `Sem_a` is defined: it neither fixes
`SemBar_a` on a class with no defined representative nor forces domain
saturation (§2.1).

## 2. Proof

> **Proof**
> Assume A. Put `Dom(SemBar_a) := Q_Input(Dom(Sem_a))` and
> `SemBar_a([iota]) := [Sem_a(iota)]` for `iota in Dom(Sem_a)`. Result
> naturality makes the value independent of the defined representative, so
> `SemBar_a` is a well-defined deterministic partial function and (B2) holds.
> For (B1): if `[iota] in Dom(SemBar_a)`, some `iota' ~=_Rep_a iota` lies in
> `Dom(Sem_a)`, and domain saturation gives `iota in Dom(Sem_a)`; the converse
> is the definition of `Dom(SemBar_a)`.
>
> Uniqueness: if `G` also satisfies (B1) and (B2), then (B1) and the fact that
> every class has a well-formed representative give
> `Dom(G) = Q_Input(Dom(Sem_a)) = Dom(SemBar_a)`, and (B2) fixes `G` at every
> class of that domain through a defined representative. Hence `G = SemBar_a`.
>
> Conversely assume B. If `iota ~=_Rep_a iota'`, then `[iota]=[iota']`, and
> (B1) applied to both gives `iota in Dom(Sem_a)` iff `iota' in Dom(Sem_a)`.
> When defined, (B2) gives
> `[Sem_a(iota)] = SemBar_a([iota]) = [Sem_a(iota')]`, that is
> `Sem_a(iota) ~=_Result_a Sem_a(iota')`. This is exactly A. □

### 2.1 Why the domain clause is required

These are abstract partial-map fixtures, not well-formed ActionSpecs.

```text
(i)  Inputs {a,b}, no two distinct inputs equivalent; Sem(a) defined,
     Sem(b) undefined. A holds. A map satisfying (B2) alone may be undefined
     at [b] or take any result class there, so (B2) alone does not give
     uniqueness. (B1) forces [b] outside the domain.

(ii) Inputs a ~= b; Sem(a) defined, Sem(b) undefined. A fails. Exactly one
     map satisfies (B2) alone (defined at [a] = [b]), so (B2) alone does not
     give the converse. (B1) fails for b, so no map satisfies B.
```

## 3. Consequence

The representation-naturality clause of a well-formed ActionSpec is equivalent
to saying that its private semantics is genuinely a function of semantic input
classes rather than of representation-only spelling.

Consumers that use the domain of the quotient form, such as the terminal domain
`D_a` of *Private-Semantics Factor Presentation* (outside Core) §2, rely on (B1):
`Dom(SemBar_a)` is exactly the set of classes of defined inputs.

The theorem does not prove that arbitrary deterministic code is natural. The
ActionSpec must discharge the law by quotient-native construction or by the
certificate route declared in its contract.

---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Semantic Representation Naturality](semantic-representation-naturality.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
