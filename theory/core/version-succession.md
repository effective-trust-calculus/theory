[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Version Succession

## 1. Definition

The **version-succession relation** is:

```text
V ⊆ Occ × Occ
```

with:

```text
(r,k) V (s,j)
```

iff all of the following hold:

```text
r = s
j = k + 1
(r,k) is the current live occurrence before the transition
an admitted identity-preserving revision advance realizes (r,k+1)
```

## 2. Structural laws

### Identity preservation

```text
(r,k) V (s,j)  =>  r = s
```

### Exact immediate successor

```text
(r,k) V (r,j)  =>  j = k+1
```

Version succession neither skips nor repeats a revision.

### Type preservation

```text
(r,k) V (r,k+1)
  =>
type(r,k) = type(r,k+1)
```

### Current-source requirement

Only the current live occurrence may advance.

### Functional successor

One occurrence has at most one immediate `V` successor.

### Unique predecessor

A non-initial occurrence has at most one immediate `V` predecessor.

### No post-consumption succession

A consumed identity has no later ordinary `V` successor.

## 3. State chain

For identity `r`, its represented **state chain** is the finite sequence:

```text
StateChain(r)
  = <(r,k₀), (r,k₀+1), ..., (r,k_m)>
```

whose adjacent pairs satisfy `V`.

The first represented revision may be zero for internal creation or a declared
boundary revision for provisioning.

## 4. Version succession is not semantic ancestry

`V` answers:

```text
did one stable resource identity advance to its next revision?
```

It does not answer:

```text
which other resource occurrences contributed to the new revision?
```

That question belongs to [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md).

An identity-preserving Transform will ordinarily witness both:

```text
(r,k) V (r,k+1)
```

and:

```text
(r,k) --τ-->_D (r,k+1)
```

The relations remain typed and distinct.

## 5. Arithmetic discipline

The semantic revision domain is `ℕ`.

A bounded implementation must reject a revision advance before overflow. It may
not silently saturate or wrap.

Invalid semantic transitions include:

```text
(r,MAX) -> (r,MAX)
(r,MAX) -> (r,0)
(r,k)   -> (r,k+j), j>1
```

## 6. Ownership consequence

A version advance does not create two live resources.

Before:

```text
r is live at occurrence (r,k)
```

After:

```text
r is live at occurrence (r,k+1)
```

The prior occurrence remains history only.

---

**Declared prerequisites**

[Resource Occurrence and Lifecycle](resource-occurrence-and-lifecycle.md)

**Used as a prerequisite by**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Closed ETC Primary Effect Signature](closed-etc-primary-effect-signature.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Linear Use Discipline](linear-use-discipline.md) · [Transform Adequacy](transform-adequacy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
