[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Execution Strategy

## 1. Semantic strategy

An execution strategy for `X` selects one ready executable group from each
nonterminal semantic executor state:

```text
S_X : S_E partial-> Q_exec(F).
```

Whenever `S_X(S_E) = q`, the selection must satisfy:

```text
Ready_X(S_E,q).
```

The strategy chooses among the derived ready frontier. It does not mutate
`S_E`, create a stored `Ready` status, or redefine readiness. If no group is
ready, the semantic run is terminal after the fixed failure closure has been
applied.

## 2. Sequential semantic presentation

The normative step relation is presented one commit group at a time.

This does not forbid implementation parallelism. A parallel runtime step is valid
when its selected groups form a jointly executable family and its result admits a
serialization into valid semantic commit steps.

## 3. Strategy freedom

A strategy may vary:

```text
which ready independent group is selected first
how independent work is batched
which worker performs an implementation action
```

It may not vary:

```text
commit contracts
readiness
failure propagation
semantic transition results
causal trace order
fresh-name support
```

## 4. Progress fairness

A strategy is progress-fair when it does not permit infinite implementation-only
activity while a semantic group remains continuously ready.

For finite total problems, this condition supports the termination theorem.

## 5. No semantic scheduler order

Choosing `q` before an independent `r` does not create:

```text
q ≺ r
```

in the semantic trace unless a declared semantic dependency or event-local order
requires it.

---

**Declared prerequisites**

[Execution Footprint and Independence](execution-footprint-and-independence.md) · [Ready Commit Group](ready-commit-group.md) · [Semantic Executor State](semantic-executor-state.md)

**Used as a prerequisite by**

[ETC-Valid Executor](etc-valid-executor.md) · [Fair Termination for Total Problems](fair-termination-for-total-problems.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
