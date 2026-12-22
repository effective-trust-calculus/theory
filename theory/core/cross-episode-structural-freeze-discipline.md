[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Cross-Episode Structural-Freeze Discipline
## Statement

A Frozen Episode Protocol does not violate the runtime-topology obstruction merely
because a prior committed result influences which next Pattern is selected,
provided:

```text
the next Pattern is fully frozen before its own Layer K episode
its structural identities do not mutate during that episode
the selection mechanism is not falsely claimed to be inside the prior Pattern
```

## Proof

> **Proof**
> [Runtime Structure Generation Obstruction](runtime-structure-generation-obstruction.md) applies to the structural scope of
> one finite Pattern and its exact residual. In a Frozen Episode Protocol, every
> `P_i` is separately fixed before lifting. Between episodes, the external
> selection process may choose a member of a Pattern Family or supply a new
> externally generated Pattern, but that choice is
> outside the prior episode unless separately internalized. Thus no episode
> retroactively acquires runtime-generated topology. □

---

**Declared prerequisites**

[Frozen Episode Protocol](frozen-episode-protocol.md) · [Frozen Episode Structure](frozen-episode-structure.md) · [Pattern Family](pattern-family.md) · [Runtime Structure Generation Obstruction](runtime-structure-generation-obstruction.md)

**Used as a prerequisite by**

[Frozen-Episode Staged Protocol Soundness](frozen-episode-staged-protocol-soundness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
