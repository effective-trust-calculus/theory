[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Frozen Episode Structure
## 1. Episode structure

For internalizability, **episode structure** consists of ETC-relevant structural
facts whose identity affects admission or realization, including:

```text
Pattern constructor tree and child order
structural positions and Repeat copy frames
ActionSpec schema and application-template positions
PatternOutputRef source and destination roles
Gate schemas and GateKeys
requirement-slot instances
transaction boundaries
canonical realization origin and commit-group structure
```

Resource contents and ordinary output values are not episode structure.

## 2. Frozen episode structure

Episode structure is **frozen for an episode** when every such fact is fixed before
Layer K begins.

The episode may select among already present OrderedChoice branches. It may not
create a new branch, Atom position, GateKey, ActionSpec schema, or unbounded copy
family from execution content during that same episode.

## 3. Static alternatives

A finite family of alternatives explicitly present in Pattern structure is
static even when a later episode selects one based on a committed prior result.

Selection is not structure generation.

## 4. Runtime structure generation

Runtime structure generation occurs when a computation requires ETC-relevant
structure that was not present in the frozen Pattern or a previously declared
finite family member, for example:

```text
content-created ActionSpecs
content-created Gate schemas or GateKeys
unbounded content-selected repetition
an unbounded new branch family
host-generated dependency structure presented after execution as though it had
been inside the prior Pattern
```

---

**Declared prerequisites**

[Canonical Realization](canonical-realization.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Pattern Grammar](pattern-grammar.md) · [Pattern Structural Identity](pattern-structural-identity.md)

**Used as a prerequisite by**

[Cross-Episode Structural-Freeze Discipline](cross-episode-structural-freeze-discipline.md) · [Pattern Family](pattern-family.md) · [Runtime Structure Generation Obstruction](runtime-structure-generation-obstruction.md) · [Single Pattern Representation](single-pattern-representation.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
