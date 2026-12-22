[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Executor Implementation Substitutability

## Statement

Two ETC-valid executors for the same execution-closed realized problem are
semantically substitutable at the Layer E boundary whenever the compared runs
terminate.

For execution-prepared, execution-closed, execution-total problems, the
termination qualification is automatic for the compared executions when each
is progress-fair and satisfies the step-sequence convention and finite-endpoint
restriction of [Fair Termination for Total Problems](fair-termination-for-total-problems.md). In particular,
implementation-only waiting is represented as stuttering and finite considered
executions end at semantic terminal states. This does not assert physical
completion or exclude interrupted prefixes from the execution model.

The observer-relative corollary additionally fixes:

```text
one lawful visibility interpretation P;
one finite Visibility Seed VisSeed;
one application/deployment visibility declaration family D_vis.
```

Only executions interpreted under those same visibility inputs are compared for
per-locus observable slices.

## Preserved boundary

At the Layer E boundary, substitution preserves:

```text
causal semantic trace class
final semantic state
commit-group terminal partition
failure and blocking meaning
```

Under the same fixed `P`, `VisSeed`, and `D_vis`, [Visibility Snapshot Invariance](visibility-snapshot-invariance.md) additionally preserves:

```text
per-locus observable slices.
```

## Permitted implementation differences

```text
single-threaded versus parallel execution
in-memory versus transactional storage
centralized versus distributed commit protocol
queue implementation
logging format
cache use
raw identifier spelling
```

## Log qualification

Different implementation logs are permitted. If a log is presented as semantic
evidence, its trace-faithful projection must be checked.

## No stronger claim

The corollary does not say implementations have equal performance, availability,
fault tolerance, operational logs, or side-channel behavior.

---

**Declared prerequisites**

[Execution Confluence](execution-confluence.md) · [Fair Termination for Total Problems](fair-termination-for-total-problems.md) · [Final Semantic State Equivalence](final-semantic-state-equivalence.md) · [Implementation Trace Boundary](implementation-trace-boundary.md) · [Visibility Snapshot Invariance](visibility-snapshot-invariance.md)

**Used as a prerequisite by**

None declared

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
