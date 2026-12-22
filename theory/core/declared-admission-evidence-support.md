[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Declared Admission Evidence Support

## 1. Purpose

Layer K may evaluate declared non-authority predicates over explicit evidence.
That does not make admission evidence support a special case of post-commit
visibility.

This definition separates:

```text
EvidenceSupport_F
  which evidence artifacts one fixed admission frame permits one candidate to
  cite at one declared evidence-use slot;

Avail_P,VS
  which semantic views are locally available under one commit-closed Visibility
  Snapshot.
```

The two relations have different inputs, different temporal positions, and
different semantic jobs.

This definition fixes the evidence component of an admission frame abstractly.
[Complete Admission Frame](complete-admission-frame.md) is the note that binds that component into the
fixed frame `F` consumed by the fold, and therefore depends on this definition.
References to the Complete Admission Frame below are cross-references in that
direction, not premises of this note.

## 2. Admission evidence artifact

An **admission evidence artifact** is one finite identity-bearing object admitted
to the evidence vocabulary of one fixed admission frame.

The current theory permits at least the abstract artifact classes:

```text
Observation
Attestation
Verdict
```

A profile or implementation may refine those classes. The artifact remains
separate from:

```text
a capability token;
a resource input;
a Semantic View;
a DeliveryCommitment;
a proof that its payload is true.
```

## 3. Evidence snapshot

For one fixed admission frame `F`, the evidence snapshot is:

```text
EvidenceSnapshot_F = (Artifacts_F, EvidenceSupport_F)
```

where `Artifacts_F` is a finite family of evidence artifacts and
`EvidenceSupport_F` is a finite declared support relation.

For artifact `e`, candidate position `p`, candidate locus `lambda`, and declared
evidence-use slot `u`, write:

```text
EvidenceSupport_F(e,p,lambda,u).
```

The judgment means:

> The fixed admission frame permits candidate `(p,lambda)` to cite artifact `e`
> while evaluating evidence-use slot `u`.

It does not yet say that `e` satisfies the predicate declared at `u`.

At this level `p` is an opaque candidate-position index. The support relation is
indexed by a position; it does not presuppose the Pattern-level identity theory
that fixes what positions are. That identity is fixed downstream by
[Pattern Structural Identity](pattern-structural-identity.md), which sits above this definition in the
dependency order.

## 4. Predicate satisfaction

Let `Pred_u` be the finite predicate declared at evidence-use slot `u`.
A selected evidence-use witness requires both:

```text
EvidenceSupport_F(e,p,lambda,u)
Pred_u(e) = true.
```

The predicate separately checks its declared:

```text
accepted artifact class;
source restriction;
polarity;
snapshot semantics;
payload condition.
```

Locus equality, locus prefixhood, graph reachability, shared source identity, or
mere membership in `Artifacts_F` does not establish support.

## 5. Support declarations

A support declaration fixes at least:

```text
artifact identity;
candidate position or declared candidate family;
candidate locus or declared locus family;
evidence-use slot;
episode and snapshot identity;
source classification needed to interpret the artifact;
provenance of the support declaration.
```

A support declaration is a frame input. It is not created by the candidate that
consumes it.

## 6. Evidence import

A frame constructor may import an artifact from prior committed history through
an explicit **evidence import witness**.

Such a witness establishes that the exact artifact, or one declared carried
representation of it, is placed in `Artifacts_F` and receives one finite family
of support declarations.

The import may cite a prior committed Observation Artifact, attestation, verdict,
carry record, or visibility witness. The import itself remains a separate
frame-construction act.

Therefore neither implication is automatic:

```text
Avail_P,VS(v,lambda)
  does not imply
EvidenceSupport_F(e,p,lambda,u);

EvidenceSupport_F(e,p,lambda,u)
  does not imply
Avail_P,VS(v,lambda).
```

A later frame may deliberately import something a locus previously learned. It
may not identify learning with admissibility evidence by default.

## 7. Transaction-local support

During one accepted Gate transaction probe, the fold may extend the guarded
body's transaction-local frame with exact evidence artifacts and support facts
provided by the declared transaction interface.

Every such fact is transaction-local:

```text
it may be cited only by covered body candidates;
it must preserve the declared artifact identity and source role;
it does not become globally committed evidence;
it disappears if the Gate probe is discarded.
```

Transaction-local support is not a Typed Delivery and does not create a
Visibility Snapshot fact.

## 8. Fixed-frame discipline

For one fold invocation, `EvidenceSupport_F` is fixed except for a bounded
transaction-local extension whose scope is already declared by the Gate
transaction probe.

Layer K may not obtain support by consulting:

```text
future Layer R realization;
future Layer E state or trace;
the Visibility Snapshot produced after the episode;
an implementation log;
a renderer or diagnostic report.
```

This excludes same-episode feedback from commitment or visibility into
admission.

## 9. Support-preserving extension

Fix one candidate `x` at position `p` and locus `lambda`, one evidence-use slot
`u`, and one declared positive predicate `q_u`. Let `E` and `E'` be evidence
snapshots interpreted under otherwise identical admission-frame inputs.

Write:

```text
E <=support E'
```

when all of the following hold.

### 9.1 Preserved positive witness

`E'` retains every artifact and every
`EvidenceSupport_F(e,p,lambda,u)` declaration used by one successful witness for
`q_u` in `E`. Artifact identity, artifact origin, source or import reference,
and snapshot identity are preserved.

### 9.2 Fixed evaluation parameters

The comparison holds fixed:

```text
structural proposal and candidate identity;
candidate position and locus;
evidence-use slot;
predicate meaning and polarity;
trust roots;
obligation identity;
revocation epoch;
expiry interpretation;
evaluation and evidence snapshot identity;
presenting locus when applicable;
authority context;
resource frame;
source policy and support policy relevant to the predicate;
ordered-Choice comparison inputs.
```

A change to any listed parameter is a different evaluation setting, not an
extension under `<=support`.

### 9.3 Permitted additions

`E'` may add other finite artifacts or support declarations whose classes,
sources, snapshot semantics, and support policies are compatible with the fixed
frame and predicate vocabulary.

### 9.4 Excluded additions

The added material may not:

```text
revoke an earlier credential;
prove expiry under the fixed expiry interpretation;
introduce a declared contradiction relevant to the predicate;
change a trust root;
change obligation identity or obligation semantics;
change the oracle, evaluation, or evidence snapshot identity;
change the candidate or evidence-use slot;
change a source or support policy relevant to the predicate;
change an ordered-Choice branch comparison.
```

The fixed-parameter conditions and the material exclusions are distinct. For
example, holding the revocation epoch fixed is not implied by rejecting a new
revocation artifact, and holding obligation identity fixed is not implied by
rejecting evidence that changes obligation semantics.

This definition is complete in this note. [Positive Evidence Stability](positive-evidence-stability.md)
quantifies over `<=support`; it does not add conditions to the relation.

## 10. Evidence use

A committed admission result may record an `EvidenceUse` binding from slot `u`
to artifact `e` only when the corresponding support and predicate judgments held
in the fixed frame used for admission.

The binding preserves:

```text
artifact identity;
artifact origin;
source or import reference;
snapshot identity;
candidate and slot identity.
```

Recording evidence use does not create authority, a new Observation Artifact, a
Base fact, or a DeliveryCommitment.

## 11. Structural path non-rule

Structural locus-prefix containment may be used inside an explicit support
policy, but it is never itself a support rule.

In particular:

```text
locus(e) is a prefix of lambda
```

does not imply:

```text
EvidenceSupport_F(e,p,lambda,u).
```

A frame may explicitly declare support to a descendant, ancestor, sibling, or
unrelated locus when its evidence policy permits. The declaration, not the path
shape, is the semantic fact.

## 12. Evidence is not authority or visibility

Declared evidence support does not:

```text
add a capability to the local authority context;
reserve or discharge a capability;
make a resource locally usable;
publish an Observation Artifact;
deliver a Semantic View;
prove the evidence payload true.
```

It supplies one bounded non-authority input to Layer K admission.

## 13. Same-protocol historical-attestation import witness

When a fixed evidence snapshot admits a Gate-attestation-role Observation Artifact originating in an earlier concrete episode `E_i` of the same [Frozen Episode Protocol](frozen-episode-protocol.md), the import/support construction must carry an exact witness of that source protocol episode together with the exact artifact identity.

The witness is not reconstructed from `ObservationId`, `AttestationId`, `EpisodeId`, `GateEvaluationId`, or record spelling. It is supplied by the lawful carry/import route that placed the historical artifact in `Artifacts_F`.

A later admission frame may cite the artifact only within its immutable generic `episode_scope_P` and only where the candidate/slot support predicate holds. Historical addressability does not widen either scope.

---

**Declared prerequisites**

[Episode Scope](episode-scope.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md) · [Locus](locus.md)

**Used as a prerequisite by**

[Action Occurrence](action-occurrence.md) · [ActionSpec Semantic Contract](actionspec-semantic-contract.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Complete Admission Frame](complete-admission-frame.md) · [Frozen Episode Protocol](frozen-episode-protocol.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Positive Evidence Stability](positive-evidence-stability.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
