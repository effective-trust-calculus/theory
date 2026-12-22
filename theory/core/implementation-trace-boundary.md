[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Implementation Trace Boundary

## 1. Implementation log

An implementation may emit:

```text
L_impl
```

containing timestamps, worker identities, queue operations, retries, lock events,
network messages, database records, debug data, and serialized semantic events.

`L_impl` is not the semantic execution trace.

## 2. Trace-faithful projection

A log is trace faithful when there exists a checked projection:

```text
pi_trace : L_impl -> T_sem
```

that recovers exactly the committed semantic events, sources, typed roles,
causal order, failure/blocking structure, and committed carrier/delivery facts.

## 3. Permitted variation

Different implementations may produce different logs while projecting to
causally equivalent semantic traces.

Differences may include:

```text
append order of independent events
batch boundaries
thread and process identities
retry and polling records
wall-clock timestamps
internal transaction protocol
```

## 4. Forbidden inference

A rich log is not automatically proof of semantic correctness.

The projection and its correspondence to the normative commit contracts must be
validated.

## 5. No hidden semantics

If an implementation-local event changes semantic state, it is not merely a log
entry. It must be represented as an admitted semantic input, effect, or failure
under current theory.

---

**Declared prerequisites**

[Execution Theory Boundary](execution-theory-boundary.md) · [Semantic Execution Trace](semantic-execution-trace.md)

**Used as a prerequisite by**

[ETC-Valid Executor](etc-valid-executor.md) · [Executor Implementation Substitutability](executor-implementation-substitutability.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
