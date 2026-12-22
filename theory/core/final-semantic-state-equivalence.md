[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Final Semantic State Equivalence

## Statement

For any two terminating ETC-valid executions of the same execution-closed
problem:

```text
Sigma_final^1 ~= Sigma_final^2
```

under the typed fresh-name isomorphism induced by their causally equivalent
semantic traces.

## Proof

> **Proof**
> Both runs begin from the same `Sigma_0`. [Execution Confluence](execution-confluence.md) supplies the
> same typed successful and failure event bundles with the same causal
> dependencies. Each bundle's state update is fixed by its commit contract.
> Independent updates commute, and the terminal group partition is identical.
> Replaying either equivalent causal trace therefore yields typed-equivalent
> resource, capability, authority, observation, crossing, delivery, and failure
> state. □

### Exact manifest-bearing DC component (M-EXACT)

The committed `DC` component contains full `Disc(χ)` values. When one such
value includes `Manifest_χ` with an exact `RecordPlanRef(b,j)` source, the
final-state correspondence preserves the same retained member-to-slot binding
under the **same** confluence-induced typed event/result correspondence used
for Observation, crossing and delivery state. For this one fixed `X`, `b` and
the retained plan-member assignment are fixed; the final-state isomorphism
cannot exchange `j` for another equally typed record or forget the reference.

This follows by replay of the corresponding complete successful event bundles;
it does not make the source reference public or assert Base/availability. It
also does not define a new cross-Pattern comparison or a new independent
renaming of structural plan keys. The source-content clarification uses the coordinated M-EXACT and
M-COMMIT contracts for the same fixed execution problem.

The committed DeliveryCommitment state is preserved in the same way: the item
citation in `boundary_refs` ([Typed Delivery](typed-delivery.md) §7.1) is the closed source of its
plan and follows the same correspondence as the manifest source reference; the
final-state isomorphism cannot exchange one record member for another or
rewrite a slot-qualified `BoundArtifact` citation.

## Boundary

Equivalent final state does not imply identical implementation memory, logs,
queue state, or runtime resource usage.

---

**Declared prerequisites**

[Execution Confluence](execution-confluence.md) · [Semantic Commit Step](semantic-commit-step.md) · [Terminal Outcome Partition Invariance](terminal-outcome-partition-invariance.md)

**Used as a prerequisite by**

[Executor Implementation Substitutability](executor-implementation-substitutability.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
