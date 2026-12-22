[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Transform Adequacy

## 1. Statement

Every well-formed completed ordinary Action Occurrence `τ` pure for `LC` is a
finite Transform generator instance preserving its complete occurrence-level
resource, authority-admission, and private-semantic boundary.

## 2. Pure Transform premise

```text
LC_τ = D_τ ≠ ∅
LS_τ = LE_τ = DA_τ = PO_τ = DC_τ = ∅.
```

Equivalently:

```text
every output has at least one D_res predecessor;
every retired input has at least one D_res successor;
no primary authority mutation, classified projection, or boundary crossing occurs.
```

## 3. Supported incidence

The occurrence may contain any finite well-formed incidence family, including:

```text
same-identity revision
fresh-identity derived output
borrowed contributing input
retired contributing input
fanout
merge
preserved-target enrichment
finite many-to-many derivation
```

Finite arity does not add a generator role.

## 4. Version preservation

For every preserved-identity output:

```text
(r,k) V (r,k+1)
```

and:

```text
(r,k) --τ-->_D (r,k+1)
```

are both retained. `V` records revision succession; `D_res` records semantic
contribution.

## 5. Direct witness

Use the completed occurrence envelope itself as the Transform instance.

It retains exactly:

```text
τ, source, and locus
I_τ and O_τ
disp_τ and output identity policies
V_τ and D_τ
aggregate requirement match and capability footprint
evidence-use references
private deterministic semantics
committed resource post-state
structural and provenance records
```

No incidence is split into a separate Atom.

## 6. Coordinate exclusions

Because every output has a predecessor:

```text
LS_τ = ∅.
```

Because every retired input has a successor:

```text
LE_τ = ∅.
```

The remaining primary coordinates are empty by premise.

## 7. Proof

The occurrence is finite and already satisfies the complete current ActionSpec,
linearity, ownership, admission, and derivation contracts. Its primary support is
exactly `{Transform}`. The identity role certificate therefore yields a matching
Transform generator instance with no semantic change. □

## 8. Scope

The lemma does not split a mixed ActionSpec, create micro-step failure semantics,
or prove that each `D_res` edge should be independently executable.

---

**Declared prerequisites**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Authority Conservation](authority-conservation.md) · [Event-Labelled Resource Derivation](event-labelled-resource-derivation.md) · [Generator Coordinate and Generator Instance](generator-coordinate-and-generator-instance.md) · [Primary Effect Projection](primary-effect-projection.md) · [Version Succession](version-succession.md)

**Used as a prerequisite by**

[Pure-Role Generator Adequacy](pure-role-generator-adequacy.md) · [Routing Reification](routing-reification.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
