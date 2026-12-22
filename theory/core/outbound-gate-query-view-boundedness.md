[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Outbound Gate Query View Boundedness

## 1. Statement

For every well-formed Logical Gate Query Occurrence `q`, the evaluator-facing
semantic input is exactly the finite effective view determined by:

```text
QuerySpec.input_schema;
the exact resolved obligation schema;
SnapshotId and DeploymentSnapshotId where declared;
the exact evidence-use binding;
the fixed evidence and deployment snapshots;
and the declared reference resolvers and projections.
```

No evaluator-conforming realization may semantically inspect:

```text
an unbound evidence artifact;
an undeclared witness interior;
an undeclared payload field;
an unrelated repository object;
a procedure-local fresh identifier;
or another ambient host fact.
```

## 2. Direct descriptor and effective view

The direct query descriptor may contain opaque references. Boundedness concerns
both:

```text
DirectQ(q)
```

and the access closure:

```text
EvalView(q).
```

A syntactically small reference is not bounded if its resolver grants undeclared
ambient access.

## 3. Proof

[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) fixes the exact obligation-schema
resolution for the query, requires every verdict-relevant field to be declared,
enforces QI-No-Fresh, and defines the finite declared query access closure from
the resolved schema plus `QuerySpec.input_schema`.

[Obligation Evaluator](obligation-evaluator.md) supplies a closed pure total semantic evaluator and
requires it to consume only that access-closed effective view. Its declared
evidence frame excludes bundled-but-unbound artifacts from the evaluator's
semantic arguments.

The fixed snapshots and exact evidence-use binding therefore determine every
permitted resolver result. The effective view is finite, deterministic, and
contains no undeclared semantic input. Any host inspection outside that view is
a deployment or conformance violation rather than part of the ETC evaluator
term. □

## 4. Noninterference corollary

Changing only undeclared host state, unbound evidence, scheduler choice, hidden
cache state, or raw fresh-name spelling cannot change the semantic verdict of a
conforming evaluator.

## 5. Scope

The theorem does not claim protection against undeclared physical channels such
as exact timing, packet fragmentation, traffic analysis, power use, or covert
host behavior. Such channels require an explicit deployment abstraction and
Query Observation Policy.

---

**Declared prerequisites**

[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Logical Gate Query Occurrence](logical-gate-query-occurrence.md) · [Obligation Evaluator](obligation-evaluator.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

**Used as a prerequisite by**

[Gate Query Transport Realization](gate-query-transport-realization.md) · [Query Observation Policy](query-observation-policy.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
