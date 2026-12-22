[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Pattern Family

## 1. Definition

A **Pattern Family** is a meta-level indexed collection:

```text
{ P_i }_(i in I)
```

where each selected member `P_i` is a finite Pattern whose episode structure is fixed before Layer K begins.

## 2. Family selection

The index may represent:

```text
sequence length
fixed rollout horizon
model architecture version
bounded protocol variant
```

Layer K lifts one selected member. It does not lift the family as an infinite or
symbolic super-Pattern.

## 3. No hidden internalization

A host function that selects or constructs `P_i` is not internalized merely
because its result is a valid Pattern. Its own semantic behavior requires a
separate representation claim.

---

**Declared prerequisites**

[Frozen Episode Structure](frozen-episode-structure.md) · [Single Pattern Representation](single-pattern-representation.md)

**Used as a prerequisite by**

[Cross-Episode Structural-Freeze Discipline](cross-episode-structural-freeze-discipline.md) · [Frozen Episode Protocol](frozen-episode-protocol.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
