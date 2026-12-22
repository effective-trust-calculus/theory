[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Obligation Truth Layers

## 1. The four layers

For obligation schema `O`, declared query context `q`, witness `w`, evaluator
`W`, Gate evaluation occurrence `ε`, and attestation `a`:

```text
OblTrue(O,q)          obligation semantics
WitValid(w,O,q)       witness semantics
W(w,q) = YES          evaluator verdict semantics
Attests(a,ε)          committed Gate-attestation event semantics
```

These are distinct predicates over distinct objects.

## 2. Obligation sovereignty

`OblTrue(O,q)` is fixed by the obligation schema. It is not defined by:

```text
the evaluator's answer;
the witness artifact;
the attestation record;
the deployment's willingness to approve a premise.
```

The schema also fixes `WitValid`, including every typed evidence and
attestation-reliance requirement. The evaluator checks those semantics; it may
not rewrite them.

## 3. The one-way ladder

A complete soundness route has the form:

```text
Attests(a,ε)
  -> Verdict(ε) = YES
  -> WitValid(wε,Oε,qε)
  -> OblTrue(Oε,qε)
```

The first implication is a committed-crossing fact. The second requires only
the positive direction of witness faithfulness, defined in §3.1. The third
requires a derivable or certified obligation soundness bridge.

## 3.1 Strength of the second arrow

The second arrow needs only:

```text
YesWitnessSound(W,O) := ∀ w q. W(w,q)=YES -> WitValid(w,O,q)
```

which is the left-to-right half of `WitnessFaithful` as defined by
[Evaluator Soundness Classes](evaluator-soundness-classes.md) §1. The right-to-left half — every valid witness
receives `YES` — is a completeness property. It is required for constructing a
faithful deciding evaluator; it is not required for the ladder.

Three distinct strengths are therefore available, and §3 uses the weakest:

```text
YesWitnessSound    YES implies witness validity;
WitnessFaithful    YES iff witness validity;
faithful deciding  WitnessFaithful and never UNKNOWN.
```

[Staged Attestation Groundedness](staged-attestation-groundedness.md) hypothesis `H-E` already assumes only
`YesWitnessSound`. This section removes the mismatch between that hypothesis and
the prose above it; no theorem changes.

An evaluator satisfying only `YesWitnessSound` may return `NO` or `UNKNOWN` on a
valid witness. Both are non-positive for crossing admission under
[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) §11. Replacing `WitnessFaithful` by
`YesWitnessSound` as the theorem hypothesis does not change Gate admission for
a fixed evaluator result; it removes only an unnecessary completeness
assumption from the soundness proof.

## 3.2 No automatic reversal

None of the arrows reverses automatically:

```text
OblTrue does not imply that a witness was presented;
WitValid does not imply that an evaluator ran;
YES does not by itself imply truth;
truth does not imply that a Gate crossing committed or an attestation exists.
```

## 4. Declared query context

Every truth and witness predicate ranges only over the declared, snapshot-bound
query record. Verdict-relevant ambient process state, hidden cache state,
implementation identity, and undeclared deployment state are absent.

A deployment-relative obligation uses a declared `DeploymentSnapshotId`; the
semantic relation resolves that reference to an immutable configuration. The
full configuration need not be disclosed to the evaluator.

## 5. Attestations

A Gate Attestation is a bounded Observation Artifact whose historical source is designated exactly by its upstream `Src(a)` anchor. Its source evaluation is recovered through the source record's `GateEvaluationRef`, never by a bare `GateEvaluationId` or `AttestationId` lookup.

The artifact may also carry immutable bounded `reliance_provenance(a)` metadata fixed by its production schema. That metadata may be a declared input to a later slot-relative acceptance policy, but it is not source provenance, obligation truth, or authority.

The four truth/evidence layers remain distinct:

```text
OblTrue(O,q)
WitValid(w,O,q)
verdict/evaluator result
Gate Attestation / bounded observation evidence.
```

An attestation can support a declared witness predicate or acceptance test only through the explicit evidence/attestation-binding interface. Neither exact source designation nor acceptance of the artifact collapses the one-way truth ladder.

## 6. Non-authority

A positive verdict or attestation may justify an obligation premise when the
relevant soundness theorem applies. Neither object satisfies a capability
requirement or creates authority. Authority-before-query and Gate-local
capability matching remain separate admission conditions.

## 7. Scope

Definitions only. Evaluator construction is [Sound Evaluator Construction](sound-evaluator-construction.md).
Attestation typing is [Typed Attestation Requirement](typed-attestation-requirement.md). Compositional truth is
[Staged Attestation Groundedness](staged-attestation-groundedness.md).

---

**Declared prerequisites**

[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Episode Scope](episode-scope.md) · [Gate Attestation](gate-attestation.md) · [Gate Evaluation Occurrence](gate-evaluation-occurrence.md) · [Gate Obligation Opacity](gate-obligation-opacity.md)

**Used as a prerequisite by**

[Deployment Certification](deployment-certification.md) · [Evaluator Soundness Classes](evaluator-soundness-classes.md) · [Obligation Evaluator](obligation-evaluator.md) · [Sound Evaluator Construction](sound-evaluator-construction.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md) · [Typed Attestation Requirement](typed-attestation-requirement.md) · [Verdict Interface Necessity](verdict-interface-necessity.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
