[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Commit Group Quotient

## 1. Executable groups

For a well-formed FlowGraph `F`, define:

```text
Q_exec(F)
```

as the finite family of CommitGroupIds whose mode is:

```text
Independent
Atomic
```

`NonCommitting` nodes belong to representation footprints but do not form
independent execution units.

## 2. Quotient dependency

For distinct executable groups `q` and `r`, write:

```text
q →_cg r
```

when there exists a dependency edge `e ∈ E_dep` such that:

```text
cg(tail(e)) = q
cg(head(e)) = r.
```

This is the **immediate quotient dependency**. It is witnessed by one edge and
is therefore not the causal order: two groups joined only through an
intermediate group are unrelated by `→_cg`.

The **quotient order** is its strict transitive closure:

```text
q <_cg r   iff   q →_cg+ r
```

The **commit-group quotient** is:

```text
F_cg = (Q_exec, <_cg).
```

By [FlowGraph Well-Formedness](flowgraph-well-formedness.md), `Q_exec` is finite and `<_cg` is a strict
partial order.

### 2.1 Comparability

Comparability in `F_cg` is always taken with respect to the quotient order. Two
executable groups `q` and `r` are **incomparable in `F_cg`** exactly when:

```text
neither q <_cg r nor r <_cg q.
```

Where an immediate relation is intended, `→_cg` is written explicitly. A
statement about incomparability never denies only the existence of a single
edge.

## 3. Internal edges

A dependency edge whose endpoints share one CommitGroupId is internal to that
semantic execution unit.

It may constrain validation or implementation order inside the group. It does
not permit partial semantic publication.

## 4. Predecessors and descendants

Define:

```text
ImmPred_cg(q) = { p | p →_cg q }
Pred_cg(q)    = { p | p <_cg q }
Desc_cg(q)    = { r | q <_cg r }.
```

`ImmPred_cg` collects immediate quotient predecessors and is the object to use
where one edge is meant.

`Pred_cg` and `Desc_cg` are taken under the quotient order and are mutually
converse: `p ∈ Pred_cg(q)` iff `q ∈ Desc_cg(p)`. The closure is strict, so no
group is its own predecessor or descendant.

## 5. No scheduler order

`F_cg` records semantic prerequisite order.

It does not impose an order between incomparable groups. A scheduler may choose
any ready incomparable group, subject to the execution-independence discipline.

---

**Declared prerequisites**

[FlowGraph](flowgraph.md) · [FlowGraph Well-Formedness](flowgraph-well-formedness.md) · [Realization Commit Groups](realization-commit-groups.md)

**Used as a prerequisite by**

[Aggregate Generator Projection](aggregate-generator-projection.md) · [Execution Completeness Conditions](execution-completeness-conditions.md) · [Execution Footprint and Independence](execution-footprint-and-independence.md) · [Failure Propagation Contract](failure-propagation-contract.md) · [Fair Termination for Total Problems](fair-termination-for-total-problems.md) · [Pipeline Independence Completeness](pipeline-independence-completeness.md) · [Planned Supply Order Redundancy](planned-supply-order-redundancy.md) · [Ready Commit Group](ready-commit-group.md) · [Realized Execution Problem](realized-execution-problem.md) · [Terminal Outcome Partition Invariance](terminal-outcome-partition-invariance.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
