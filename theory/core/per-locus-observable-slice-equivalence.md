[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Per-Locus Observable Slice Equivalence

## 1. Statement

Fix one lawful visibility interpretation `P`, one execution-closed problem, one
finite Visibility Seed `VisSeed`, and one fixed application/deployment visibility
declaration family `D_vis`.

For every locus `λ`, two terminating ETC-valid executions produce equivalent
extensional observable slices:

```text
obs_P,VS1(λ) = obs_P,VS2(λ)
```

under the locus and view correspondence supplied by:

```text
VS1 ≅_P VS2.
```

Equivalently:

```text
VS1 ≈_obs,P VS2.
```

## 2. Proof

> **Proof**
> [Visibility Snapshot Invariance](visibility-snapshot-invariance.md) gives an evidence-preserving snapshot
> equivalence. By [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md), the correspondence
> preserves Base facts and DeliveryCommitments and therefore preserves the
> least local availability relation. [Observable Slice](observable-slice.md) quotients available
> views by `≃_P` at each corresponding locus. The isomorphism therefore
> restricts pointwise to equality of extensional slices. □

## 3. Witness qualification

The two executions need not package availability witnesses identically.

They may choose different representation-equivalent predecessor indexes or
witness packages. Where the variation is specifically a carriage-support
presentation, the matched witnesses are related by the applicable
`~=carry[P,R]` transport from [Committed Carriage Support](committed-carriage-support.md).

None of these representation choices changes the same view-equivalence class at
the corresponding locus.

## 4. Non-collapse

This does not say every locus in one realized domain sees the same information.

Locus labels, recipient scopes, side-specific Gate views, and application
visibility declarations remain preserved.

---

**Declared prerequisites**

[Committed Carriage Support](committed-carriage-support.md) · [Dynamic Visibility by Typed Reachability](dynamic-visibility-by-typed-reachability.md) · [Observable Slice](observable-slice.md) · [Visibility Snapshot Equivalence](visibility-snapshot-equivalence.md) · [Visibility Snapshot Invariance](visibility-snapshot-invariance.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
