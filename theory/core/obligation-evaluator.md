[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Obligation Evaluator

## 1. Semantic evaluator

For obligation schema `O`, an **obligation evaluator** is a closed pure total
term:

```text
W_O : Witness_O × QueryContext_O -> {YES, NO, UNKNOWN}
```

of `L_ETC¹`.

Closed means that every semantic input occurs in the declared arguments. Pure
means the result has no hidden state mutation and is extensionally determined
by those arguments. Total means every well-typed declared input receives one
verdict.

## 2. Declared evidence frame

`QueryContext_O` contains only fields declared by the obligation schema and
Gate query specification, including where applicable:

```text
GateKey and ObligationId;
SnapshotId;
DeploymentSnapshotId;
declared public context fields;
declared witness and evidence references;
payload-binding metadata;
the exact evidence-use binding map for accepted evidence slots.
```

`DeploymentSnapshotId` is an explicit semantic field when the obligation is
bound to deployment-relative facts. It is absent by schema when no deployment
snapshot is used.

## 3. Consuming the declared access-closed view

For a query whose `ObligationId` resolves to schema `O`, the
[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) fixes the declared query access closure and
effective evaluator input view from `O`, `QuerySpec.input_schema`, and the fixed
query snapshots.

Write the corresponding evaluator-side presentation as:

```text
EvalView_O(w,q).
```

`W_O` may consume only that access-closed semantic view. The view may be derived
or materialized with a coherence proof, but the evaluator does not get to expand
its own semantic input surface. Bundled but unbound artifacts and undeclared
ambient repository objects are not semantic inputs merely because a host can
technically access them.

A host that inspects material outside `EvalView_O` may still return the same
extensional verdict, but it violates the declared access or deployment contract.
Verdict extensionality alone is not a confidentiality theorem about the host.

## 4. Verdict meaning

`YES` is the evaluator's positive class. `NO` is its negative class.
`UNKNOWN` certifies neither. No exception, timeout, cache miss, parser failure,
or host fault may be silently converted to `YES`.

The definition supplies no truth theorem. `YES -> WitValid` and
`YES -> OblTrue` require the hypotheses of [Evaluator Soundness Classes](evaluator-soundness-classes.md) and
[Sound Evaluator Construction](sound-evaluator-construction.md).

## 5. Host conformance

A host implementation `H` conforms to `W_O` during an episode iff:

```text
for every declared input x reached in the episode,
  H(x) = W_O(x);

repeated evaluation of the same x and snapshot
  yields the same semantic verdict result.
```

Representation identity, process identity, logging, and internal proof
machinery are irrelevant when this extensional equality holds.

A deterministic declared fault wrapper that maps named failures to `UNKNOWN`
may conform to a correspondingly defined semantic term. An ambient or unstable
wrapper does not.

## 6. Non-authority and privacy

The evaluator is not a capability, Gate, resource, or generator. Its identity
cannot satisfy an authority profile or change a transfer permission. Querying it
does not authorize disclosure beyond the declared query surface.

The evaluator may process rich evidence outside Layer K, but Layer K receives
only the bounded verdict and provenance result of the
[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md).

## 7. Scope

This note defines the evaluator object and conformance only. It does not assert
that an evaluator is faithful, decisive, complete, or truth-sound.

---

**Declared prerequisites**

[Authority Conservation](authority-conservation.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Obligation Provability Frame](obligation-provability-frame.md) · [Obligation Truth Layers](obligation-truth-layers.md) · [Witness Boundary Minimality](witness-boundary-minimality.md)

**Used as a prerequisite by**

[Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Evaluator Soundness Classes](evaluator-soundness-classes.md) · [Gate Query Transport Realization](gate-query-transport-realization.md) · [Logical Gate Query Occurrence](logical-gate-query-occurrence.md) · [Outbound Gate Query View Boundedness](outbound-gate-query-view-boundedness.md) · [Sound Evaluator Construction](sound-evaluator-construction.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
