[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)

# Gate Evaluation Occurrence

## 1. Purpose

A static Gate schema may be reached many times. Each bounded attempt to evaluate
it has its own dynamic identity, complete modeled input, and exact evidence-use
binding.

That object is a **Gate Evaluation Occurrence**.

## 2. Dynamic identity

The caller supplies one fixed episode scope:

```text
η : EpisodeId
```

and allocates one fresh local evaluation name inside that scope:

```text
e : GateEvaluationId[η].
```

The persistent **Gate evaluation reference** is:

```text
ε̂ : GateEvaluationRef
ε̂ = (η,e).
```

`episode(ε̂)=η` and `local_eval_id(ε̂)=e` are projections. There is no semantic operation `episode(e)` on a bare cross-episode `GateEvaluationId`.

`GateEvaluationRef` is a scoped reference to one Gate Evaluation Occurrence, not a second occurrence identity. It grants no authority and carries no hidden witness content.

## 3. Authority-before-query rule

Let `A_g⁻` and `A_g⁺` be the presenting- and receiving-side local admission comparison views. A Gate verdict may be queried only after:

```text
Γ_λ⁻ ⊨adm[A_g⁻] Req⁻(g)
Γ_λ⁺ ⊨adm[A_g⁺] Req⁺(g)
```

and all other pre-query structural conditions succeed.

If either local authority profile is unsatisfied:

```text
no Gate Evaluation Occurrence is prepared;
no evaluator query is issued;
no verdict artifact is requested;
no boundary crossing occurs.
```

This prevents a query surface from becoming a side channel available without
boundary authority.

## 4. Coordinated local admission

Gate evaluation is a finite coordinated proposal under
[Generic Capability-Grounded Admission](generic-capability-grounded-admission.md). It contains at least:

```text
one presenting-side local admission component at λ⁻
one receiving-side local admission component at λ⁺
one coordination contract
```

Each side is matched against its own local capability context. No unlocated
global capability bag is formed.

## 5. Prepared evaluation contract

After both sides admit and all pre-query conditions succeed, the procedure may
publish one prepared contract:

```text
GateEvalContract(ε̂) = (
  ε̂,
  GateKey(g),
  λ⁻,
  λ⁺,
  μ⁻_ε,
  μ⁺_ε,
  Foot⁻_ε,
  Foot⁺_ε,
  QueryInput_ε,
  SnapshotId_ε,
  DeploymentSnapshotId_ε where declared,
  EvidenceUseMap_ε,
  β_xfer^plan,
  fresh planned names,
  RecordPlan_ε
)
```

Within this note, `ε` denotes the local name `e` of §2 in the fixed
episode `η`. A field subscript `ε` (or `epsilon`) identifies the field
of this evaluation in that context. In particular, `EvidenceUseMap_ε`
in the tuple is the same field written `EvidenceUseMap_ε̂` in §7.
These subscripts do not authorize lookup by a bare local name across
episodes.

The two authority footprints are reserved exclusively. Every ownable capability
transfer claim induced by `beta_xfer^plan` must be jointly compatible with those
footprints and with the incoming staged claims before the prepared contract may
be retained; in particular, one live token cannot simultaneously serve a Gate
authority reservation and an ownable transfer claim. Preparation creates no
`Disc` and commits no payload.

**Preparation-field closure (formation obligations open).** `RecordPlan_ε` is an immutable finite **pre-query record-declaration blueprint**, carried by the prepared Gate evaluation contract. Its declared data are the Gate's static side-record schema members and their schema-local member keys, side/producer roles, exact artifact-view declarations, declared classification names and labels, declared origin and episode-scope modes, and other static fields of the record-production contract as formed before the query. The profile's bounded static interpretation may be referred to by its fixed `VProfileRef(P_K)`. This blueprint is *not* `StructuralRecordPlan_b`, an allocated `RecordPlanRef(b,j)`, a post-YES `GateRecordObsPlan_b(j)`, a committed Observation, a delivery source, or any evidence of committed availability. It cannot manufacture `BoundaryTxnPlanId b`, prospective record identities or post-YES closure values. Separately prepared `fresh planned names` retain their existing source and ownership; copying a record blueprint does not create an extra fresh claim.

**Carry versus decision read.** `RecordPlan_ε` may be retained as a contract field without being a pre-query **decision input**. A pre-query `Cond(g)` or `QuerySpec(g)` may read only a statically declared well-staged projection of this blueprint, and every such projection must appear among the corresponding authorized decision/read or query-input components of `PreGate`. No pre-query generic source-match operation may inspect the remaining fields merely because they are carried. Subsequent full record-plan construction and `G2` remain post-YES. Any implementation that branches before query on undeclared blueprint contents is outside this decision-read rule.

**Proof status.** This clause fixes a *formation interface*, not a construction theorem. Source-to-blueprint exactness, an exhaustive member census, and compatibility with existing `RecordPlan_ε` users remain open proof obligations. They condition any claim that a concrete prepared contract conforms to this interface.



**Current-Core prepared-plan identity.** As part of the pre-query preparation under Canonical Lifting Fold §7.1, and before publication of a prepared Gate evaluation contract, prepare one exact typed `b : BoundaryTxnPlanId` as the **evaluation-owned planned name** of the prospective boundary transaction. This is required for **every current-Core Gate**, including Gates with `Xfer(g)=∅` and Gates without resource Relocate slots. For the current supported Gate schema, the contract's complete preparation-time `fresh planned names` family is exactly `{b}`. The Gate evaluation name `e` is allocated separately as the evaluation's identity and is **not** a member of that family. No record blueprint, future body contract, post-YES delivery member, or `GateProspectiveIds(b)` member is a second source of `b`.

`b` is a structural **plan key** fixed during preparation, not yet an admitted `BoundaryTxnPlan(b)`; its use in a provisional `RootSeed_g` or scope does not assert transaction-plan closure or crossing. The prepared contract grounds the one staged fresh claim on `b`. Only a successful full Gate admission forms and retains the actual `BoundaryTxnPlan(b)`. Abort discards its ordinary staged claim and plan, without revoking the already issued evaluation/query occurrence. Global issued-`e` non-reuse is a separately owned query-identity obligation (still open in general; see [Parallel Query Evaluation Schedule](parallel-query-evaluation-schedule.md) §4.2), not inferred from `b`.

This singleton rule closes the current Core's generic prepared-name field; a future additional prepared member requires an explicit formation owner, structural origin and typed transport rule. In Parallel probes, separately preparable names remain subject to general-Core selected-family freshness/joint capacity discipline (still open in general; see [Parallel Bundle Determinacy](parallel-bundle-determinacy.md) §3). No unlimited supply assumption follows.
## 6. Fixed query input

`QueryInput_ε` is a complete instance of `QuerySpec(g)`. It fixes every
semantic input permitted to affect the verdict.

The query may not later add:

```text
new witness handles
new payload bindings
new obligation identity
new trust roots
new ambient implementation facts
```

without creating a different evaluation occurrence.

## 7. Exact evidence-use binding

When an obligation may rely on one of several matching evidence artifacts, the
accepted witness contains an explicit typed binding map:

```text
EvidenceUseMap_ε̂ : EvidenceUseSlot(g) -> Artifacts_F
```

For every evidence slot, the map binds the slot directly to the exact identity-bearing semantic evidence artifact fixed in `Artifacts_F`. For attestation requirements, the attestation-specific binding is the typed restriction of this one generic map; no second resolver or identifier-only map exists. The evaluator checks this
map; it does not choose an unrecorded witness internally.

Two witness packages containing the same artifact multiset but different
binding maps are different declared evaluation inputs when the distinction can
change semantic reliance.

The map is retained in the staged ledger's `EvidenceUses` with the same exact artifact referents. Bundled-but-unbound artifacts are not relied upon. No later layer may recover a referent by re-resolving an artifact identifier.

## 8. Planned transfer binding

```text
β_xfer^plan
```

binds every declared transfer slot to the typed transfer-source form and planned
receiving role permitted by [Boundary Transfer Contract](boundary-transfer-contract.md) §7. Every ownable
`Relocate` / `Derive` source is exact before query and carries the exact transfer
claim required there; that claim is distinct from `Foot^-_epsilon` and
`Foot^+_epsilon` authority reservations.

A `Deliver` slot whose source is produced only by the guarded body or by the
transaction's bounded record plan may retain a structurally exact planned source
role at this stage. The prepared evaluation does not invent the future
`ActionOccurrenceId`, record identity, closed delivery source, or
`DeliveryDeclarationId`. Those are closed only after the body fully admits when
the [Boundary Transaction Envelope](boundary-transaction-envelope.md) is constructed.

No source ownership, committed support, DeliveryCommitment, destination
availability, capability context, or projection scope changes merely because the
planned transfer binding exists.

## 9. Query cardinality

One Gate Evaluation Occurrence issues at most one semantic query under its fixed
input, SnapshotId, and declared DeploymentSnapshotId.

An implementation may retry transport internally only if the retries are
semantically one query and cannot alter the result. Several semantically
distinct attempts require distinct evaluation occurrences.

## 10. Evaluation states

The minimum state machine is:

```text
Prepared
Queried(YES)
Queried(NO)
Queried(UNKNOWN)
Accepted
Refused
Aborted
```

with:

```text
Prepared -> Queried(v)
Queried(YES) -> Accepted or Aborted
Queried(NO) -> Refused
Queried(UNKNOWN) -> Refused
Accepted -> Aborted   (post-YES body, source-closure, G1/G2 or envelope failure)
```

`Accepted` is **provisional evaluation acceptance** after the single YES
query and the admitted pre-query authorization/binding checks. It licenses
the isolated two-locus Gate transaction frame and child probes; it
is not complete Gate-plan retention or a committed crossing. An evaluation
that remains `Accepted` on the successful K branch is associated with a
fully validated retained Gate transaction, but acceptance alone supplies no
such result. This distinction does not add another query or evaluation ID.

## 11. Acceptance conditions

An evaluation may enter provisional `Accepted` only when:

```text
verdict = YES;
pre-query authority matches remain valid and reserved;
pre-query evidence-use bindings remain valid;
prepared transfer bindings and ownable capability transfer claims remain
  well-typed, valid and exclusive under their pre-query read rules;
prepared fresh-name reservations remain collision-free;
pre-query conservation/ownership and scoped-local admission prerequisites
  remain satisfiable.
```

Full guarded-body admission, unique post-YES Deliver-source closure, the
post-YES item and source checks, manifest binding and complete envelope
validity are **subsequent K-retention conditions**, owned by the fold and the
transaction-plan owner rather than by this note. They cannot be predicates for entering early `Accepted`, since
contained child probes may need the transaction-local frame licensed by
that state. They remain mandatory before the Gate transaction can be
retained; a stale/invalidated reservation or source mismatch causes abort,
not silent success. No future crossing, record or delivery is used as
pre-query evidence.



The fresh planned name `b` prepared in §5 is collision-free and still associated with this same Gate evaluation when provisional `Accepted` is entered. Its existence is a preparation/acceptance fact, not a result of the completed guarded body.
## 12. Refusal and abort

`NO` and `UNKNOWN` enter `Refused`. Refusal creates no crossing or successful
payload effect and releases provisional authority reservations and transfer
claims under their declared noncommit policies. Authority-reservation release
obeys [Linear Use Discipline](linear-use-discipline.md); a transfer claim is removed as staging
exclusivity without changing committed capability use state or ownership.

An evaluation may abort either immediately after `Queried(YES)` or from
provisional `Accepted`, because of guarded-body residual, post-YES source
closure/G1/G2 failure, manifest/envelope validation failure, invalidated
reservation, fresh-name conflict, represented implementation failure, or
explicit cancellation. A post-acceptance abort discards the isolated child
ledger and all provisional transaction-local claims and bindings under their
existing noncommit rules, without revoking the fact or immutable name of the
Gate evaluation/query that occurred. It retains the exact query/evaluation
reference for the Gate-local non-success projection and records the actual
reason and final `Discarded` disposition under §16. No successful boundary,
record, delivery, authority or crossing effect is published, and no second
query is issued. Abort contributes no successful boundary effect.

**Canonical routing.** With the §11 checks established before issue, the canonical query step changes none of their inputs or reservations. The issued e remains the anchor of this evaluation. On YES the evaluation enters provisional acceptance. A body residual gives `GuardedBodyResidual`. After full body admission, failures of Deliver closure, manifest, required plan-claim formation, G1, G2 or envelope validation, including an exclusivity failure within envelope validation, give `BoundaryEnvelopeValidationFailure`. Multiple failed envelope checks have that same role. There is no independent reservation-changing step on this path.

`PostVerdictReservationInvalidation` remains the label for an actual invalidation in a contract admitting that transition. It is unreachable on the canonical path just described. An alternative procedure still owes a role determined by its contract. No discretionary cancellation or pre-verdict abort completes the current Core judgment.

## 13. Evaluation determinism

For one fixed complete modeled evaluation input, valid procedures must agree on:

```text
whether a prepared contract exists
which local capability matches are selected
which payload bindings are staged
which evidence-use map is retained
which declared query input is issued
if issued, the bounded verdict and any schema-declared reason class for the fixed snapshots
the terminal evaluation state Accepted, Refused, or Aborted (a provisional
  Accepted later left by Accepted -> Aborted is not a terminal outcome)
the isomorphism class of fresh staged identifiers
```

This is a direct application of [Admission Determinism](admission-determinism.md).
[Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) is the current conformance contract for the
verdict channel; it does not supply an additional determinism premise.

## 14. Evaluation is not crossing

```text
Gate evaluation:
  a bounded authority-checked decision attempt

Gate crossing:
  a successful committed boundary event
```

Only the second contributes `DC`.

## 15. Logical query projection

After the bounded query is issued, the evaluation determines one
[Logical Gate Query Occurrence](logical-gate-query-occurrence.md). The logical occurrence reuses `ε` as its
episode-local dynamic anchor and records:

```text
the declared query context;
the effective evaluator input view;
the resolved bounded verdict in completed current Core admission;
and the final Retained / Discarded disposition.
```

The projection does not expose raw `ε` to the evaluator and creates no second
root-level query identity.

## 16. Outcome role and final disposition

The logical projection preserves a Gate-local outcome role:

```text
VerdictNO;
VerdictUNKNOWN;
GuardedBodyResidual;
PostVerdictReservationInvalidation;
BoundaryEnvelopeValidationFailure;
or GateAdmitted.
```

These are the completed current Core roles. The wider logical label `DeclaredAbort(reason)` is outside this projection.

It separately records whether the occurrence is finally `Retained` or
`Discarded(EnclosingDiscardPath)`. An enclosing Choice, Parallel, or constructor
appends to the path without overwriting the Gate-local outcome.

The instrumented occurrence may remain as Layer K history after discard. The
Gate contract, reservations, payload movement, and crossing effect remain
non-retained and non-committing.

## 17. Scoped-reference and evidence carry

Every retained projection of `GateEvalContract(ε̂)` carries the exact `GateEvaluationRef` and the exact artifacts selected by `EvidenceUseMap_ε̂`. A projection that keeps only the bare local `GateEvaluationId` or only an artifact spelling is not a faithful semantic projection.

This note accepts `η : EpisodeId` as a supplied parameter typed only by [Episode Scope](episode-scope.md). It does not depend on [Complete Admission Frame](complete-admission-frame.md); the fold/frame layer owns supply of the common episode scope.

---

**Declared prerequisites**

[Admission Determinism](admission-determinism.md) · [Boundary Transfer Contract](boundary-transfer-contract.md) · [Bounded Gate Verdict Interface](bounded-gate-verdict-interface.md) · [Declared Admission Evidence Support](declared-admission-evidence-support.md) · [Episode Scope](episode-scope.md) · [Gate Schema](gate-schema.md) · [Generic Capability-Grounded Admission](generic-capability-grounded-admission.md)

**Used as a prerequisite by**

[Boundary Transaction Envelope](boundary-transaction-envelope.md) · [Boundary Transaction Realization](boundary-transaction-realization.md) · [Bounded Boundary Record](bounded-boundary-record.md) · [Canonical Lifting Fold](canonical-lifting-fold.md) · [Evaluator Erasure at Layer K](evaluator-erasure-at-layer-k.md) · [Gate Non-Success and Non-Commitment](gate-non-success-and-non-commitment.md) · [Gate Transaction Determinacy](gate-transaction-determinacy.md) · [Layer K Failure and Residual Projection](layer-k-failure-and-residual-projection.md) · [Logical Gate Query Occurrence](logical-gate-query-occurrence.md) · [Obligation Evaluator](obligation-evaluator.md) · [Obligation Truth Layers](obligation-truth-layers.md) · [Query-Instrumented Layer K Judgment](query-instrumented-layer-k-judgment.md) · [Realization Footprint](realization-footprint.md) · [Sortwise Fresh-Name Eligibility](sortwise-fresh-name-eligibility.md) · [Staged Admission Ledger](staged-admission-ledger.md) · [Staged Attestation Groundedness](staged-attestation-groundedness.md) · [Successful Gate Crossing](successful-gate-crossing.md) · [Typed Admission Equivalence](typed-admission-equivalence.md) · [Typed Attestation Requirement](typed-attestation-requirement.md) · [Verdict Interface Necessity](verdict-interface-necessity.md) · [Within-Episode Attestation Independence](within-episode-attestation-independence.md)

[Home](../../README.md) · [Reading paths](README.md) · [Terms](../../reference/TERMS.md) · [Sources](../../reference/README.md)
