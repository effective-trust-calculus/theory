[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Atom

## 1. Definition

An **Atom** is the ordinary action leaf containing one ActionSpec application
template:

```text
Atom(t)
```

where:

```text
t = a[β_ref, π]
```

is defined by [ActionSpec Semantic Contract](actionspec-semantic-contract.md).

When every reference resolves in a complete admission frame, the template yields
one resolved closed proposal:

```text
c = t ⇓_F = a[β_in,π].
```

## 2. Atom contents

The Atom contains exactly the static proposal material needed for admission:

```text
one ActionSpec schema
one typed input-reference binding
one immutable parameter binding
```

It does not contain:

```text
an ActionOccurrenceId
selected capability tokens
selected evidence artifacts
fresh output identities
execution results
committed resource effects
committed authority effects
committed projection artifacts
```

Those belong to admission, occurrence, and execution layers.

## 3. Opaque constructor boundary

Pattern composition treats `Atom(c)` as one leaf.

A lifting procedure may inspect the ActionSpec's declared structural contract for
admission. It does not open `Sem_a` as hidden Pattern structure or execute private
semantics.

## 4. Static position

When embedded in a Pattern, an Atom receives one structural position:

```text
p ∈ AtomPos(P)
```

The same closed application may appear at several distinct positions. Those are
distinct static Atom occurrences.

The structural position is assigned by Pattern, not stored as an intrinsic
identity of the reusable ActionSpec schema.

## 5. Admission outcomes

Admission of one Atom has three local conditions but two structural outcomes:

```text
unresolved or rejected:
  no Action Occurrence is created and the whole Atom remains residual

admitted:
  all references resolved and exactly one Action Occurrence contract is created
```

The exact residual behavior of a rejected Atom belongs to the later Pattern and
lifting theory.

## 6. Gate exclusion

An Atom is an ordinary local action leaf.

It is not a Gate and cannot acquire Gate semantics merely because its private
implementation communicates externally. Such an implementation would fail the
ActionSpec locality contract unless the boundary is represented explicitly in
Pattern structure.

---

**Declared prerequisites**

[ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Pattern Carrier Reference](pattern-carrier-reference.md)

**Used as a prerequisite by**

[Action Occurrence](action-occurrence.md) · [Pattern Grammar](pattern-grammar.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
