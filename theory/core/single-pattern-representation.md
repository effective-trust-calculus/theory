[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Single Pattern Representation

## 1. Definition

A computation schema has a **Single Pattern representation** when there exists one
finite core Pattern `P` such that:

```text
all represented episode structure occurs in P
all ordinary primitive operations occur as Atom templates
all ordinary dataflow occurs through typed Pattern carrier references
all represented boundaries occur as Gate constructors
every dynamic name is allocated only by its proper later layer
```

## 2. Values may vary

The same Pattern may operate on different committed resource contents, evidence
artifacts, or explicit parameters, provided those variations do not alter the
frozen episode structure.

## 3. References are not prospective effects

A `PatternOutputRef(p,y)` permits the syntax to name a future producer role. It
does not make the output live or permit its consumer to admit before commitment.

## 4. Single Pattern does not mean one lift

A Single Pattern representation may require exact-residual staging because later
input references resolve only after earlier groups commit.

## 5. Representational completeness

The claim covers only the selected semantic abstraction. An opaque primitive
inside an Atom is not internally represented merely because the Atom has a name.

---

**Declared prerequisites**

[Frozen Episode Structure](frozen-episode-structure.md) · [Pattern Carrier Reference](pattern-carrier-reference.md) · [Pattern Grammar](pattern-grammar.md) · [Pattern Structural Finiteness](pattern-structural-finiteness.md)

**Used as a prerequisite by**

[Pattern Family](pattern-family.md) · [Runtime Structure Generation Obstruction](runtime-structure-generation-obstruction.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
