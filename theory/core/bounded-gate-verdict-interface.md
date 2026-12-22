[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Bounded Gate Verdict Interface

## 1. Purpose

A Gate may depend on a witness, evaluator, oracle, policy engine, external
service, or internal proof procedure. The Gate-facing theory does not
internalize that mechanism merely by consulting it. It receives one bounded
declared-input verdict.

## 2. Query specification

A **Gate query specification** is:

```text
QuerySpec = (
  ObligationId,
  input_schema,
  verdict_schema,
  snapshot_policy,
  provenance_policy
)
```

`ObligationId` is a stable opaque reference. This definition does not expose the
obligation's full semantic content.

`verdict_schema` fixes the finite Gate-facing verdict-result schema. When that
schema exposes a reason coordinate, its value ranges over a finite
**verdict reason class** family declared by that schema. Absence of a reason
coordinate is itself part of the declared result shape; implementations may not
smuggle diagnostic text into the semantic result.

`provenance_policy` fixes the finite **verdict provenance class** family permitted
in the Gate-facing result. A verdict provenance class summarizes only the
provenance metadata that the query specification declares as result-visible. It
is not the underlying resource or capability provenance graph, does not expose a
hidden witness, and creates no authority.

### 2.1 Exact obligation-schema resolution

A verdict-interface interpretation supplies a finite semantic resolution on the
obligation identifiers admitted to its interaction domain:

```text
rho_obl : ObligationId partial-> ObligationSchema.
```

For every in-scope `ObligationId`, `rho_obl` fixes one exact obligation schema
`O`. A fixed verdict-interface snapshot fixes this resolution on every
`ObligationId` that it permits to be queried. Rebinding the same opaque
identifier to a semantically different schema is therefore a changed
verdict-interface snapshot, not implementation variation.

The resolution fixes the semantic referent only. It contains no evaluator
identity, host or process identity, proof-search machinery, cache state, or
scheduler choice. Fixing the referent also creates no body-bearing observation or
local availability; disclosure remains separately constrained by
[Gate Obligation Opacity](gate-obligation-opacity.md).

## 3. Declared query input

One query uses a finite tuple:

```text
q_in = (
  GateKey,
  ObligationId,
  SnapshotId,
  DeploymentSnapshotId where declared,
  declared witness or evidence references,
  declared public context fields,
  declared payload-binding metadata
)
```

Every verdict-relevant field must be declared by the query specification.

**QI-No-Fresh.** `q_in` contains no procedure-local fresh identifier. In
particular, `GateEvaluationId`, `BoundaryTxnPlanId`, reservation ids, and the
prospective crossing-name claim are allocated outside or after the query-input
surface and never occur in it. A future interface admitting such names must
instead prove verdict invariance under their typed renaming.

The interface may not branch on evaluator implementation identity, host or
process identity, query order, hidden cache state, undeclared policy or witness
internals, scheduler choice, or raw fresh spelling.


## 4. Declared query access closure and effective evaluator input view

`q_in` is the direct bounded descriptor. Let:

```text
O = rho_obl(ObligationId(q_in)).
```

The resolved obligation schema `O` and `QuerySpec.input_schema` jointly fix:

```text
which references may be dereferenced;
which resolver is used;
which fields or projections may be returned;
which payload material is available;
and the finite transitive lookup closure.
```

For one fixed query and snapshots, those rules determine a finite access-closed
**effective evaluator input view**:

```text
EvalView(q_in).
```

A conforming semantic evaluator may inspect only that view. Bundled but unbound
artifacts and undeclared ambient repository objects are not semantic inputs
merely because a host can technically access them. Undeclared host access is a
conformance or deployment violation; extensional verdict equality alone is not
a confidentiality theorem about the host.

## 5. Verdict domain

The foundational verdict domain is `YES | NO | UNKNOWN`. `YES` means the
declared evaluator returned its positive class for the fixed input. `NO` is the
negative class. `UNKNOWN` means the interface certified neither. An exception is
never silently converted to `YES`.

## 6. Verdict result

```text
VerdictResult = (
  verdict,
  verdict reason class where declared by verdict_schema,
  SnapshotId,
  DeploymentSnapshotId where declared,
  VerdictRef,
  verdict provenance class declared by provenance_policy
)
```

Every reason or provenance coordinate is therefore bounded by the fixed
`QuerySpec`, rather than by an open-ended diagnostic or ancestry object.
`VerdictRef` is an opaque stable reference. The result contains no arbitrary
witness, proof interior, or full provenance graph.

**Current Core admission domain.** At each reached issue the declared semantics must specify a unique §6 result up to §§9–10 stability and representation allowances. Only YES, NO and UNKNOWN resolve the query. A declared abort before verdict lies outside this domain. This condition concerns reached inputs and does not select an evaluator or require a host to respond. Terminating admission additionally requires finite resolution. A timeout can count only through a declared bounded non-success verdict satisfying the same stability and independence requirements.

## 7. Verdict is not authority

A verdict does not satisfy a capability requirement profile. Authority matching
must succeed independently under [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md).

## 8. Verdict is not obligation truth

`YES => obligation truth` is not part of this definition. A later
obligation-soundness theory may establish that implication for a particular
well-formed evaluator and obligation class.

## 9. Snapshot stability

Within one evaluation episode, repeated consultation of the same declared input,
`SnapshotId`, and declared `DeploymentSnapshotId` returns the same semantic result up to irrelevant
representation identity. A changed snapshot is a different input.

## 10. Query-order independence

For fixed semantic and deployment snapshots, one verdict may not depend on whether an unrelated Gate
was queried first. An adaptive fold may choose which Gates it reaches; every
reached result remains a function of its declared input.

## 11. Positive and non-positive classes

Only `YES` is positive. `NO` and `UNKNOWN` are non-positive for crossing
admission. A schema may retain a reason class but may not interpret `UNKNOWN` as
permission.

## 12. Minimality boundary

The interface may inspect, branch on, and record only the declared bounded
tuple. Intentional witness disclosure must be represented as a separate typed
projection or boundary payload. The verdict interface itself is not Observe.

## 13. Non-authority of evaluator identity

Changing the implementation that produces a verdict must not alter authority,
Gate identity, or payload permission when the declared verdict function is
unchanged. The evaluator is not a capability token or seventh generator.

## 14. Query interaction boundary

Logical issue of a Gate query is represented by [Logical Gate Query Occurrence](logical-gate-query-occurrence.md)
and the [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md), including occurrences from
probes later discarded.

That logical occurrence does not establish:

```text
external dispatch;
evaluator receipt;
billing;
rate-limit use;
logging;
or another operational consequence.
```

Those facts belong to [Gate Query Transport Realization](gate-query-transport-realization.md) and enter protected
comparison only through [Query Observation Policy](query-observation-policy.md).

The evaluator is not made an ETC locus merely by consultation. Query issue is
not current Typed Delivery, committed Visibility, Observe, or a seventh
generator.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Authority Conservation](authority-conservation.md) · [Locus](locus.md) · [Positive Evidence Stability](positive-evidence-stability.md)

**Used as a prerequisite by**

[Complete Admission Frame](complete-admission-frame.md) · [Current-Core Generator Support Realizability](current-core-generator-support-realizability.md) · [Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Execution-Closed Realized Problem](execution-closed-realized-problem.md) · [Fold Fresh-Name Equivariance](fold-fresh-name-equivariance.md) · [Gate Attestation](gate-attestation.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Schema](gate-schema.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Logical Gate Query Occurrence](logical-gate-query-occurrence.md) · [Obligation Evaluator](obligation-evaluator.md) · [Obligation Provability Frame](obligation-provability-frame.md) · [Obligation Truth Layers](obligation-truth-layers.md) · [Outbound Gate Query View Boundedness](outbound-gate-query-view-boundedness.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Sound Evaluator Construction](sound-evaluator-construction.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Verdict Interface Necessity](verdict-interface-necessity.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
